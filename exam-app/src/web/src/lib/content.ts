import type { ContentPack } from './types'

let cached: ContentPack | null = null

export function contentVersion(): string | null {
  return localStorage.getItem('ea_content_version')
}

export async function loadContent(includePreview: boolean): Promise<ContentPack> {
  const res = await fetch('/content/content.json')
  if (!res.ok) throw new Error(`content.json 加载失败：HTTP ${res.status}`)
  const pack = (await res.json()) as ContentPack
  cached = pack
  localStorage.setItem('ea_content_version', pack.content_version)
  localStorage.setItem('ea_include_preview', includePreview ? '1' : '0')
  return pack
}

export function allQuestions(pack: ContentPack, includePreview: boolean) {
  return includePreview ? [...pack.questions.formal, ...pack.questions.preview] : pack.questions.formal
}

export function allCards(pack: ContentPack, includePreview: boolean) {
  return includePreview ? [...pack.cards.formal, ...pack.cards.preview] : pack.cards.formal
}

export function includePreview(): boolean {
  // 默认包含预览包：正式包为空时（verified 全 false）以预览内容开放（PRD FR-3.4）。
  // 仅当用户显式关闭（'0'）时才只用正式包。
  return localStorage.getItem('ea_include_preview') !== '0'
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
