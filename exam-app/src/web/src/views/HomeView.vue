<script setup lang="ts">
import { computed, ref } from 'vue'
import { allCards, includePreview } from '../lib/content'
import { dueCounts } from '../lib/store'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()

const levels = ['初级', '中级', '高级']

// 展开状态：级别默认只展开第一个（初级），组默认折叠；记住用户操作
const openLevels = ref<Record<string, boolean>>({ 初级: true })
const openGroups = ref<Record<string, boolean>>({})
// 课程卡片自身的折叠状态（key: unit_id）
const openLeaves = ref<Record<string, boolean>>({})

function toggleLevel(lv: string) {
  openLevels.value[lv] = !openLevels.value[lv]
}
function toggleGroup(key: string) {
  openGroups.value[key] = !openGroups.value[key]
}
function toggleLeaf(unitId: string) {
  openLeaves.value[unitId] = !openLeaves.value[unitId]
}

/** 三级树：级别 → 组（真题集 / 单元课程）→ 课程条目 */
const tree = computed(() =>
  levels.map((lv) => {
    const courses = props.pack.courses
      .filter((c) => c.level === lv)
      .sort((a, b) => a.unit_id.localeCompare(b.unit_id))
    const golden = courses.filter((c) => c.role === 'golden_set')
    const extract = courses.filter((c) => c.role === 'extract')
    const groups = [
      { key: `${lv}:golden`, title: '真题集', courses: golden },
      { key: `${lv}:extract`, title: '单元课程', courses: extract },
    ].filter((g) => g.courses.length > 0)
    const withContent = courses.filter((c) => qCount(c.unit_id) + cCount(c.unit_id) > 0).length
    return { level: lv, groups, total: courses.length, withContent }
  }),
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

  <div class="tree">
    <div v-for="lv in tree" :key="lv.level" class="tree-level" :class="{ open: openLevels[lv.level] }">
      <!-- 一级：级别 -->
      <button class="tree-row level-row" :aria-expanded="!!openLevels[lv.level]" @click="toggleLevel(lv.level)">
        <span class="chevron">▸</span>
        <span class="tree-title">{{ lv.level }}</span>
        <span class="tree-meta">
          {{ lv.total }} 个单元 · {{ lv.withContent }} 个含内容
        </span>
      </button>

      <!-- 二级：组（真题集 / 单元课程） -->
      <div v-if="openLevels[lv.level]" class="tree-children">
        <div v-for="g in lv.groups" :key="g.key" class="tree-group" :class="{ open: openGroups[g.key] }">
          <button class="tree-row group-row" :aria-expanded="!!openGroups[g.key]" @click="toggleGroup(g.key)">
            <span class="chevron">▸</span>
            <span class="tree-title">{{ g.title }}</span>
            <span class="tree-meta">{{ g.courses.length }} 个</span>
          </button>

          <!-- 三级：课程条目（可折叠卡片） -->
          <div v-if="openGroups[g.key]" class="tree-leaves">
            <div v-for="c in g.courses" :key="c.unit_id" class="leaf" :class="{ open: openLeaves[c.unit_id] }">
              <button
                class="leaf-head"
                :aria-expanded="!!openLeaves[c.unit_id]"
                @click="toggleLeaf(c.unit_id)"
              >
                <span class="chevron">▸</span>
                <span class="leaf-name">
                  <span v-if="c.role === 'golden_set'" class="badge">真题集</span>
                  {{ c.name }}
                </span>
                <span class="leaf-quick">
                  题目 {{ qCount(c.unit_id) }}
                </span>
              </button>
              <div v-if="openLeaves[c.unit_id]" class="leaf-body">
                <p class="leaf-meta">
                  {{ c.unit_id }} · {{ c.pages }} 页 · 卡片 {{ cCount(c.unit_id) }} · 题目 {{ qCount(c.unit_id) }} ·
                  待复习 {{ dueOf(c.unit_id).review + dueOf(c.unit_id).fresh }}
                </p>
                <div class="btn-row">
                  <router-link class="btn primary" :to="`/course/${c.unit_id}`">进入课程</router-link>
                  <router-link class="btn" :to="`/quiz/${c.unit_id}`">章节练习</router-link>
                  <router-link class="btn" :to="`/recite/${c.unit_id}`">背题模式</router-link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <p class="muted" style="margin-top: 16px">折叠只影响显示，所有课程随时可展开直达。</p>
  </div>
</template>

<style scoped>
.tree { margin-top: var(--space-2); }
.tree-level { border-bottom: 1px solid var(--border); }
.tree-row {
  display: flex;
  align-items: center;
  gap: 10px;
  width: 100%;
  min-height: 52px;
  padding: 10px 4px;
  background: none;
  border: 0;
  color: var(--fg);
  cursor: pointer;
  text-align: left;
}
.tree-row:hover .tree-title { color: var(--primary); }
.level-row .tree-title { font-family: var(--font-display); font-size: var(--fs-lg); }
.group-row .tree-title { font-family: var(--font-display); font-size: var(--fs-md); font-weight: 500; }
.chevron {
  display: inline-block;
  width: 16px;
  color: var(--muted);
  transition: transform var(--dur-fast) ease-out;
  transform-origin: center;
}
.open > .tree-row .chevron { transform: rotate(90deg); color: var(--primary); }
.tree-title { flex: 1; }
.tree-meta { color: var(--muted); font-size: var(--fs-xs); font-variant-numeric: tabular-nums; }

.tree-children { padding-left: 18px; border-left: 2px solid var(--border); margin-left: 6px; }
.tree-group { border-top: 1px dashed var(--border); }
.tree-group .group-row { min-height: 44px; padding: 6px 4px; }

.tree-leaves { padding: 0 0 8px 18px; }
.leaf {
  margin: 4px 0;
  border: 1px solid var(--border);
  border-left: 2px solid var(--border);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  background: var(--card);
  transition: border-color var(--dur-fast) ease-out;
}
.leaf.open { border-left-color: var(--primary); }
.leaf:hover { border-color: var(--primary); }
.leaf-head {
  display: flex;
  align-items: center;
  gap: 8px;
  width: 100%;
  min-height: 48px;
  padding: 8px 10px;
  background: none;
  border: 0;
  color: var(--fg);
  cursor: pointer;
  text-align: left;
}
.leaf.open .chevron { transform: rotate(90deg); color: var(--primary); }
.leaf-name { flex: 1; font-weight: 500; }
.leaf-quick { color: var(--muted); font-size: var(--fs-xs); font-variant-numeric: tabular-nums; white-space: nowrap; }
.leaf-body { padding: 0 10px 10px 34px; }
.leaf-meta { display: block; color: var(--muted); font-size: var(--fs-xs); margin: 0 0 4px; }

@media (prefers-reduced-motion: reduce) {
  .chevron { transition: none; }
}
</style>
