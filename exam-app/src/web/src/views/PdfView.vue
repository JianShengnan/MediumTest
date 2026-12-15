<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import * as pdfjsLib from 'pdfjs-dist'
import workerUrl from 'pdfjs-dist/build/pdf.worker.min.mjs?url'
import { getCourse } from '../lib/content'
import type { ContentPack } from '../lib/types'

pdfjsLib.GlobalWorkerOptions.workerSrc = workerUrl

const props = defineProps<{ pack: ContentPack }>()
const route = useRoute()
const unitId = String(route.params.unitId)
const from = route.query.from ? String(route.query.from) : ''
const targetPage = Math.max(1, parseInt(String(route.query.page ?? '1'), 10) || 1)

const course = getCourse(props.pack, unitId)
const numPages = ref(0)
const currentPage = ref(targetPage)
const failed = ref(false)
const errorMsg = ref('')
const bodyEl = ref<HTMLElement | null>(null)
const pageEls = ref<HTMLElement[]>([])
const pageHeights = ref<number[]>([])
const ratio = ref(1.414) // A4 默认宽高比，首页渲染后更新
const loading = ref(true)

let pdfDoc: pdfjsLib.PDFDocumentProxy | null = null
let observer: IntersectionObserver | null = null
const rendered = new Set<number>()

function setHeight(n: number, h: number) {
  if (pageHeights.value[n - 1] !== Math.round(h)) pageHeights.value[n - 1] = Math.round(h)
}

async function renderPage(n: number) {
  if (!pdfDoc || rendered.has(n) || !bodyEl.value) return
  const placeholder = pageEls.value[n - 1]
  if (!placeholder) return
  rendered.add(n)
  try {
    const page = await pdfDoc.getPage(n)
    const containerWidth = bodyEl.value.clientWidth
    const base = page.getViewport({ scale: 1 })
    const scale = containerWidth / base.width
    const viewport = page.getViewport({ scale })
    const canvas = document.createElement('canvas')
    const dpr = Math.min(window.devicePixelRatio || 1, 2)
    canvas.width = Math.floor(viewport.width * dpr)
    canvas.height = Math.floor(viewport.height * dpr)
    canvas.style.width = '100%'
    canvas.style.height = 'auto'
    const ctx = canvas.getContext('2d')!
    await page.render({
      canvasContext: ctx,
      viewport,
      transform: dpr > 1 ? [dpr, 0, 0, dpr, 0, 0] : undefined,
    }).promise
    placeholder.replaceChildren(canvas)
    setHeight(n, viewport.height)
    if (n === 1) ratio.value = base.height / base.width
  } catch (e) {
    rendered.delete(n)
    console.error(`page ${n} 渲染失败`, e)
  }
}

function ensureAround(center: number) {
  for (let n = center - 2; n <= center + 2; n++) {
    if (n >= 1 && n <= numPages.value) renderPage(n)
  }
}

function onScroll() {
  if (!bodyEl.value || !numPages.value) return
  const bodyRect = bodyEl.value.getBoundingClientRect()
  const center = bodyRect.top + bodyRect.height / 2
  let best = 1
  let bestDist = Infinity
  pageEls.value.forEach((el, i) => {
    const r = el.getBoundingClientRect()
    const mid = r.top + r.height / 2
    const d = Math.abs(mid - center)
    if (d < bestDist) {
      bestDist = d
      best = i + 1
    }
  })
  if (best !== currentPage.value) currentPage.value = best
  ensureAround(best)
}

function gotoPage(n: number) {
  const clamped = Math.min(Math.max(1, n), numPages.value || n)
  const el = pageEls.value[clamped - 1]
  if (el) {
    el.scrollIntoView({ block: 'start' })
    currentPage.value = clamped
    ensureAround(clamped)
  }
}

function onKeyInput(e: Event) {
  const v = parseInt((e.target as HTMLInputElement).value, 10)
  if (!isNaN(v)) gotoPage(v)
}

onMounted(async () => {
  try {
    pdfDoc = await pdfjsLib.getDocument({ url: `${import.meta.env.BASE_URL}pdf/${unitId}` }).promise
    numPages.value = pdfDoc.numPages
    pageHeights.value = new Array(pdfDoc.numPages).fill(0)
    await Promise.all([renderPage(Math.min(targetPage, pdfDoc.numPages)), renderPage(1)])
    loading.value = false
    observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            const idx = pageEls.value.indexOf(entry.target as HTMLElement)
            if (idx >= 0) renderPage(idx + 1)
          }
        }
      },
      { root: bodyEl.value, rootMargin: '250% 0px' },
    )
    pageEls.value.forEach((el) => observer!.observe(el))
    if (targetPage > 1) setTimeout(() => gotoPage(targetPage), 60)
    else ensureAround(targetPage)
  } catch (e) {
    failed.value = true
    errorMsg.value = e instanceof Error ? e.message : String(e)
    loading.value = false
  }
})

onBeforeUnmount(() => {
  observer?.disconnect()
  pdfDoc?.destroy()
})

function placeholderHeight(n: number): number {
  return pageHeights.value[n - 1] || Math.round((bodyEl.value?.clientWidth ?? 360) * ratio.value)
}
</script>

<template>
  <div class="pv-wrap">
    <div class="pv-toolbar">
      <div class="pv-bar-main">
        <button class="btn" @click="$router.back()">返回{{ from ? '来源' : '' }}</button>
        <span class="pv-file" :title="course?.pdf_name ?? unitId">{{ course?.pdf_name ?? unitId }}</span>
      </div>
      <div class="pv-pager">
        <button class="btn" :disabled="currentPage <= 1" @click="gotoPage(currentPage - 1)">‹</button>
        <input
          :value="currentPage"
          inputmode="numeric"
          aria-label="页码"
          @change="onKeyInput"
          @focusin="($event.target as HTMLInputElement).select()"
        />
        <span class="muted">/ {{ numPages }}</span>
        <button class="btn" :disabled="currentPage >= numPages" @click="gotoPage(currentPage + 1)">›</button>
      </div>
    </div>
    <div v-if="failed" class="card" style="margin: 16px">
      <span class="badge bad">PDF 加载失败</span>
      <p class="muted">{{ errorMsg }}</p>
      <button class="btn" @click="$router.back()">返回</button>
    </div>
    <div v-else ref="bodyEl" class="pv-body" @scroll.passive="onScroll">
      <div
        v-for="n in numPages"
        :key="n"
        :ref="(el) => { if (el) pageEls[n - 1] = el as HTMLElement }"
        class="pv-page"
        :class="{ current: n === currentPage }"
        :style="{ height: placeholderHeight(n) + 'px' }"
      >
        <span v-if="!rendered" class="muted">第 {{ n }} 页</span>
      </div>
    </div>
    <p v-if="loading" class="muted pv-loading">PDF 加载中…</p>
  </div>
</template>
