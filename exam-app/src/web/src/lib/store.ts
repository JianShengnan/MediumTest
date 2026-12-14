import { reactive } from 'vue'
import type { AnswerEvent, Card, Grade, MistakeEntry, Question, ReciteEntry, ReviewState } from './types'
import { isDue, nextReviewState, shanghaiToday } from './srs'

const KEYS = {
  review: 'ea_review_v1',
  events: 'ea_events_v1',
  mistakes: 'ea_mistakes_v1',
  recite: 'ea_recite_v1',
  favorites: 'ea_favorites_v1',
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
  today: string
}

const state = reactive<State>({
  review: read(KEYS.review, {}),
  events: read(KEYS.events, []),
  mistakes: read(KEYS.mistakes, {}),
  recite: read(KEYS.recite, {}),
  favorites: read(KEYS.favorites, {}),
  today: shanghaiToday(),
})

function persist() {
  write(KEYS.review, state.review)
  write(KEYS.events, state.events)
  write(KEYS.mistakes, state.mistakes)
  write(KEYS.recite, state.recite)
  write(KEYS.favorites, state.favorites)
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
export function recordAnswer(q: Question, isCorrect: boolean, mode: 'practice' | 'mistake') {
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

export function exportData(): string {
  return JSON.stringify(
    { review: state.review, events: state.events, mistakes: state.mistakes, recite: state.recite, favorites: state.favorites },
    null,
    1,
  )
}
