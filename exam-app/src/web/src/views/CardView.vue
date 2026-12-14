<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import SourceLink from '../components/SourceLink.vue'
import type { Card, ContentPack } from '../lib/types'
import { GRADE_LABELS, shanghaiToday } from '../lib/srs'
import { allCards, includePreview } from '../lib/content'
import { gradeCard, getReview, isFavorite, toggleFavorite } from '../lib/store'

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()
const kbId = computed(() => String(route.params.kbId))
const card = computed<Card | undefined>(() => allCards(props.pack, includePreview()).find((c) => c.kb_id === kbId.value))
const graded = ref<false | string>(false)
const fav = ref(isFavorite(kbId.value))

function applyGrade(g: 0 | 1 | 2 | 3) {
  const next = gradeCard(kbId.value, g)
  graded.value = `${GRADE_LABELS[g]} · 下次复习 ${next.due}`
}

function md(text: string) {
  // 极简 Markdown 表格渲染：按行解析，仅覆盖上游「图表转述」的表格形态
  const lines = text.split('\n').filter((l) => l.trim())
  if (!lines.length || !lines.every((l) => l.trim().startsWith('|'))) return null
  const rows = lines.filter((l) => !/^\|[\s:|-]+\|$/.test(l.trim())).map((l) =>
    l.trim().replace(/^\||\|$/g, '').split('|').map((s) => s.trim()),
  )
  return rows
}
</script>

<template>
  <div v-if="card" class="card">
    <h1 style="margin-top: 0">{{ card.title }}</h1>
    <p class="muted">
      {{ card.kb_id }} · {{ card.level }} · {{ card.course }}
      <span v-if="!card.verified" class="badge warn">预览（未复核）</span>
      <span v-else class="badge ok">已复核</span>
      <button class="btn" style="min-height: 32px; padding: 0 10px" @click="fav = toggleFavorite(card.kb_id)">
        {{ fav ? '★ 已收藏' : '☆ 收藏' }}
      </button>
    </p>

    <h2>要点</h2>
    <p style="white-space: pre-wrap">{{ card.points_md }}</p>

    <template v-if="card.chart_md">
      <h2>图表转述</h2>
      <div v-if="md(card.chart_md)" class="table-wrap">
        <table>
          <tr v-for="(row, i) in md(card.chart_md)!" :key="i">
            <td v-for="(cell, j) in row" :key="j" :style="i === 0 ? 'font-weight:500' : ''">{{ cell }}</td>
          </tr>
        </table>
      </div>
      <p v-else style="white-space: pre-wrap">{{ card.chart_md }}</p>
    </template>

    <template v-if="card.pitfalls_md">
      <h2>易错点</h2>
      <p style="white-space: pre-wrap; color: var(--warn)">{{ card.pitfalls_md }}</p>
    </template>

    <p class="muted">
      溯源：{{ card.source_pdf }} ·
      <SourceLink :unit-id="card.unit_id" :pages="card.source_pages" :from="card.kb_id" />
      <template v-if="card.evidence"><br />证据：{{ card.evidence }}</template>
    </p>

    <div class="btn-row">
      <button v-for="(label, g) in GRADE_LABELS" :key="g" class="btn" @click="applyGrade(g as 0 | 1 | 2 | 3)">
        {{ label }}
      </button>
    </div>
    <p class="muted">
      当前状态：{{ getReview(card.kb_id) ? `间隔 ${getReview(card.kb_id)!.interval} 天 · 到期 ${getReview(card.kb_id)!.due} · 复习 ${getReview(card.kb_id)!.reps} 次` : '新卡（点击上方反馈建立记忆计划）' }}
    </p>
    <p v-if="graded" class="badge ok">{{ graded }}</p>
  </div>
  <div v-else class="card"><p class="muted">卡片不存在：{{ kbId }}</p></div>
</template>
