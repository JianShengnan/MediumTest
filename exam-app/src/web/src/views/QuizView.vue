<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import QuestionCard from '../components/QuestionCard.vue'
import { allQuestions, includePreview, shuffled } from '../lib/content'
import { recordAnswer } from '../lib/store'
import type { ContentPack, Question } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const emit = defineEmits<{ (e: 'due-changed'): void }>()
const route = useRoute()
const unitId = computed(() => (route.params.unitId ? String(route.params.unitId) : ''))

const order = ref<Question[]>([])
const idx = ref(0)
const started = ref(false)
const answeredCount = ref(0)
const correctCount = ref(0)

function start(random: boolean) {
  const pool = unitId.value
    ? allQuestions(props.pack, includePreview()).filter((q) => q.unit_id === unitId.value)
    : allQuestions(props.pack, includePreview())
  order.value = random ? shuffled(pool) : pool
  idx.value = 0
  answeredCount.value = 0
  correctCount.value = 0
  started.value = true
}

function onAnswered(correct: boolean) {
  const q = order.value[idx.value]
  if (!q) return
  recordAnswer(q, correct, 'practice')
  answeredCount.value++
  if (correct) correctCount.value++
  emit('due-changed')
}

function next() {
  if (idx.value < order.value.length - 1) idx.value++
}
function prev() {
  if (idx.value > 0) idx.value--
}
</script>

<template>
  <h1>刷题{{ unitId ? ` · ${unitId}` : '（全部）' }}</h1>
  <div v-if="!started" class="card">
    <p class="muted">题库规模：{{ unitId ? '本单元' : '全部课程' }} {{ (unitId ? allQuestions(pack, includePreview()).filter((q) => q.unit_id === unitId) : allQuestions(pack, includePreview())).length }} 题</p>
    <div class="btn-row">
      <button class="btn primary" @click="start(false)">顺序练习</button>
      <button class="btn" @click="start(true)">随机练习</button>
    </div>
  </div>
  <template v-else>
    <p class="muted">{{ idx + 1 }} / {{ order.length }} · 已答 {{ answeredCount }} · 正确 {{ correctCount }}（{{ answeredCount ? Math.round((correctCount / answeredCount) * 100) : 0 }}%）</p>
    <QuestionCard
      v-if="order[idx]"
      :key="order[idx].id"
      :question="order[idx]"
      mode="quiz"
      :answered="onAnswered"
    />
    <div class="btn-row">
      <button class="btn" :disabled="idx === 0" @click="prev">上一题</button>
      <button class="btn primary" :disabled="idx >= order.length - 1" @click="next">下一题</button>
      <button class="btn" @click="started = false">结束</button>
    </div>
  </template>
</template>
