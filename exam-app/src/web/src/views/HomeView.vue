<script setup lang="ts">
import { computed } from 'vue'
import { allCards, includePreview } from '../lib/content'
import { dueCounts } from '../lib/store'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()

const levels = ['初级', '中级', '高级']
const grouped = computed(() =>
  levels.map((lv) => ({
    level: lv,
    courses: props.pack.courses
      .filter((c) => c.level === lv)
      .sort((a, b) => a.unit_id.localeCompare(b.unit_id)),
  })),
)

function qCount(unitId: string) {
  return (
    props.pack.questions.formal.filter((q) => q.unit_id === unitId).length +
    (includePreview() ? props.pack.questions.preview.filter((q) => q.unit_id === unitId).length : 0)
  )
}
function cCount(unitId: string) {
  return (
    props.pack.cards.formal.filter((c) => c.unit_id === unitId).length +
    (includePreview() ? props.pack.cards.preview.filter((c) => c.unit_id === unitId).length : 0)
  )
}
function dueOf(unitId: string) {
  const ids = allCards(props.pack, includePreview())
    .filter((c) => c.unit_id === unitId)
    .map((c) => c.kb_id)
  return dueCounts(ids)
}
</script>

<template>
  <section class="hero">
    <p class="hero-kicker">CERTIFICATION · STUDY</p>
    <h1 class="hero-title">把知识点，<br />读成自己的。</h1>
    <div class="hero-stats">
      <div class="hero-stat">
        <div class="num">{{ allCards(pack, includePreview()).length }}</div>
        <div class="label">知识卡片</div>
      </div>
      <div class="hero-stat">
        <div class="num">{{ pack.questions.formal.length + (includePreview() ? pack.questions.preview.length : 0) }}</div>
        <div class="label">题目</div>
      </div>
      <div class="hero-stat">
        <div class="num">{{ pack.courses.length }}</div>
        <div class="label">课程单元</div>
      </div>
    </div>
    <p class="muted">内容版本 {{ pack.content_version }} · {{ pack.generated_at.slice(0, 10) }} · 今日待复习见各单元</p>
  </section>
  <div v-for="g in grouped" :key="g.level">
    <h2>{{ g.level }}</h2>
    <router-link v-for="c in g.courses" :key="c.unit_id" class="card course-item" :to="`/course/${c.unit_id}`">
      <p style="margin: 0; font-weight: 500">
        <span v-if="c.role === 'golden_set'" class="badge">真题集</span>
        {{ c.name }}
      </p>
      <p class="muted">
        {{ c.unit_id }} · {{ c.pages }} 页 · 卡片 {{ cCount(c.unit_id) }} · 题目 {{ qCount(c.unit_id) }} ·
        今日待复习 {{ dueOf(c.unit_id).review + dueOf(c.unit_id).fresh }}
      </p>
    </router-link>
  </div>
</template>

<style scoped>
.course-item { display: block; color: var(--fg); }
.course-item:hover { border-color: var(--primary); }
</style>
