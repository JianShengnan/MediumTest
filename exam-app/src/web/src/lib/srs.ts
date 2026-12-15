import type { Grade, ReviewState } from './types'

export const GRADE_LABELS: Record<Grade, string> = {
  0: '忘记',
  1: '模糊',
  2: '记得',
  3: '简单',
}

/** 四档反馈的有序取值，供模板 v-for 使用（避免字符串键强转） */
export const GRADES: readonly Grade[] = [0, 1, 2, 3]

export function addDays(iso: string, days: number): string {
  const d = new Date(`${iso}T12:00:00Z`)
  d.setUTCDate(d.getUTCDate() + days)
  return d.toISOString().slice(0, 10)
}

/** Asia/Shanghai 当日日期（PRD：时区固定，不随设备时区变化）。 */
export function shanghaiToday(): string {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone: 'Asia/Shanghai',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(new Date())
}

/**
 * SM-2 简化版（PRD FR-1.3）：
 * ease 初始 2.5、下限 1.3；四档反馈 ease 调整 −0.20 / −0.15 / 0 / +0.15；
 * 间隔：新卡 1 天（简单 3 天）→ 第二次 6 天 → round(prev × ease)；忘记重置 1 天且 lapses+1。
 */
export function nextReviewState(
  prev: ReviewState | null,
  grade: Grade,
  today: string,
): ReviewState {
  let ease = prev?.ease ?? 2.5
  let lapses = prev?.lapses ?? 0
  const reps = (prev?.reps ?? 0) + 1
  let interval: number
  if (grade === 0) {
    ease = Math.max(1.3, ease - 0.2)
    interval = 1
    lapses += 1
  } else {
    if (grade === 1) ease = Math.max(1.3, ease - 0.15)
    if (grade === 3) ease = ease + 0.15
    if (reps === 1) interval = grade === 3 ? 3 : 1
    else if (reps === 2) interval = 6
    else interval = Math.round((prev?.interval ?? 1) * ease)
  }
  return { ease, interval, due: addDays(today, interval), reps, lapses, last: today }
}

/** 是否到期：due <= today（Asia/Shanghai）。 */
export function isDue(state: ReviewState, today: string): boolean {
  return state.due <= today
}
