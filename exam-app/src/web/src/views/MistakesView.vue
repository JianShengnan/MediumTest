<script setup lang="ts">
import { computed, ref } from 'vue'
import QuestionCard from '../components/QuestionCard.vue'
import { allQuestions, includePreview } from '../lib/content'
import { mistakeQuestionIds, recordAnswer } from '../lib/store'
import type { ContentPack, Question } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const emit = defineEmits<{ (e: 'due-changed'): void }>()

const pool = computed(() => {
  const ids = new Set(mistakeQuestionIds())
  return allQuestions(props.pack, includePreview()).filter((q) => ids.has(q.id))
})
const order = ref<Question[]>([])
const idx = ref(0)
const started = ref(false)

function start() {
  // 按错误次数降序近似：错题本本身按收录顺序，此处保持稳定顺序重做
  order.value = pool.value
  idx.value = 0
  started.value = true
}

function onAnswered(correct: boolean) {
  const q = order.value[idx.value]
  if (!q) return
  recordAnswer(q, correct, 'mistake')
  emit('due-changed')
  if (correct && idx.value < order.value.length - 1) idx.value++
}
</script>

<template>
  <h1>错题本</h1>
  <p class="muted">共 {{ pool.length }} 题 · 连续答对 2 次自动移出（PRD FR-6.1）</p>
  <div v-if="!started" class="card">
    <div class="btn-row">
      <button class="btn primary" :disabled="!pool.length" @click="start">开始错题重做</button>
    </div>
    <p v-if="!pool.length" class="muted">暂无错题。</p>
  </div>
  <template v-else>
    <p class="muted">{{ idx + 1 }} / {{ order.length }}</p>
    <QuestionCard v-if="order[idx]" :key="order[idx].id" :question="order[idx]" mode="quiz" :answered="onAnswered" />
    <div class="btn-row">
      <button class="btn" :disabled="idx === 0" @click="idx--">上一题</button>
      <button class="btn primary" :disabled="idx >= order.length - 1" @click="idx++">下一题</button>
      <button class="btn" @click="started = false">结束</button>
    </div>
  </template>
</template>
