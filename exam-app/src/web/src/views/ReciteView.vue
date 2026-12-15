<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import QuestionCard from '../components/QuestionCard.vue'
import { allQuestions, includePreview, shuffled } from '../lib/content'
import { isMemorized, markReciteViewed, toggleMemorized } from '../lib/store'
import type { ContentPack, Question } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()
const unitId = computed(() => (route.params.unitId ? String(route.params.unitId) : ''))

const order = ref<Question[]>([])
const idx = ref(0)
const started = ref(false)

function start(random: boolean) {
  const pool = unitId.value
    ? allQuestions(props.pack, includePreview()).filter((q) => q.unit_id === unitId.value)
    : allQuestions(props.pack, includePreview())
  order.value = random ? shuffled(pool) : pool
  idx.value = 0
  started.value = true
}

// 背题浏览即记进度（不产生答题事件，PRD FR-4.5）
watch(
  () => [started.value, idx.value] as const,
  ([s, i]) => {
    if (s && order.value[i]) markReciteViewed(order.value[i].id)
  },
)
watch(started, (s) => {
  if (s && order.value[idx.value]) markReciteViewed(order.value[idx.value].id)
})
watch(idx, (i) => {
  if (started.value && order.value[i]) markReciteViewed(order.value[i].id)
})

const memorized = computed(() => (order.value[idx.value] ? isMemorized(order.value[idx.value].id) : false))

function toggleMark() {
  const q = order.value[idx.value]
  if (q) toggleMemorized(q.id)
}
</script>

<template>
  <h1>背题模式{{ unitId ? ` · ${unitId}` : '（全部）' }}</h1>
  <div v-if="!started" class="card">
    <p class="muted">直接展示题干 + 答案 + 解析 + 溯源入口；可隐藏答案自测，标记「已记住」。不计入正确率。</p>
    <div class="btn-row">
      <button class="btn primary" @click="start(false)">顺序背题</button>
      <button class="btn" @click="start(true)">随机背题</button>
    </div>
  </div>
  <template v-else>
    <p class="muted">{{ idx + 1 }} / {{ order.length }}</p>
    <QuestionCard v-if="order[idx]" :key="order[idx].id" :question="order[idx]" mode="recite" />
    <div class="btn-row">
      <button class="btn" :disabled="idx === 0" @click="idx--">上一题</button>
      <button class="btn primary" :disabled="idx >= order.length - 1" @click="idx++">下一题</button>
      <button class="btn" :class="memorized ? 'ok' : ''" @click="toggleMark">{{ memorized ? '✓ 已记住' : '标记已记住' }}</button>
      <button class="btn" @click="started = false">结束</button>
    </div>
  </template>
</template>
