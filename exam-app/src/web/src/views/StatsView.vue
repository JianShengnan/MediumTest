<script setup lang="ts">
import { computed, ref } from 'vue'
import { allCards, contentVersion, includePreview } from '../lib/content'
import { dailyStats, examHistory, exportData, feedbackList } from '../lib/store'
import * as sync from '../lib/sync'
import type { ContentPack } from '../lib/types'

const props = defineProps<{ pack: ContentPack }>()
const stats = computed(() => {
  const ids = allCards(props.pack, includePreview()).map((c) => c.kb_id)
  return dailyStats(ids)
})
const exams = computed(() => examHistory().slice(0, 5))
const feedback = computed(() => feedbackList())

// ---- 云同步面板 ----
const serverInput = ref(sync.serverUrl())
// 同源部署（Docker + /exam/ 前缀）下无需手填地址，默认直接可用
const serverOn = ref(true)
const authUser = ref<sync.AuthUser | null>(null)
const loginId = ref('')
const loginPw = ref('')
const syncMsg = ref('')
const syncing = ref(false)

sync
  .me()
  .then((u) => {
    authUser.value = u
    syncMsg.value = '会话有效'
  })
  .catch(() => {})

function saveServer() {
  try {
    sync.setServerUrl(serverInput.value)
    serverOn.value = true
    syncMsg.value = '服务器地址已保存'
    if (serverOn.value) sync.me().then((u) => (authUser.value = u)).catch(() => (authUser.value = null))
  } catch (e) {
    syncMsg.value = e instanceof Error ? e.message : String(e)
  }
}

async function doAuth(mode: 'login' | 'register') {
  syncMsg.value = ''
  try {
    authUser.value = mode === 'login' ? await sync.login(loginId.value, loginPw.value) : await sync.register(loginId.value, loginPw.value)
    loginPw.value = ''
    syncMsg.value = mode === 'login' ? '登录成功' : '注册并登录成功'
  } catch (e) {
    syncMsg.value = e instanceof Error ? e.message : String(e)
  }
}

async function doLogout() {
  try {
    await sync.logout()
  } catch { /* 忽略 */ }
  authUser.value = null
  syncMsg.value = '已退出登录'
}

async function doSync() {
  syncing.value = true
  syncMsg.value = ''
  try {
    const push = await sync.pushAll()
    const pull = await sync.pullAll()
    const a = push.adopted
    const p = pull.applied
    syncMsg.value = `同步完成：上传 ${a.events + a.review + a.recite + a.mistakes + a.favorites} 条，合并下发 ${
      p.events + p.review + p.recite + p.mistakes + p.favorites
    } 条`
  } catch (e) {
    syncMsg.value = e instanceof Error ? e.message : String(e)
  } finally {
    syncing.value = false
  }
}

function download(name: string, text: string) {
  const blob = new Blob([text], { type: 'application/json' })
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = name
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
        <h2 style="margin-top: 0">模拟考试成绩</h2>
        <table v-if="exams.length">
          <tr><th>时间</th><th>得分</th><th>答对</th><th>用时</th></tr>
          <tr v-for="e in exams" :key="e.exam_id">
            <td>{{ e.occurred_at.slice(0, 16).replace('T', ' ') }}</td>
            <td>{{ e.score }} / {{ e.full_score }}</td>
            <td>{{ e.correct }} / {{ e.total }}</td>
            <td>{{ Math.round(e.duration_s / 60) }} 分钟</td>
          </tr>
        </table>
        <p v-else class="muted">还没有考试记录，去「考试」页来一场。</p>
      </div>

      <div class="card">
        <h2 style="margin-top: 0">题目纠错反馈（{{ feedback.length }}）</h2>
        <p v-if="!feedback.length" class="muted">暂无反馈。刷题时点题目卡上的「⚑ 反馈」可上报问题。</p>
        <div v-for="f in feedback" :key="f.feedback_id" class="fb-item">
          <p class="muted" style="margin: 0">
            <span class="badge warn">{{ f.kind }}</span>
            {{ f.q_id }} · {{ f.created_at.slice(0, 16).replace('T', ' ') }}
          </p>
          <p v-if="f.comment" style="margin: 4px 0 0">{{ f.comment }}</p>
        </div>
        <div class="btn-row">
          <button class="btn" :disabled="!feedback.length" @click="download(`feedback-${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(feedback, null, 1))">
            导出反馈（JSON）
          </button>
        </div>
      </div>
    </div>

    <div>
      <div class="card">
        <h2 style="margin-top: 0">云同步</h2>
        <template v-if="serverOn">
          <p class="muted">服务器：{{ serverInput || '同源（本站）' }}</p>
          <p v-if="authUser" class="muted">
            已登录：{{ authUser.email ?? authUser.phone ?? authUser.login ?? authUser.user_id }}
            <button class="btn" style="min-height: 32px" @click="doLogout">退出</button>
          </p>
          <template v-else>
            <p class="muted">登录后多端同步记忆与刷题进度。</p>
            <input v-model="loginId" class="sync-input" placeholder="邮箱或手机号" />
            <input v-model="loginPw" class="sync-input" type="password" placeholder="密码（≥8 位）" @keyup.enter="doAuth('login')" />
            <div class="btn-row">
              <button class="btn primary" @click="doAuth('login')">登录</button>
              <button class="btn" @click="doAuth('register')">注册</button>
            </div>
          </template>
          <div class="btn-row">
            <button class="btn primary" :disabled="!authUser || syncing" @click="doSync">
              {{ syncing ? '同步中…' : '立即同步' }}
            </button>
            <button class="btn" @click="serverOn = false">更改服务器</button>
          </div>
        </template>
        <template v-else>
          <input v-model="serverInput" class="sync-input" placeholder="同步服务器地址，如 https://exam.example.com" @keyup.enter="saveServer" />
          <div class="btn-row">
            <button class="btn primary" @click="saveServer">保存</button>
          </div>
          <p class="muted">不配置也可以：所有进度保存在本机浏览器，可随时「导出个人数据」备份。</p>
        </template>
        <p v-if="syncMsg" class="muted">{{ syncMsg }}</p>
      </div>

      <div class="card">
        <h2 style="margin-top: 0">数据</h2>
        <p class="muted">内容版本：{{ contentVersion() }}</p>
        <div class="btn-row">
          <button class="btn" @click="download(`exam-app-export-${new Date().toISOString().slice(0, 10)}.json`, exportData())">
            导出个人数据（JSON）
          </button>
        </div>
      </div>

      <div class="card">
        <h2 style="margin-top: 0">说明</h2>
        <p class="muted">
          统计由本地答题事件聚合，对齐 PRD「事件追加 + 服务端幂等聚合」口径；同步采用逐条时间戳
          last-write-wins（复习按 last、背题按 last_viewed_at、错题按 last_wrong_at），事件按 event_id 幂等去重。
        </p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sync-input {
  width: 100%;
  box-sizing: border-box;
  min-height: 44px;
  padding: 10px 12px;
  margin: 6px 0;
  border-radius: 10px;
  border: 1px solid var(--border, #ccc);
  background: transparent;
  color: inherit;
}
.fb-item { margin: 8px 0; }
</style>
