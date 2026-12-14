<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { cardsOfUnit, getCourse, questionsOfUnit } from '../lib/content'
import { dueCounts, getReview } from '../lib/store'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()
const unitId = computed(() => String(route.params.unitId))
const course = computed(() => getCourse(props.pack, unitId.value))
// 与卡片浏览器同序（kb_id 升序）：列表顺序、起始卡与「1/N」进度才对得上
const cards = computed(() =>
  cardsOfUnit(props.pack, unitId.value, true)
    .slice()
    .sort((a, b) => a.kb_id.localeCompare(b.kb_id)),
)
const questions = computed(() => questionsOfUnit(props.pack, unitId.value, true))
const counts = computed(() => dueCounts(cards.value.map((c) => c.kb_id)))

function stateLabel(kbId: string) {
  const s = getReview(kbId)
  if (!s) return '新卡'
  return `间隔 ${s.interval} 天 · 到期 ${s.due}${s.lapses ? ` · 错 ${s.lapses} 次` : ''}`
}
</script>

<template>
  <div v-if="course">
    <h1>{{ course.name }}</h1>
    <p class="muted">
      {{ course.unit_id }} · {{ course.level }} · PDF 共 {{ course.pages }} 页 · 卡片 {{ cards.length }} · 题目
      {{ questions.length }} · 今日待复习 {{ counts.review + counts.fresh }}
    </p>
    <div class="btn-row">
      <router-link class="btn primary" :to="`/quiz/${course.unit_id}`">章节练习</router-link>
      <router-link class="btn primary" :to="`/recite/${course.unit_id}`">背题模式</router-link>
      <router-link v-if="cards.length" class="btn primary" :to="`/card/${cards[0].kb_id}`">
        开始记卡片（{{ cards.length }}）
      </router-link>
      <router-link class="btn" :to="`/pdf/${course.unit_id}`">打开原 PDF</router-link>
    </div>

    <h2>知识点卡片</h2>
    <router-link v-for="c in cards" :key="c.kb_id" class="card course-item" :to="`/card/${c.kb_id}`">
      <p style="margin: 0; font-weight: 500">{{ c.title }}</p>
      <p class="muted">{{ c.kb_id }} · {{ stateLabel(c.kb_id) }}</p>
    </router-link>
    <p v-if="!cards.length" class="muted">本单元暂无已导入卡片（verified 未通过的条目不进入正式包）。</p>
  </div>
  <div v-else class="card"><p class="muted">课程不存在：{{ unitId }}</p></div>
</template>

<style scoped>
.course-item { display: block; color: var(--fg); }
.course-item:hover { border-color: var(--primary); }
</style>
