<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { allCards, allQuestions, includePreview, loadContent } from './lib/content'
import { dueCardIds } from './lib/store'
import { shanghaiToday } from './lib/srs'
import type { ContentPack } from './lib/types'

const pack = ref<ContentPack | null>(null)
const loadError = ref('')
const dueCount = ref(0)
const route = useRoute()

function applyTheme() {
  const theme = localStorage.getItem('ea_theme') ?? 'auto'
  if (theme === 'auto') document.documentElement.removeAttribute('data-theme')
  else document.documentElement.setAttribute('data-theme', theme)
}

function applyFontSize() {
  document.documentElement.setAttribute('data-fs', localStorage.getItem('ea_fs') ?? 'md')
}

function cycleFont() {
  const order = ['md', 'lg', 'xl']
  const cur = localStorage.getItem('ea_fs') ?? 'md'
  const next = order[(order.indexOf(cur) + 1) % order.length]
  localStorage.setItem('ea_fs', next)
  applyFontSize()
}

function cycleTheme() {
  const order = ['auto', 'light', 'dark']
  const cur = localStorage.getItem('ea_theme') ?? 'auto'
  const next = order[(order.indexOf(cur) + 1) % order.length]
  localStorage.setItem('ea_theme', next)
  applyTheme()
}

function refreshDue() {
  if (!pack.value) return
  const ids = allCards(pack.value, includePreview()).map((c) => c.kb_id)
  dueCount.value = dueCardIds(ids).length
}

onMounted(async () => {
  applyTheme()
  applyFontSize()
  try {
    pack.value = await loadContent()
    refreshDue()
  } catch (e) {
    loadError.value = e instanceof Error ? e.message : String(e)
  }
})
</script>

<template>
  <header class="topbar">
    <router-link to="/" class="brand">认证考试 · 记忆与刷题</router-link>
    <span class="spacer" />
    <nav>
      <router-link class="btn" to="/review">复习{{ dueCount ? `（${dueCount}）` : '' }}</router-link>
      <router-link class="btn" to="/quiz">刷题</router-link>
      <router-link class="btn" to="/exam">考试</router-link>
      <router-link class="btn" to="/recite">背题</router-link>
      <router-link class="btn" to="/mistakes">错题本</router-link>
      <router-link class="btn" to="/stats">统计</router-link>
    </nav>
    <router-link class="btn" to="/search" title="全文搜索">🔍</router-link>
    <button class="btn" title="切换深浅模式" @click="cycleTheme">◐</button>
    <button class="btn" title="切换字号" @click="cycleFont">A</button>
  </header>

  <main class="layout">
    <div v-if="loadError" class="card">
      <span class="badge bad">加载失败</span>
      <p class="muted">{{ loadError }}</p>
      <p class="muted">请先在仓库根运行：python3 exam-app/src/pipeline/sync_content.py</p>
    </div>
    <router-view v-else-if="pack" :pack="pack" @due-changed="refreshDue" />
    <p v-else class="muted">内容加载中…</p>
  </main>

  <nav class="tabbar">
    <router-link to="/" :class="{ active: route.path === '/' }">首页</router-link>
    <router-link to="/review" :class="{ active: route.path === '/review' }">复习</router-link>
    <router-link to="/quiz" :class="{ active: route.path.startsWith('/quiz') }">刷题</router-link>
    <router-link to="/recite" :class="{ active: route.path.startsWith('/recite') }">背题</router-link>
    <router-link to="/stats" :class="{ active: route.path === '/stats' }">统计</router-link>
  </nav>
</template>
