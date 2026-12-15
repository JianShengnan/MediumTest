<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import SourceLink from '../components/SourceLink.vue'
import { allCards, includePreview } from '../lib/content'
import { deckPercent, stepIndex } from '../lib/deck'
import { useSwipeDeck } from '../lib/swipe'
import { GRADE_LABELS, GRADES } from '../lib/srs'
import { getReview, gradeCard, isFavorite, toggleFavorite } from '../lib/store'
import type { Card, ContentPack, Grade } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()
const router = useRouter()

const kbId = computed(() => String(route.params.kbId ?? ''))
const cards = computed(() => allCards(props.pack, includePreview()))
const card = computed<Card | undefined>(() => cards.value.find((c) => c.kb_id === kbId.value))

/** 同单元队列，按 kb_id 稳定排序（与课程页列表顺序一致） */
const order = computed<Card[]>(() => {
  const cur = card.value
  if (!cur) return []
  return cards.value
    .filter((c) => c.unit_id === cur.unit_id)
    .slice()
    .sort((a, b) => a.kb_id.localeCompare(b.kb_id))
})
const idx = computed(() => order.value.findIndex((c) => c.kb_id === kbId.value))
const percent = computed(() => deckPercent(idx.value, order.value.length))
const hasPrev = computed(() => idx.value > 0)
const hasNext = computed(() => idx.value >= 0 && idx.value < order.value.length - 1)

const revealed = ref(false)
const graded = ref('')
const fav = computed(() => (card.value ? isFavorite(card.value.kb_id) : false))

let advanceTimer = 0

function go(delta: number) {
  const next = order.value[stepIndex(idx.value, delta, order.value.length)]
  if (!next || next.kb_id === kbId.value) return
  window.clearTimeout(advanceTimer)
  revealed.value = false
  graded.value = ''
  router.replace(`/card/${next.kb_id}`)
  window.scrollTo({ top: 0, behavior: 'auto' })
}

// 浏览器前进/后退也重置背面状态
watch(kbId, () => {
  revealed.value = false
  graded.value = ''
})

const swipe = useSwipeDeck({
  onIntent(intent) {
    if (intent === 'next') go(1)
    else if (intent === 'prev') go(-1)
    else if (intent === 'reveal') revealed.value = true
    else if (intent === 'hide') revealed.value = false
  },
  // 展开后内容常超一屏：垂直手势交还原生滚动；仅在页面顶部下滑时收起卡片
  allowVerticalScroll: (dy) => revealed.value && !(dy > 0 && window.scrollY <= 8),
})

// 拖动跟手：未展开时卡片随手指偏移并轻微倾斜；展开后让位给正文滚动
const cardStyle = computed(() => {
  const { x, y, active } = swipe.drag
  if (revealed.value) return {}
  if (active) {
    return {
      transform: `translate3d(${x}px, ${y * 0.2}px, 0) rotate(${x * 0.015}deg)`,
      transition: 'none',
    }
  }
  return { transform: 'translate3d(0, 0, 0)', transition: 'transform 260ms cubic-bezier(.16,1,.3,1)' }
})

const reviewLine = computed(() => {
  const s = card.value ? getReview(card.value.kb_id) : null
  return s ? `间隔 ${s.interval} 天 · 到期 ${s.due} · 复习 ${s.reps} 次` : '新卡 · 评级后建立记忆计划'
})

function gradeClass(g: Grade) {
  return ['bad', 'warn', 'primary', 'ok'][g]
}

function applyGrade(g: Grade) {
  const cur = card.value
  if (!cur) return
  const next = gradeCard(cur.kb_id, g)
  graded.value = `${GRADE_LABELS[g]} · 下次复习 ${next.due}`
  // 评级后自动前进，符合「一张接一张」的卡片记忆节奏；末张停留展示结果
  if (hasNext.value) {
    window.clearTimeout(advanceTimer)
    advanceTimer = window.setTimeout(() => go(1), 420)
  }
}

function toggleFav() {
  const cur = card.value
  if (cur) toggleFavorite(cur.kb_id)
}

function onKey(e: KeyboardEvent) {
  if (e.metaKey || e.ctrlKey || e.altKey) return
  const el = e.target as HTMLElement | null
  const tag = el?.tagName ?? ''
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) return
  if (e.key === 'ArrowLeft') {
    e.preventDefault()
    go(-1)
  } else if (e.key === 'ArrowRight') {
    e.preventDefault()
    go(1)
  } else if (e.key === 'ArrowUp') {
    e.preventDefault()
    revealed.value = true
  } else if (e.key === 'ArrowDown') {
    e.preventDefault()
    revealed.value = false
  } else if (e.key === ' ' && tag !== 'BUTTON' && tag !== 'A') {
    e.preventDefault()
    revealed.value = !revealed.value
  }
}

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
  window.clearTimeout(advanceTimer)
})

/** 极简 Markdown 表格渲染：仅覆盖上游「图表转述」的表格形态 */
function table(text: string) {
  const lines = text.split('\n').filter((l) => l.trim())
  if (!lines.length || !lines.every((l) => l.trim().startsWith('|'))) return null
  return lines
    .filter((l) => !/^\|[\s:|-]+\|$/.test(l.trim()))
    .map((l) => l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim()))
}
</script>

<template>
  <div v-if="card" class="deck">
    <div class="deck-bar">
      <router-link class="btn deck-back" :to="`/course/${card.unit_id}`">← 单元</router-link>
      <span class="deck-count"><b>{{ idx + 1 }}</b> / {{ order.length }}</span>
      <button class="btn deck-star" :aria-pressed="fav" @click="toggleFav">
        {{ fav ? '★ 已收藏' : '☆ 收藏' }}
      </button>
    </div>
    <div class="deck-track" role="progressbar" :aria-valuenow="percent" aria-valuemin="0" aria-valuemax="100">
      <i :style="{ width: `${percent}%` }" />
    </div>

    <div
      class="deck-stage"
      @touchstart="swipe.onTouchStart"
      @touchmove="swipe.onTouchMove"
      @touchend="swipe.onTouchEnd"
      @touchcancel="swipe.onTouchCancel"
    >
      <button class="deck-arrow prev" :disabled="!hasPrev" aria-label="上一张" @click="go(-1)">‹</button>

      <article :key="card.kb_id" class="deck-card" :class="{ revealed }" :style="cardStyle">
        <p class="deck-kicker">
          {{ card.kb_id }} · {{ card.level }} · {{ card.course }}
          <span v-if="!card.verified" class="badge warn">预览（未复核）</span>
          <span v-else class="badge ok">已复核</span>
        </p>
        <h1 class="deck-title">{{ card.title }}</h1>

        <h2 class="deck-h2">要点</h2>
        <p class="deck-points">{{ card.points_md }}</p>

        <button class="btn deck-more" :aria-expanded="revealed" @click="revealed = !revealed">
          {{ revealed ? '收起图表与易错点 ▲' : '展开图表与易错点 ▼' }}
        </button>

        <div v-if="revealed" class="deck-detail">
          <template v-if="card.chart_md">
            <h2 class="deck-h2">图表转述</h2>
            <div v-if="table(card.chart_md)" class="table-wrap">
              <table>
                <tr v-for="(row, i) in table(card.chart_md)!" :key="i">
                  <td v-for="(cell, j) in row" :key="j" :style="i === 0 ? 'font-weight:500' : ''">{{ cell }}</td>
                </tr>
              </table>
            </div>
            <p v-else class="deck-points">{{ card.chart_md }}</p>
          </template>

          <template v-if="card.pitfalls_md">
            <h2 class="deck-h2">易错点</h2>
            <p class="deck-pitfall">{{ card.pitfalls_md }}</p>
          </template>

          <p class="deck-source muted">
            溯源：{{ card.source_pdf }} ·
            <SourceLink :unit-id="card.unit_id" :pages="card.source_pages" :from="card.kb_id" />
            <template v-if="card.evidence"><br />证据：{{ card.evidence }}</template>
          </p>
        </div>
      </article>

      <button class="deck-arrow next" :disabled="!hasNext" aria-label="下一张" @click="go(1)">›</button>
    </div>

    <div class="deck-nav">
      <button class="btn" :disabled="!hasPrev" @click="go(-1)">← 上一张</button>
      <button class="btn primary" :disabled="!hasNext" @click="go(1)">下一张 →</button>
    </div>

    <div class="deck-grade">
      <p class="deck-grade-title">这张记住了吗？</p>
      <div class="deck-grade-row">
        <button v-for="g in GRADES" :key="g" class="btn" :class="gradeClass(g)" @click="applyGrade(g)">
          {{ GRADE_LABELS[g] }}
        </button>
      </div>
      <p class="muted">{{ graded || reviewLine }}</p>
    </div>

    <p class="deck-hint muted">左右滑切换 · 上滑看详情 · 下滑收起 · 键盘 ← → ↑ ↓</p>
  </div>

  <div v-else class="card">
    <p class="muted">卡片不存在：{{ kbId }}</p>
  </div>
</template>
