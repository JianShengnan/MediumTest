import type { Question } from './types'

/** 判题纯函数（PRD FR-4.1）：multi 完全匹配，single/judge 单键相等。 */
export function judge(
  type: Question['type'],
  answerKeys: string[],
  userKeys: string[],
): boolean {
  const a = [...answerKeys].sort().join('')
  const u = [...userKeys].sort().join('')
  return a.length > 0 && a === u
}
