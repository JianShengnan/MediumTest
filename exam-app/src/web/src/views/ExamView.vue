<script setup lang="ts">
import { computed, onBeforeUnmount, ref } from 'vue'
import { useRoute } from 'vue-router'
import { allQuestions, includePreview } from '../lib/content'
import { judge } from '../lib/judge'
import { recordAnswer, recordExamResult } from '../lib/store'
import type { ContentPack, Question } from '../lib/types'
import SourceLink from '../components/SourceLink.vue'

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()

type Phase = 'setup' | 'exam' | 'result'
const phase = ref<Phase>('setup')
const count = ref(50)
const scope = ref<'all' | 'golden' | 'unit'>('all')
const unitId = ref(String(route.query.unit ?? ''))

const questions = ref<Question[]>([])
const answers = ref<Record<string, string[]>>({})
const idx = ref(0)
const deadline = ref(0)
const remaining = ref(0)
const startedAt = ref(0)
let timer: number | undefined

const SCORE_PER_Q: Record<Question['type'], number> = { single: 1, multi: 2, judge: 0.5 }

const pool = computed(() => {
  const all = allQuestions(props.pack, includePreview())
  if (scope.value === 'golden') return all.filter((q) => q.origin === 'source')
  if (scope.value === 'unit' && unitId.value) return all.filter((q) => q.unit_id === unitId.value)
  return all
})

const durationMin = computed(() => Math.max(20, Math.round(count.value * 1.2)))
const answeredCount = computed(() => Object.values(answers.value).filter((a) => a.length).length)
const fullScore = computed(() => questions.value.reduce((s, q) => s + SCORE_PER_Q[q.type], 0))

const result = computed(() => {
  let correct = 0
  let score = 0
  for (const q of questions.value) {
    if (judge(q.type, q.answer_keys, answers.value[q.id] ?? [])) {
      correct++
      score += SCORE_PER_Q[q.type]
    }
  }
  return { correct, score }
})

function toggle(key: string) {
  const q = questions.value[idx.value]
  if (!q) return
  const cur = answers.value[q.id] ?? []
  if (q.type === 'multi') {
    const i = cur.indexOf(key)
    if (i >= 0) cur.splice(i, 1)
    else cur.push(key)
  } else {
    answers.value[q.id] = [key]
  }
  answers.value = { ...answers.value }
}

function start() {
  const picked = shuffled(pool.value).slice(0, count.value)
  if (!picked.length) return
  questions.value = picked
  answers.value = {}
  idx.value = 0
  startedAt.value = Date.now()
  deadline.value = startedAt.value + durationMin.value * 60_000
  remaining.value = durationMin.value * 60
  phase.value = 'exam'
  timer = window.setInterval(() => {
    remaining.value = Math.max(0, Math.round((deadline.value - Date.now()) / 1000))
    if (remaining.value <= 0) submit(true)
  }, 1000)
}

function submit(auto = false) {
  if (phase.value !== 'exam') return
  window.clearInterval(timer)
  if (auto) for (const q of questions.value) if (!(answers.value[q.id] ?? []).length) answers.value[q.id] = []
  const durationS = Math.round((Date.now() - startedAt.value) / 1000)
  for (const q of questions.value) {
    const user = answers.value[q.id] ?? []
    if (!user.length) continue
    recordAnswer(q, judge(q.type, q.answer_keys, user), 'exam')
  }
  recordExamResult({
    exam_id: crypto.randomUUID?.() ?? `${Date.now()}`,
    occurred_at: new Date().toISOString(),
    total: questions.value.length,
    answered: answeredCount.value,
    correct: result.value.correct,
    score: result.value.score,
    full_score: fullScore.value,
    duration_s: durationS,
  })
  phase.value = 'result'
}

const mmss = computed(() => {
  const m = Math.floor(remaining.value / 60)
  const s = remaining.value % 60
  return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`
})

onBeforeUnmount(() => window.clearInterval(timer))

function shuffled<T>(arr: T[]): T[] {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

const optClass = (q: Question, key: string) => {
  if (phase.value === 'exam') return { selected: (answers.value[q.id] ?? []).includes(key) }
  const inAnswer = q.answer_keys.includes(key)
  const inUser = (answers.value[q.id] ?? []).includes(key)
  if (inAnswer) return { correct: true }
  if (inUser) return { wrong: true }
  return {}
}
const typeLabel: Record<string, string> = { single: '单选', multi: '多选', judge: '判断' }
</script>

<template>
  <h1>模拟考试</h1>

  <div v-if="phase === 'setup'" class="card">
    <p class="muted">可选范围 {{ pool.length }} 题 · 限时按题量折算（50 题 60 分钟，每题 1.2 分钟）</p>
    <p>
      题量：
      <button v-for="n in [25, 50, 100]" :key="n" class="btn" :class="{ primary: count === n }" :disabled="pool.length < n" @click="count = n">
        {{ n }} 题
      </button>
    </p>
    <p>
      范围：
      <button class="btn" :class="{ primary: scope === 'all' }" @click="scope = 'all'">全部题库</button>
      <button class="btn" :class="{ primary: scope === 'golden' }" @click="scope = 'golden'">仅真题</button>
      <button v-if="unitId" class="btn" :class="{ primary: scope === 'unit' }" @click="scope = 'unit'">本单元（{{ unitId }}）</button>
    </p>
    <p class="muted">评分：单选 1 分 · 多选 2 分 · 判断 0.5 分（按卷面实得计）</p>
    <div class="btn-row">
      <button class="btn primary" :disabled="!pool.length" @click="start">开始考试</button>
    </div>
  </div>

  <template v-else-if="phase === 'exam'">
    <p class="exam-timer" :class="{ warn: remaining < 300 }">
      剩余 <strong>{{ mmss }}</strong> · 已答 {{ answeredCount }} / {{ questions.length }}
    </p>
    <div class="card">
      <p>
        <span class="badge">{{ typeLabel[questions[idx].type] }}</span>
        <span class="badge">第 {{ idx + 1 }} / {{ questions.length }} 题</span>
        <span class="badge ok">{{ SCORE_PER_Q[questions[idx].type] }} 分</span>
      </p>
      <p style="font-weight: 500">{{ questions[idx].stem }}</p>
      <button
        v-for="opt in questions[idx].options"
        :key="opt.key"
        class="opt"
        :class="optClass(questions[idx], opt.key)"
        @click="toggle(opt.key)"
      >
        <span class="key">{{ opt.key }}.</span>
        <span>{{ opt.text }}</span>
      </button>
    </div>

    <div class="btn-row">
      <button class="btn" :disabled="idx === 0" @click="idx--">上一题</button>
      <button class="btn" :disabled="idx >= questions.length - 1" @click="idx++">下一题</button>
      <button class="btn primary" @click="submit()">交卷</button>
    </div>

    <div class="card">
      <p class="muted" style="margin-top: 0">答题卡（点击跳转）</p>
      <div class="sheet">
        <button
          v-for="(q, i) in questions"
          :key="q.id"
          class="sheet-item"
          :class="{ done: (answers[q.id] ?? []).length, current: i === idx }"
          @click="idx = i"
        >
          {{ i + 1 }}
        </button>
      </div>
    </div>
  </template>

  <template v-else>
    <div class="card">
      <h2 style="margin-top: 0">成绩</h2>
      <table>
        <tr><td>得分</td><td><strong>{{ result.score }}</strong> / {{ fullScore }}</td></tr>
        <tr><td>答对</td><td>{{ result.correct }} / {{ questions.length }}</td></tr>
        <tr><td>正确率</td><td>{{ questions.length ? Math.round((result.correct / questions.length) * 100) : 0 }}%</td></tr>
        <tr><td>用时</td><td>{{ Math.floor((Date.now() - startedAt) / 60000) }} 分钟</td></tr>
      </table>
      <p class="muted">成绩与答题事件已计入学习报告（mode=exam）。</p>
    </div>

    <div v-for="(q, i) in questions" :key="q.id" class="card">
      <p>
        <span class="badge" :class="judge(q.type, q.answer_keys, answers[q.id] ?? []) ? 'ok' : 'bad'">
          {{ judge(q.type, q.answer_keys, answers[q.id] ?? []) ? '答对' : '答错/未答' }}
        </span>
        <span class="badge">{{ typeLabel[q.type] }}</span>
        第 {{ i + 1 }} 题
      </p>
      <p style="font-weight: 500">{{ q.stem }}</p>
      <div v-for="opt in q.options" :key="opt.key" class="opt" :class="optClass(q, opt.key)">
        <span class="key">{{ opt.key }}.</span>
        <span>{{ opt.text }}</span>
      </div>
      <p class="muted">正确答案：{{ q.answer_keys.join('、') }}<template v-if="q.explanation"> · {{ q.explanation }}</template></p>
      <p class="muted">
        <SourceLink v-if="q.source_pages.length" :unit-id="q.unit_id" :pages="q.source_pages" :from="q.id" />
        <span v-else class="badge warn">无页码溯源</span>
      </p>
    </div>
    <div class="btn-row">
      <button class="btn primary" @click="phase = 'setup'">再考一次</button>
    </div>
  </template>
</template>

<style scoped>
.exam-timer { font-size: 1.1rem; }
.exam-timer.warn strong { color: var(--bad, #d33); }
.sheet { display: flex; flex-wrap: wrap; gap: 6px; }
.sheet-item {
  min-width: 36px; min-height: 36px; border-radius: 8px;
  border: 1px solid var(--border, #ccc); background: transparent; cursor: pointer;
}
.sheet-item.done { background: var(--primary, #2f6fed); color: #fff; }
.sheet-item.current { outline: 2px solid var(--primary, #2f6fed); }
</style>
