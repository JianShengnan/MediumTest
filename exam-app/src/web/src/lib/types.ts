export type QuestionType = 'single' | 'multi' | 'judge'

export interface Course {
  unit_id: string
  level: string
  role: 'extract' | 'golden_set'
  name: string
  pdf_path: string
  pdf_name: string
  pages: number
  sha256: string
}

export interface Option {
  key: string
  text: string
}

export interface Question {
  id: string
  unit_id: string
  type: QuestionType
  stem: string
  options: Option[]
  answer_keys: string[]
  explanation: string
  difficulty: number
  difficulty_inferred: boolean
  bloom: string
  bloom_inferred: boolean
  origin: 'generated' | 'source'
  score: number
  source_kb_id: string | null
  source_pdf: string
  source_pages: number[]
  course?: string | null
  chapter?: number | null
  verified: boolean
  version: number
}

export interface Card {
  kb_id: string
  unit_id: string
  title: string
  level?: string | null
  course?: string | null
  source_pdf?: string | null
  source_pages: number[]
  disposition?: string | null
  examability?: string | null
  evidence?: string | null
  verified: boolean
  revision: number
  points_md: string
  chart_md: string
  pitfalls_md: string
}

export interface ContentPack {
  content_version: string
  generated_at: string
  source: string
  pipeline: string
  courses: Course[]
  cards: { formal: Card[]; preview: Card[] }
  questions: { formal: Question[]; preview: Question[] }
}

export type Grade = 0 | 1 | 2 | 3 // 忘记 / 模糊 / 记得 / 简单

export interface ReviewState {
  ease: number
  interval: number
  due: string
  reps: number
  lapses: number
  last: string
}

export interface AnswerEvent {
  event_id: string
  q_id: string
  is_correct: boolean
  mode: 'practice' | 'exam' | 'mistake' | 'daily'
  occurred_at: string
}

export interface ExamResult {
  exam_id: string
  occurred_at: string
  total: number
  answered: number
  correct: number
  score: number
  full_score: number
  duration_s: number
}

export interface FeedbackEntry {
  feedback_id: string
  q_id: string
  kind: '答案有误' | '题干有误' | '解析有误' | '其他'
  comment: string
  created_at: string
}

export interface MistakeEntry {
  wrong_count: number
  last_wrong_at: string
  consecutive_correct: number
}

export interface ReciteEntry {
  view_count: number
  marked_memorized: boolean
  last_viewed_at: string
}
