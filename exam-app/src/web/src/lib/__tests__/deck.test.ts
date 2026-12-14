import { describe, expect, it } from 'vitest'
import { clampIndex, deckPercent, stepIndex, swipeIntent } from '../deck'

describe('swipeIntent 主轴锁定（PRD FR-1.5）', () => {
  it('水平左/右 → next/prev', () => {
    expect(swipeIntent(-80, 6, 180)).toBe('next')
    expect(swipeIntent(80, -6, 180)).toBe('prev')
  })
  it('垂直上/下 → reveal/hide', () => {
    expect(swipeIntent(4, -80, 180)).toBe('reveal')
    expect(swipeIntent(-4, 80, 180)).toBe('hide')
  })
  it('斜向抖动（两轴接近）不触发任何意图', () => {
    expect(swipeIntent(60, 55, 200)).toBeNull()
    expect(swipeIntent(-55, 60, 200)).toBeNull()
  })
  it('垂直位移远大于水平时不误切卡', () => {
    // 上滑展开时手指常有 10–20px 横向偏移
    expect(swipeIntent(18, -90, 250)).toBe('reveal')
  })
})

describe('swipeIntent 阈值', () => {
  it('慢拖：位移不足 48px 不触发', () => {
    expect(swipeIntent(30, 0, 900)).toBeNull()
    expect(swipeIntent(0, -30, 900)).toBeNull()
  })
  it('慢拖：达到 48px 触发', () => {
    expect(swipeIntent(-48, 0, 900)).toBe('next')
    expect(swipeIntent(0, 48, 900)).toBe('hide')
  })
  it('快滑：24px 即可触发（时长 ≤ 320ms）', () => {
    expect(swipeIntent(-24, 0, 200)).toBe('next')
    expect(swipeIntent(0, -24, 200)).toBe('reveal')
  })
  it('超时不成快滑：同样 24px 无效', () => {
    expect(swipeIntent(-24, 0, 600)).toBeNull()
  })
  it('零位移不触发', () => {
    expect(swipeIntent(0, 0, 100)).toBeNull()
  })
  it('可覆盖阈值参数', () => {
    expect(swipeIntent(-30, 0, 900, { minDistance: 24 })).toBe('next')
    expect(swipeIntent(-30, 0, 200, { flickDistance: 40 })).toBeNull()
  })
})

describe('索引与进度', () => {
  it('clampIndex 夹紧端点，空队列返回 -1', () => {
    expect(clampIndex(-3, 5)).toBe(0)
    expect(clampIndex(9, 5)).toBe(4)
    expect(clampIndex(2, 5)).toBe(2)
    expect(clampIndex(0, 0)).toBe(-1)
  })
  it('stepIndex 不循环', () => {
    expect(stepIndex(0, -1, 5)).toBe(0)
    expect(stepIndex(4, 1, 5)).toBe(4)
    expect(stepIndex(2, 1, 5)).toBe(3)
  })
  it('deckPercent 首尾与空队列', () => {
    expect(deckPercent(0, 4)).toBe(25)
    expect(deckPercent(3, 4)).toBe(100)
    expect(deckPercent(0, 0)).toBe(0)
  })
})
