import { reactive } from 'vue'
import type { AnswerEvent, Card, ExamResult, FeedbackEntry, Grade, MistakeEntry, Question, ReciteEntry, ReviewState } from './types'
import { isDue, nextReviewState, shanghaiToday } from './srs'

const KEYS = {
  review: 'ea_review_v1',
  events: 'ea_events_v1',
  mistakes: 'ea_mistakes_v1',
  recite: 'ea_recite_v1',
  favorites: 'ea_favorites_v1',
  exams: 'ea_exams_v1',
  feedback: 'ea_feedback_v1',
} as const

function read<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(key)
    return raw ? (JSON.parse(raw) as T) : fallback
  } catch {
    return fallback
  }
}

function write(key: string, value: unknown) {
  localStorage.setItem(key, JSON.stringify(value))
}

function uuid(): string {
  return crypto.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(16).slice(2)}`
}

export const DAILY_NEW_LIMIT = 20
export const DAILY_REVIEW_LIMIT = 20
const MISTAKE_OUT_AFTER = 2 // 连续答对 2 次自动移出错题本（PRD FR-6.1）

interface State {
  review: Record<string, ReviewState>
  events: AnswerEvent[]
  mistakes: Record<string, MistakeEntry>
  recite: Record<string, ReciteEntry>
  favorites: Record<string, boolean>
  exams: ExamResult[]
  feedback: FeedbackEntry[]
  today: string
}

const state = reactive<State>({
  review: read(KEYS.review, {}),
  events: read(KEYS.events, []),
  mistakes: read(KEYS.mistakes, {}),
  recite: read(KEYS.recite, {}),
  favorites: read(KEYS.favorites, {}),
  exams: read(KEYS.exams, []),
  feedback: read(KEYS.feedback, []),
  today: shanghaiToday(),
})

function persist() {
  write(KEYS.review, state.review)
  write(KEYS.events, state.events)
  write(KEYS.mistakes, state.mistakes)
  write(KEYS.recite, state.recite)
  write(KEYS.favorites, state.favorites)
  write(KEYS.exams, state.exams)
  write(KEYS.feedback, state.feedback)
}

// ---- 记忆情况 ----
export function getReview(kbId: string): ReviewState | null {
  return state.review[kbId] ?? null
}

export function gradeCard(kbId: string, grade: Grade): ReviewState {
  const next = nextReviewState(state.review[kbId] ?? null, grade, state.today)
  state.review[kbId] = next
  persist()
  return next
}

export function dueCardIds(cardIds: string[]): string[] {
  return cardIds.filter((id) => {
    const s = state.review[id]
    return !s || isDue(s, state.today)
  })
}

export function isLearned(kbId: string): boolean {
  return !!state.review[kbId]
}

export function dueCounts(cardIds: string[]): { review: number; fresh: number } {
  let review = 0
  let fresh = 0
  for (const id of cardIds) {
    if (state.review[id]) {
      if (isDue(state.review[id], state.today)) review++
    } else fresh++
  }
  return { review, fresh }
}

// ---- 刷题情况 ----
export function recordAnswer(q: Question, isCorrect: boolean, mode: AnswerEvent['mode'] = 'practice') {
  state.events.push({
    event_id: uuid(),
    q_id: q.id,
    is_correct: isCorrect,
    mode,
    occurred_at: new Date().toISOString(),
  })
  const m = state.mistakes[q.id] ?? { wrong_count: 0, last_wrong_at: '', consecutive_correct: 0 }
  if (isCorrect) {
    m.consecutive_correct += 1
    if (m.consecutive_correct >= MISTAKE_OUT_AFTER && m.wrong_count > 0) {
      delete state.mistakes[q.id]
      persist()
      return
    }
  } else {
    m.wrong_count += 1
    m.consecutive_correct = 0
    m.last_wrong_at = new Date().toISOString()
    state.mistakes[q.id] = m
  }
  persist()
}

export function mistakeQuestionIds(): string[] {
  return Object.keys(state.mistakes)
}

// ---- 背题进度（不产生答题事件） ----
export function markReciteViewed(qId: string) {
  const e = state.recite[qId] ?? { view_count: 0, marked_memorized: false, last_viewed_at: '' }
  e.view_count += 1
  e.last_viewed_at = new Date().toISOString()
  state.recite[qId] = e
  persist()
}

export function toggleMemorized(qId: string): boolean {
  const e = state.recite[qId] ?? { view_count: 0, marked_memorized: false, last_viewed_at: '' }
  e.marked_memorized = !e.marked_memorized
  e.last_viewed_at = new Date().toISOString()
  state.recite[qId] = e
  persist()
  return e.marked_memorized
}

export function isMemorized(qId: string): boolean {
  return !!state.recite[qId]?.marked_memorized
}

// ---- 收藏 ----
export function toggleFavorite(id: string): boolean {
  if (state.favorites[id]) delete state.favorites[id]
  else state.favorites[id] = true
  persist()
  return !!state.favorites[id]
}

export function isFavorite(id: string): boolean {
  return !!state.favorites[id]
}

// ---- 模拟考试成绩 ----
export function recordExamResult(r: ExamResult) {
  state.exams.push(r)
  persist()
}

export function examHistory(): ExamResult[] {
  return [...state.exams].sort((a, b) => b.occurred_at.localeCompare(a.occurred_at))
}

// ---- 题目纠错反馈（本地收集，可导出上报） ----
export function addFeedback(qId: string, kind: FeedbackEntry['kind'], comment: string): FeedbackEntry {
  const entry: FeedbackEntry = {
    feedback_id: uuid(),
    q_id: qId,
    kind,
    comment,
    created_at: new Date().toISOString(),
  }
  state.feedback.push(entry)
  persist()
  return entry
}

export function feedbackList(): FeedbackEntry[] {
  return [...state.feedback].sort((a, b) => b.created_at.localeCompare(a.created_at))
}

// ---- 统计 ----
export function dailyStats(cardIds: string[]) {
  const today = state.today.slice(0, 10)
  const answered = state.events.filter((e) => e.occurred_at.slice(0, 10) === today)
  const recited = Object.values(state.recite).filter((e) => e.last_viewed_at.slice(0, 10) === today).length
  const reviewedToday = Object.values(state.review).filter((s) => s.last === state.today).length
  const total = answered.length
  const correct = answered.filter((e) => e.is_correct).length
  return {
    answered: total,
    correct,
    accuracy: total ? Math.round((correct / total) * 100) : 0,
    reviewedToday,
    recited,
    due: dueCounts(cardIds),
    totalEvents: state.events.length,
  }
}

// ---- 云同步（PRD FR-5.2/FR-5.3：事件追加 + 幂等聚合，LWW 冲突裁决） ----
export interface SyncState {
  events: AnswerEvent[]
  review: Record<string, ReviewState>
  recite: Record<string, ReciteEntry>
  mistakes: Record<string, MistakeEntry>
  favorites: Record<string, boolean>
}

export function syncState(): SyncState {
  return {
    events: [...state.events],
    review: { ...state.review },
    recite: { ...state.recite },
    mistakes: { ...state.mistakes },
    favorites: { ...state.favorites },
  }
}

export interface ApplyReport {
  events: number
  review: number
  recite: number
  mistakes: number
  favorites: number
}

/** 将服务端合并后的全量状态应用到本地（与 server/merge_rules.py 同口径）。 */
export function applyServerState(s: SyncState): ApplyReport {
  const report: ApplyReport = { events: 0, review: 0, recite: 0, mistakes: 0, favorites: 0 }

  const seen = new Set(state.events.map((e) => e.event_id))
  for (const e of s.events) {
    if (e.event_id && !seen.has(e.event_id)) {
      state.events.push(e)
      seen.add(e.event_id)
      report.events++
    }
  }
  // last-write-wins：按 ts 字段比较时间戳，远端更新才覆盖本地
  // （interface 无隐式索引签名，故以 object 约束 + 显式取字段）
  const lww = <T extends object>(
    local: Record<string, T>,
    remote: Record<string, T>,
    ts: string,
  ): number => {
    const stampOf = (v: T): string => String((v as unknown as Record<string, unknown>)[ts] ?? '')
    let n = 0
    for (const [k, v] of Object.entries(remote)) {
      const cur = local[k]
      if (!cur || stampOf(v) > stampOf(cur)) {
        local[k] = v
        if (cur) n++
      }
    }
    return n
  }
  report.review = lww(state.review, s.review, 'last')
  report.recite = lww(state.recite, s.recite, 'last_viewed_at')
  report.mistakes = lww(state.mistakes, s.mistakes, 'last_wrong_at')

  for (const [k, v] of Object.entries(s.favorites)) {
    if (v && !state.favorites[k]) {
      state.favorites[k] = true
      report.favorites++
    }
  }
  persist()
  return report
}

export function exportData(): string {
  return JSON.stringify(
    {
      review: state.review,
      events: state.events,
      mistakes: state.mistakes,
      recite: state.recite,
      favorites: state.favorites,
      exams: state.exams,
      feedback: state.feedback,
    },
    null,
    1,
  )
}
