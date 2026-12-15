<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import type { Card, ContentPack, Grade } from '../lib/types'
import { allCards, includePreview } from '../lib/content'
import { deckPercent, stepIndex } from '../lib/deck'
import { useSwipeDeck } from '../lib/swipe'
import { GRADE_LABELS, GRADES, shanghaiToday } from '../lib/srs'
import {
  DAILY_NEW_LIMIT,
  DAILY_REVIEW_LIMIT,
  dueCardIds,
  getReview,
  gradeCard,
  isFavorite,
  toggleFavorite,
} from '../lib/store'
import SourceLink from '../components/SourceLink.vue'

const props = defineProps<{ pack: ContentPack }>()
const emit = defineEmits<{ (e: 'due-changed'): void }>()

const today = shanghaiToday()
const order = ref<string[]>([])
const counts = ref({ review: 0, fresh: 0 })
const idx = ref(0)
const showBack = ref(false)
const done = ref(0)
const finished = ref(false)

/**
 * 队列在进入时快照。
 * 评级会把卡片移出 due 集合，若队列实时重算，连评时会越过下一张（历史缺陷）。
 */
onMounted(() => {
  const ids = dueCardIds(allCards(props.pack, includePreview()).map((c) => c.kb_id))
  const review = ids.filter((id) => getReview(id)).slice(0, DAILY_REVIEW_LIMIT)
  const fresh = ids.filter((id) => !getReview(id)).slice(0, DAILY_NEW_LIMIT)
  counts.value = { review: review.length, fresh: fresh.length }
  order.value = [...review, ...fresh]
})

const card = computed<Card | undefined>(() => {
  const id = order.value[idx.value]
  return id ? allCards(props.pack, includePreview()).find((c) => c.kb_id === id) : undefined
})
const percent = computed(() => deckPercent(idx.value, order.value.length))
const hasPrev = computed(() => idx.value > 0)
const hasNext = computed(() => idx.value < order.value.length - 1)
const fav = computed(() => (card.value ? isFavorite(card.value.kb_id) : false))

function move(delta: number) {
  const next = stepIndex(idx.value, delta, order.value.length)
  if (next === idx.value) return
  idx.value = next
  showBack.value = false
  window.scrollTo({ top: 0, behavior: 'auto' })
}

function restart() {
  idx.value = 0
  showBack.value = false
  finished.value = false
}

const swipe = useSwipeDeck({
  onIntent(intent) {
    if (intent === 'next') move(1)
    else if (intent === 'prev') move(-1)
    else if (intent === 'reveal') showBack.value = true
    else if (intent === 'hide') showBack.value = false
  },
  allowVerticalScroll: (dy) => showBack.value && !(dy > 0 && window.scrollY <= 8),
})

const cardStyle = computed(() => {
  const { x, y, active } = swipe.drag
  if (showBack.value) return {}
  if (active) {
    return {
      transform: `translate3d(${x}px, ${y * 0.2}px, 0) rotate(${x * 0.015}deg)`,
      transition: 'none',
    }
  }
  return { transform: 'translate3d(0, 0, 0)', transition: 'transform 260ms cubic-bezier(.16,1,.3,1)' }
})

function table(text: string) {
  const lines = text.split('\n').filter((l) => l.trim())
  if (!lines.length || !lines.every((l) => l.trim().startsWith('|'))) return null
  return lines
    .filter((l) => !/^\|[\s:|-]+\|$/.test(l.trim()))
    .map((l) => l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim()))
}

function grade(g: Grade) {
  const cur = card.value
  if (!cur) return
  gradeCard(cur.kb_id, g)
  done.value++
  emit('due-changed')
  showBack.value = false
  if (hasNext.value) idx.value++
  else finished.value = true
}

function toggleFav() {
  if (card.value) toggleFavorite(card.value.kb_id)
}

function onKey(e: KeyboardEvent) {
  if (e.metaKey || e.ctrlKey || e.altKey) return
  if (finished.value) return
  const tag = (e.target as HTMLElement | null)?.tagName ?? ''
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) return
  if (e.key === 'ArrowLeft') {
    e.preventDefault()
    move(-1)
  } else if (e.key === 'ArrowRight') {
    e.preventDefault()
    move(1)
  } else if (e.key === 'ArrowUp') {
    e.preventDefault()
    showBack.value = true
  } else if (e.key === 'ArrowDown') {
    e.preventDefault()
    showBack.value = false
  } else if (e.key === ' ' && tag !== 'BUTTON' && tag !== 'A') {
    e.preventDefault()
    showBack.value = !showBack.value
  }
}

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <h1>今日复习</h1>
  <p class="muted">
    到期 {{ counts.review }}（上限 {{ DAILY_REVIEW_LIMIT }}）· 新卡 {{ counts.fresh }}（上限 {{ DAILY_NEW_LIMIT }}）·
    今日已完成 {{ done }}
  </p>

  <div v-if="card && !finished" class="deck">
    <div class="deck-bar">
      <span class="badge">{{ card.kb_id }}</span>
      <span v-if="!card.verified" class="badge warn">预览</span>
      <span class="deck-count"><b>{{ idx + 1 }}</b> / {{ order.length }}</span>
      <button class="btn deck-star" :aria-pressed="fav" @click="toggleFav">{{ fav ? '★ 已收藏' : '☆ 收藏' }}</button>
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
      <button class="deck-arrow prev" :disabled="!hasPrev" aria-label="上一张" @click="move(-1)">‹</button>

      <article :key="card.kb_id" class="deck-card" :style="cardStyle">
        <p class="deck-kicker">{{ card.unit_id }} · {{ card.level }} · {{ card.course }}</p>
        <h1 class="deck-title">{{ card.title }}</h1>

        <button class="btn deck-more" :aria-expanded="showBack" @click="showBack = !showBack">
          {{ showBack ? '收起答案 ▲' : '先自测，再展开答案 ▼' }}
        </button>

        <div v-if="showBack" class="deck-detail">
          <h2 class="deck-h2">要点</h2>
          <p class="deck-points">{{ card.points_md }}</p>
          <template v-if="card.chart_md">
            <h2 class="deck-h2">图表转述</h2>
            <div v-if="table(card.chart_md)" class="table-wrap">
              <table>
                <tr v-for="(row, i) in table(card.chart_md)!" :key="i">
                  <td v-for="(cell, j) in row" :key="j">{{ cell }}</td>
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
            <SourceLink :unit-id="card.unit_id" :pages="card.source_pages" :from="card.kb_id" />
          </p>
        </div>
      </article>

      <button class="deck-arrow next" :disabled="!hasNext" aria-label="下一张" @click="move(1)">›</button>
    </div>

    <div class="deck-nav">
      <button class="btn" :disabled="!hasPrev" @click="move(-1)">← 上一张</button>
      <button class="btn primary" :disabled="!hasNext" @click="move(1)">下一张 →</button>
    </div>

    <div v-if="showBack" class="deck-grade">
      <p class="deck-grade-title">按回忆程度评级（评级后自动进入下一张）</p>
      <div class="deck-grade-row">
        <button v-for="g in GRADES" :key="g" class="btn" :class="['bad', 'warn', 'primary', 'ok'][g]" @click="grade(g)">
          {{ GRADE_LABELS[g] }}
        </button>
      </div>
    </div>

    <p class="deck-hint muted">左右滑切换 · 上滑看答案 · 下滑收起 · 键盘 ← → ↑ ↓</p>
  </div>

  <div v-else class="card">
    <p>{{ finished ? '今日队列已全部处理，收工。' : `今日（${today}）没有到期卡片。` }}</p>
    <div v-if="finished" class="btn-row">
      <button class="btn" @click="restart">再看一遍</button>
    </div>
  </div>
</template>
