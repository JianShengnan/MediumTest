import { reactive } from 'vue'
import { swipeIntent, type SwipeIntent } from './deck'

export interface SwipeDeckOptions {
  /** 手势命中后的语义回调 */
  onIntent: (intent: SwipeIntent) => void
  /**
   * 垂直手势是否交还原生滚动（返回 true 则不拦截、不判定）。
   * 典型实现：详情已展开时放行滚动，仅在页面顶部下滑时允许收起。
   */
  allowVerticalScroll?: (dy: number) => boolean
}

/**
 * 触摸手势 composable：主轴锁定 + 跟手位移 + 松手判定。
 * 只做手势识别，不持有业务状态；卡片位移由调用方消费 drag。
 */
export function useSwipeDeck(opts: SwipeDeckOptions) {
  const drag = reactive({ x: 0, y: 0, active: false })
  let startX = 0
  let startY = 0
  let startT = 0
  let dx = 0
  let dy = 0
  let axis: 'x' | 'y' | null = null

  function onTouchStart(e: TouchEvent) {
    if (e.touches.length !== 1) return
    const t = e.touches[0]
    startX = t.clientX
    startY = t.clientY
    startT = performance.now()
    dx = 0
    dy = 0
    axis = null
    drag.active = true
    drag.x = 0
    drag.y = 0
  }

  function onTouchMove(e: TouchEvent) {
    if (!drag.active || e.touches.length !== 1) return
    const t = e.touches[0]
    dx = t.clientX - startX
    dy = t.clientY - startY

    if (!axis) {
      // 8px 死区：避免手指刚接触时的抖动决定主轴
      if (Math.abs(dx) < 8 && Math.abs(dy) < 8) return
      axis = Math.abs(dx) >= Math.abs(dy) ? 'x' : 'y'
    }

    if (axis === 'x') {
      e.preventDefault() // 水平滑动时不触发浏览器横滑返回/页面平移
      drag.x = dx
      drag.y = dy
    }
  }

  function onTouchEnd() {
    if (!drag.active) return
    drag.active = false
    const settledAxis = axis
    axis = null
    const ms = performance.now() - startT
    drag.x = 0
    drag.y = 0

    if (settledAxis === 'y' && opts.allowVerticalScroll?.(dy)) return
    const intent = swipeIntent(dx, dy, ms)
    if (intent) opts.onIntent(intent)
  }

  function onTouchCancel() {
    drag.active = false
    drag.x = 0
    drag.y = 0
    axis = null
  }

  return { drag, onTouchStart, onTouchMove, onTouchEnd, onTouchCancel }
}
