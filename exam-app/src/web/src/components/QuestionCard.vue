<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { judge } from '../lib/judge'
import { addFeedback, isFavorite, toggleFavorite } from '../lib/store'
import type { Question } from '../lib/types'
import SourceLink from './SourceLink.vue'

const props = defineProps<{
  question: Question
  /** quiz：作答判题；recite：直接展示答案（可隐藏自测）；review-mistake：错题重做 */
  mode: 'quiz' | 'recite'
  /** quiz 模式下已答后的回调 */
  answered?: (correct: boolean) => void
}>()

const typeLabel: Record<string, string> = { single: '单选', multi: '多选', judge: '判断' }
const selected = ref<string[]>([])
const submitted = ref(false)
const lastCorrect = ref(false)
const hideAnswer = ref(props.mode === 'recite')
const fav = ref(isFavorite(props.question.id))
const showFeedback = ref(false)
const fbKind = ref<'答案有误' | '题干有误' | '解析有误' | '其他'>('答案有误')
const fbComment = ref('')
const fbDone = ref(false)

function submitFeedback() {
  addFeedback(props.question.id, fbKind.value, fbComment.value.trim())
  fbDone.value = true
  showFeedback.value = false
  fbComment.value = ''
}

watch(
  () => props.question.id,
  () => {
    selected.value = []
    submitted.value = false
    hideAnswer.value = props.mode === 'recite'
    fav.value = isFavorite(props.question.id)
    showFeedback.value = false
    fbDone.value = false
  },
)

function toggle(key: string) {
  if (submitted.value) return
  const q = props.question
  if (q.type === 'multi') {
    const i = selected.value.indexOf(key)
    if (i >= 0) selected.value.splice(i, 1)
    else selected.value.push(key)
  } else {
    selected.value = [key]
  }
}

function submit() {
  if (!selected.value.length || submitted.value) return
  lastCorrect.value = judge(props.question.type, props.question.answer_keys, selected.value)
  submitted.value = true
  props.answered?.(lastCorrect.value)
}

const optionClass = (key: string) => {
  if (!submitted.value && props.mode === 'quiz') return { selected: selected.value.includes(key) }
  const inAnswer = props.question.answer_keys.includes(key)
  const inUser = selected.value.includes(key)
  if (inAnswer) return { correct: true }
  if (inUser) return { wrong: true }
  return {}
}
</script>

<template>
  <div class="card">
    <p>
      <span class="badge">{{ typeLabel[question.type] }}</span>
      <span class="badge">难度 {{ question.difficulty }}</span>
      <span class="badge ok">{{ question.score }} 分</span>
      <span v-if="question.origin === 'source'" class="badge">真题</span>
      <span v-else class="badge warn">预览</span>
      <button class="btn" style="min-height: 32px; padding: 0 10px" @click="fav = toggleFavorite(question.id)">
        {{ fav ? '★ 已收藏' : '☆ 收藏' }}
      </button>
      <button class="btn" style="min-height: 32px; padding: 0 10px" title="题目纠错反馈" @click="showFeedback = !showFeedback">
        {{ fbDone ? '✓ 已反馈' : '⚑ 反馈' }}
      </button>
    </p>
    <div v-if="showFeedback" class="feedback">
      <select v-model="fbKind" class="fb-select">
        <option>答案有误</option>
        <option>题干有误</option>
        <option>解析有误</option>
        <option>其他</option>
      </select>
      <input v-model="fbComment" class="fb-input" placeholder="补充说明（可选）" @keyup.enter="submitFeedback" />
      <button class="btn primary" style="min-height: 36px" @click="submitFeedback">提交反馈</button>
    </div>
    <p style="font-weight: 500">{{ question.stem }}</p>

    <button
      v-for="opt in question.options"
      :key="opt.key"
      class="opt"
      :class="optionClass(opt.key)"
      @click="toggle(opt.key)"
    >
      <span class="key">{{ opt.key }}.</span>
      <span>{{ opt.text }}</span>
    </button>

    <div v-if="mode === 'quiz' && !submitted" class="btn-row">
      <button class="btn primary" :disabled="!selected.length" @click="submit">提交答案</button>
    </div>

    <div v-if="submitted || (mode === 'recite' && !hideAnswer)" class="flip">
      <div class="back">
        <p>
          <span class="badge" :class="submitted ? (lastCorrect ? 'ok' : 'bad') : ''">
            {{ submitted ? (lastCorrect ? '回答正确' : '回答错误') : '答案' }}
          </span>
          正确答案：{{ question.answer_keys.join('、') }}
        </p>
        <p v-if="question.explanation">{{ question.explanation }}</p>
        <p class="muted">
          <SourceLink
            v-if="question.source_pages.length"
            :unit-id="question.unit_id"
            :pages="question.source_pages"
            :from="question.id"
          />
          <span v-else-if="question.source_kb_id" class="badge">溯源：知识点 {{ question.source_kb_id }}</span>
          <span v-else class="badge warn">无页码溯源</span>
          <router-link v-if="question.source_kb_id" class="badge" :to="`/card/${question.source_kb_id}`">
            相关知识点卡片
          </router-link>
        </p>
      </div>
    </div>

    <div v-if="mode === 'recite'" class="btn-row">
      <button class="btn" @click="hideAnswer = !hideAnswer">{{ hideAnswer ? '显示答案（自测）' : '隐藏答案' }}</button>
    </div>
  </div>
</template>

<style scoped>
.feedback { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; align-items: center; }
.fb-select, .fb-input {
  min-height: 36px; padding: 4px 8px; border-radius: 8px;
  border: 1px solid var(--border, #ccc); background: transparent; color: inherit;
}
.fb-input { flex: 1 1 160px; }
</style>
