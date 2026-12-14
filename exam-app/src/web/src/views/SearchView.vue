<script setup lang="ts">
import { computed, ref } from 'vue'
import { allCards, allQuestions, includePreview } from '../lib/content'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const query = ref('')
const trimmed = computed(() => query.value.trim())

function norm(s: string | null | undefined): string {
  return (s ?? '').toLowerCase()
}

interface CardHit { kb_id: string; unit_id: string; title: string; snippet: string }
interface QHit { id: string; stem: string; where: string; snippet: string }

function snippetAround(text: string, q: string, len = 60): string {
  const i = text.toLowerCase().indexOf(q)
  if (i < 0) return text.slice(0, len)
  const start = Math.max(0, i - 20)
  return (start > 0 ? '…' : '') + text.slice(start, start + len) + (start + len < text.length ? '…' : '')
}

const cardHits = computed<CardHit[]>(() => {
  const q = trimmed.value.toLowerCase()
  if (!q) return []
  return allCards(props.pack, includePreview())
    .filter((c) => {
      const hay = `${norm(c.title)} ${norm(c.points_md)} ${norm(c.chart_md)} ${norm(c.pitfalls_md)}`
      return hay.includes(q)
    })
    .slice(0, 50)
    .map((c) => ({
      kb_id: c.kb_id,
      unit_id: c.unit_id,
      title: c.title,
      snippet: snippetAround(norm(c.points_md) || norm(c.pitfalls_md), q),
    }))
})

const qHits = computed<QHit[]>(() => {
  const q = trimmed.value.toLowerCase()
  if (!q) return []
  return allQuestions(props.pack, includePreview())
    .filter((qq) => `${norm(qq.stem)} ${norm(qq.explanation)}`.includes(q))
    .slice(0, 50)
    .map((qq) => ({
      id: qq.id,
      stem: qq.stem,
      where: norm(qq.stem).includes(q) ? '题干' : '解析',
      snippet: snippetAround(norm(qq.stem).includes(q) ? qq.stem : qq.explanation, q),
    }))
})
</script>

<template>
  <h1>全文搜索</h1>
  <div class="card">
    <input
      v-model="query"
      type="search"
      class="search-input"
      placeholder="搜索知识点要点、易错点、题干、解析…"
      autofocus
    />
    <p class="muted" v-if="trimmed">
      卡片 {{ cardHits.length }} 条 · 题目 {{ qHits.length }} 条（各最多显示 50 条）
    </p>
    <p class="muted" v-else>输入关键词检索全部 {{ allCards(pack, true).length }} 张卡片与 {{ allQuestions(pack, true).length }} 道题。</p>
  </div>

  <template v-if="trimmed">
    <h2>知识点卡片</h2>
    <router-link v-for="h in cardHits" :key="h.kb_id" class="card hit" :to="`/card/${h.kb_id}`">
      <p style="margin: 0; font-weight: 500">{{ h.title }}</p>
      <p class="muted" style="margin: 4px 0 0">{{ h.unit_id }} · {{ h.snippet }}</p>
    </router-link>
    <p v-if="!cardHits.length" class="muted">无匹配卡片。</p>

    <h2>题目</h2>
    <div v-for="h in qHits" :key="h.id" class="card hit" :title="h.id">
      <p style="margin: 0; font-weight: 500">
        <span class="badge">{{ h.where }}</span>
        {{ h.snippet }}
      </p>
    </div>
    <p v-if="!qHits.length" class="muted">无匹配题目。</p>
  </template>
</template>

<style scoped>
.search-input {
  width: 100%;
  box-sizing: border-box;
  padding: 12px 14px;
  font-size: 1rem;
  border-radius: 10px;
  border: 1px solid var(--border, #ccc);
  background: transparent;
  color: inherit;
  min-height: 44px;
}
.hit { display: block; color: var(--fg); }
.hit:hover { border-color: var(--primary); }
</style>
