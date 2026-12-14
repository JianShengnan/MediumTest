<script setup lang="ts">
import { computed, ref } from 'vue'
import type { Card, ContentPack, Grade } from '../lib/types'
import { allCards, includePreview } from '../lib/content'
import { GRADE_LABELS, isDue, shanghaiToday } from '../lib/srs'
import { DAILY_NEW_LIMIT, DAILY_REVIEW_LIMIT, dueCardIds, getReview, gradeCard, isFavorite, toggleFavorite } from '../lib/store'
import SourceLink from '../components/SourceLink.vue'

const props = defineProps<{ pack: ContentPack }>()
const emit = defineEmits<{ (e: 'due-changed'): void }>()

const today = shanghaiToday()
const queue = computed(() => dueCardIds(allCards(props.pack, includePreview()).map((c) => c.kb_id)))
const reviewPart = computed(() => queue.value.filter((id) => getReview(id)).slice(0, DAILY_REVIEW_LIMIT))
const freshPart = computed(() => queue.value.filter((id) => !getReview(id)).slice(0, DAILY_NEW_LIMIT))
const order = computed(() => [...reviewPart.value, ...freshPart.value])

const idx = ref(0)
const showBack = ref(false)
const done = ref(0)

const card = computed<Card | undefined>(() =>
  allCards(props.pack, includePreview()).find((c) => c.kb_id === order.value[idx.value]),
)

function table(text: string) {
  const lines = text.split('\n').filter((l) => l.trim())
  if (!lines.length || !lines.every((l) => l.trim().startsWith('|'))) return null
  return lines
    .filter((l) => !/^\|[\s:|-]+\|$/.test(l.trim()))
    .map((l) => l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim()))
}

function grade(g: Grade) {
  if (!card.value) return
  gradeCard(card.value.kb_id, g)
  done.value++
  emit('due-changed')
  showBack.value = false
  idx.value++
}
</script>

<template>
  <h1>今日复习</h1>
  <p class="muted">
    到期 {{ reviewPart.length }}（上限 {{ DAILY_REVIEW_LIMIT }}）· 新卡 {{ freshPart.length }}（上限 {{ DAILY_NEW_LIMIT }}）·
    今日已完成 {{ done }}
  </p>
  <template v-if="card">
    <div class="card">
      <p>
        <span class="badge">{{ card.kb_id }}</span>
        <span v-if="!card.verified" class="badge warn">预览</span>
        <span class="muted">{{ idx + 1 }} / {{ order.length }}</span>
        <button class="btn" style="min-height: 32px; padding: 0 10px" @click="isFavorite(card.kb_id) && toggleFavorite(card.kb_id); toggleFavorite(card.kb_id)">
          {{ isFavorite(card.kb_id) ? '★' : '☆' }}
        </button>
      </p>
      <h2 style="margin-top: 0">{{ card.title }}</h2>
      <button class="btn" @click="showBack = !showBack">{{ showBack ? '收起答案' : '先自测，再展开要点' }}</button>
      <div v-if="showBack">
        <h2>要点</h2>
        <p style="white-space: pre-wrap">{{ card.points_md }}</p>
        <template v-if="card.chart_md">
          <h2>图表转述</h2>
          <div v-if="table(card.chart_md)" class="table-wrap">
            <table>
              <tr v-for="(row, i) in table(card.chart_md)!" :key="i">
                <td v-for="(cell, j) in row" :key="j">{{ cell }}</td>
              </tr>
            </table>
          </div>
          <p v-else style="white-space: pre-wrap">{{ card.chart_md }}</p>
        </template>
        <p v-if="card.pitfalls_md" style="color: var(--warn); white-space: pre-wrap">易错点：{{ card.pitfalls_md }}</p>
        <p class="muted">
          <SourceLink :unit-id="card.unit_id" :pages="card.source_pages" :from="card.kb_id" />
        </p>
        <div class="btn-row">
          <button v-for="(label, g) in GRADE_LABELS" :key="g" class="btn" @click="grade(g as Grade)">{{ label }}</button>
        </div>
      </div>
    </div>
  </template>
  <div v-else class="card">
    <p>{{ order.length ? '复习完成，全部队列已处理。' : `今日（${today}）没有到期卡片。` }}</p>
  </div>
</template>
