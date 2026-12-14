<script setup lang="ts">
import { computed } from 'vue'
import { allCards, contentVersion, includePreview } from '../lib/content'
import { dailyStats, exportData } from '../lib/store'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const stats = computed(() => {
  const ids = allCards(props.pack, includePreview()).map((c) => c.kb_id)
  return dailyStats(ids)
})

function download() {
  const blob = new Blob([exportData()], { type: 'application/json' })
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = `exam-app-export-${new Date().toISOString().slice(0, 10)}.json`
  a.click()
  URL.revokeObjectURL(a.href)
}
</script>

<template>
  <h1>学习报告</h1>
  <div class="grid-2">
    <div>
      <div class="card">
        <h2 style="margin-top: 0">今日（Asia/Shanghai）</h2>
        <table>
          <tr><td>答题数</td><td>{{ stats.answered }}</td></tr>
          <tr><td>正确率</td><td>{{ stats.accuracy }}%</td></tr>
          <tr><td>今日复习卡片</td><td>{{ stats.reviewedToday }}</td></tr>
          <tr><td>今日背题</td><td>{{ stats.recited }}</td></tr>
          <tr><td>待复习 / 新卡</td><td>{{ stats.due.review }} / {{ stats.due.fresh }}</td></tr>
          <tr><td>累计答题事件</td><td>{{ stats.totalEvents }}</td></tr>
        </table>
      </div>
      <div class="card">
        <h2 style="margin-top: 0">数据</h2>
        <p class="muted">内容版本：{{ contentVersion() }}（本地存储，M3 接入账号云同步）</p>
        <div class="btn-row">
          <button class="btn" @click="download">导出个人数据（JSON）</button>
        </div>
      </div>
    </div>
    <div class="card">
      <h2 style="margin-top: 0">说明</h2>
      <p class="muted">统计由本地答题事件聚合（对齐 PRD「事件追加 + 服务端聚合」口径，当前阶段聚合在前端本地完成）。</p>
    </div>
  </div>
</template>
