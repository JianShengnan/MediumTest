import { describe, expect, it } from 'vitest'
import { judge } from '../judge'
import { addDays, GRADE_LABELS, nextReviewState, shanghaiToday } from '../srs'

describe('judge 纯函数（PRD FR-4.1）', () => {
  it('single 正确/错误', () => {
    expect(judge('single', ['B'], ['B'])).toBe(true)
    expect(judge('single', ['B'], ['A'])).toBe(false)
    expect(judge('single', ['B'], [])).toBe(false)
  })
  it('multi 完全匹配（漏选/错选均错，不设部分分）', () => {
    expect(judge('multi', ['A', 'B', 'D', 'E'], ['A', 'B', 'D', 'E'])).toBe(true)
    expect(judge('multi', ['A', 'B', 'D', 'E'], ['A', 'B'])).toBe(false)
    expect(judge('multi', ['A', 'C'], ['C', 'A'])).toBe(true)
    expect(judge('multi', ['A', 'C'], ['A', 'C', 'D'])).toBe(false)
  })
  it('judge 以 A=正确 / B=错误 判定', () => {
    expect(judge('judge', ['A'], ['A'])).toBe(true)
    expect(judge('judge', ['A'], ['B'])).toBe(false)
  })
})

describe('SRS nextReviewState（PRD FR-1.3）', () => {
  const today = '2026-12-14'
  it('新卡：忘记/模糊/记得 → 1 天，简单 → 3 天', () => {
    expect(nextReviewState(null, 0, today).interval).toBe(1)
    expect(nextReviewState(null, 1, today).interval).toBe(1)
    expect(nextReviewState(null, 2, today).interval).toBe(1)
    expect(nextReviewState(null, 3, today).interval).toBe(3)
  })
  it('第二次复习 → 6 天', () => {
    const first = nextReviewState(null, 2, today)
    expect(nextReviewState(first, 2, today).interval).toBe(6)
  })
  it('之后按 prev × ease 取整', () => {
    const s1 = nextReviewState(null, 2, today)
    const s2 = nextReviewState(s1, 2, today)
    const s3 = nextReviewState(s2, 2, today)
    expect(s3.interval).toBe(Math.round(6 * s3.ease))
  })
  it('忘记：ease −0.20、interval 重置 1、lapses+1、due=+1 天', () => {
    const base = { ease: 2.5, interval: 20, due: today, reps: 5, lapses: 0, last: today }
    const out = nextReviewState(base, 0, today)
    expect(out.ease).toBeCloseTo(2.3)
    expect(out.interval).toBe(1)
    expect(out.lapses).toBe(1)
    expect(out.due).toBe(addDays(today, 1))
  })
  it('简单：ease +0.15；模糊：ease −0.15 且不低于 1.3', () => {
    const low = { ease: 1.35, interval: 6, due: today, reps: 3, lapses: 0, last: today }
    expect(nextReviewState(low, 1, today).ease).toBe(1.3)
    const base = { ease: 2.5, interval: 6, due: today, reps: 3, lapses: 0, last: today }
    expect(nextReviewState(base, 3, today).ease).toBeCloseTo(2.65)
  })
  it('due 判定与标签', () => {
    const s = nextReviewState(null, 2, today)
    expect(s.due).toBe(addDays(today, 1))
    expect(GRADE_LABELS[2]).toBe('记得')
    expect(shanghaiToday()).toMatch(/^\d{4}-\d{2}-\d{2}$/)
  })
})
