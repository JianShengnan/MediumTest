import type { ContentPack } from './types'

let cached: ContentPack | null = null

export function contentVersion(): string | null {
  return localStorage.getItem('ea_content_version')
}

export async function loadContent(): Promise<ContentPack> {
  // BASE_URL 由构建期 base 决定（根路径 '/'，子路径部署为 '/exam/' 等）
  const res = await fetch(`${import.meta.env.BASE_URL}content/content.json`)
  if (!res.ok) throw new Error(`content.json 加载失败：HTTP ${res.status}`)
  const pack = (await res.json()) as ContentPack
  cached = pack
  localStorage.setItem('ea_content_version', pack.content_version)
  return pack
}

export function allQuestions(pack: ContentPack, includePreview: boolean) {
  return includePreview ? [...pack.questions.formal, ...pack.questions.preview] : pack.questions.formal
}

export function allCards(pack: ContentPack, includePreview: boolean) {
  return includePreview ? [...pack.cards.formal, ...pack.cards.preview] : pack.cards.formal
}

export function includePreview(): boolean {
  // 恒含预览包：当前正式包为空（verified 全 false），按 PRD FR-3.4 以预览内容开放。
  // 不再持久化该开关（历史版本曾把 '0' 写入 localStorage 导致全程空数据），
  // 待「正式/预览」切换 UI 落地时再恢复持久化。
  return true
}

export function getCourse(pack: ContentPack, unitId: string) {
  return pack.courses.find((c) => c.unit_id === unitId)
}

export function questionsOfUnit(pack: ContentPack, unitId: string, includePreview: boolean) {
  return allQuestions(pack, includePreview).filter((q) => q.unit_id === unitId)
}

export function cardsOfUnit(pack: ContentPack, unitId: string, includePreview: boolean) {
  return allCards(pack, includePreview).filter((c) => c.unit_id === unitId)
}

export function shuffled<T>(arr: T[]): T[] {
  const a = [...arr]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}
