/**
 * 卡片浏览器的手势判定与队列纯函数（无副作用，便于单测）。
 *
 * 语义（与 PRD FR-1.5「卡片记忆手势」一致）：
 * - 左右滑：上一张 / 下一张
 * - 上滑：展开详情（翻到背面）
 * - 下滑：收起详情（回到正面）
 * 判定先锁主轴（|主轴位移| ≥ |副轴| × axisRatio），再比阈值，
 * 避免斜向抖动同时触发切卡与展开。
 */

export type SwipeIntent = 'prev' | 'next' | 'reveal' | 'hide'

export interface SwipeOptions {
  /** 主轴位移至少为副轴的倍数（默认 1.2） */
  axisRatio?: number
  /** 慢拖位移阈值，px（默认 48） */
  minDistance?: number
  /** 快滑位移阈值，px（默认 24） */
  flickDistance?: number
  /** 快滑时长上限，ms（默认 320） */
  fastMs?: number
}

/**
 * 将一次触摸位移翻译成意图。
 * @param dx 水平位移，右为正
 * @param dy 垂直位移，下为正
 * @param ms 手势耗时（毫秒）；未知时传 0，只按距离判定
 */
export function swipeIntent(dx: number, dy: number, ms = 0, opts: SwipeOptions = {}): SwipeIntent | null {
  const { axisRatio = 1.2, minDistance = 48, flickDistance = 24, fastMs = 320 } = opts
  const ax = Math.abs(dx)
  const ay = Math.abs(dy)
  if (ax === 0 && ay === 0) return null

  const fast = ms > 0 && ms <= fastMs

  if (ax >= ay * axisRatio) {
    if (ax < (fast ? flickDistance : minDistance)) return null
    return dx < 0 ? 'next' : 'prev'
  }
  if (ay >= ax * axisRatio) {
    if (ay < (fast ? flickDistance : minDistance)) return null
    return dy < 0 ? 'reveal' : 'hide'
  }
  return null
}

/** 索引夹紧到 [0, len-1]；空队列返回 -1。 */
export function clampIndex(index: number, len: number): number {
  if (len <= 0) return -1
  if (index < 0) return 0
  if (index > len - 1) return len - 1
  return index
}

/** 按方向平移索引，越界时保持在端点（不循环，避免长队列跳回起点）。 */
export function stepIndex(index: number, delta: number, len: number): number {
  return clampIndex(index + delta, len)
}

/** 进度百分比（0–100），空队列为 0。 */
export function deckPercent(index: number, len: number): number {
  if (len <= 0) return 0
  return Math.round(((index + 1) / len) * 100)
}
