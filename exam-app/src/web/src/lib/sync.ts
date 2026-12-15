/**
 * 客户端云同步层（PRD FR-5）：对接 exam-app/src/server 的 /api/sync/*。
 * - 会话凭据为服务端下发的 HttpOnly cookie，请求一律 credentials: 'include'
 * - 未配置服务器时所有函数抛错，UI 层捕获后降级为纯本地模式
 */
import { applyServerState, syncState, type SyncState } from './store'

const SERVER_KEY = 'ea_server_url'

export function serverUrl(): string {
  return (localStorage.getItem(SERVER_KEY) ?? '').replace(/\/+$/, '')
}

/**
 * 实际 API 前缀：优先用户配置的服务器地址；未配置时回落到同源部署前缀。
 * BASE_URL 为 '/' 时回落 ''（即 /api/...）；子路径部署（/exam/）时回落 '/exam'。
 */
export function apiBase(): string {
  return serverUrl() || import.meta.env.BASE_URL.replace(/\/$/, '')
}

export function setServerUrl(url: string) {
  const trimmed = url.trim().replace(/\/+$/, '')
  if (trimmed && !/^https?:\/\//.test(trimmed)) throw new Error('服务器地址需以 http(s):// 开头')
  localStorage.setItem(SERVER_KEY, trimmed)
}

async function api<T>(path: string, init?: RequestInit): Promise<T> {
  const base = apiBase()
  const res = await fetch(`${base}${path}`, {
    ...init,
    credentials: 'include',
    headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) },
  })
  if (res.status === 401) throw new Error('未登录或会话已过期，请先登录')
  if (!res.ok) throw new Error(`服务器错误：HTTP ${res.status}`)
  return (await res.json()) as T
}

export interface AuthUser {
  user_id: number
  login?: string
  email?: string | null
  phone?: string | null
}

export function register(login: string, password: string) {
  return api<AuthUser>('/api/register', { method: 'POST', body: JSON.stringify({ login, password }) })
}

export function login(login: string, password: string) {
  return api<AuthUser>('/api/login', { method: 'POST', body: JSON.stringify({ login, password }) })
}

export function logout() {
  return api<{ ok: boolean }>('/api/logout', { method: 'POST' })
}

export function me() {
  return api<AuthUser>('/api/me')
}

export interface SyncReport {
  adopted: Record<string, number>
  server_time: string
}

export async function pushAll(): Promise<SyncReport> {
  return api<SyncReport>('/api/sync/push', { method: 'POST', body: JSON.stringify(syncState()) })
}

export async function pullAll(): Promise<{ applied: ReturnType<typeof applyServerState>; state: SyncState }> {
  const state = await api<SyncState>('/api/sync/pull')
  return { applied: applyServerState(state), state }
}
