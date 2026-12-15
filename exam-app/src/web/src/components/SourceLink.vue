<script setup lang="ts">
/**
 * 统一溯源入口（PRD FR-2.2）：卡片徽标 / 题目解析 / 背题模式三处共用。
 * 多页逐个渲染；无页码（如 golden_raw 真题）时显示禁用说明。
 */
const props = defineProps<{
  unitId?: string | null
  pages?: number[] | null
  from?: string
}>()

function target(page: number): string {
  const from = props.from ? `&from=${encodeURIComponent(props.from)}` : ''
  return `/pdf/${props.unitId}?page=${page}${from}`
}
</script>

<template>
  <span v-if="unitId && pages && pages.length" class="sourcelinks">
    <router-link v-for="p in pages" :key="p" class="badge" :to="target(p)">
      查看原 PDF 第 {{ p }} 页
    </router-link>
  </span>
  <span v-else class="badge warn">无页码溯源</span>
</template>
