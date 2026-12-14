import { defineConfig, type Plugin } from 'vite'
import vue from '@vitejs/plugin-vue'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const here = path.dirname(fileURLToPath(import.meta.url))
const repoRoot = path.resolve(here, '../../..')

type PdfEntry = { file: string; pages: number }
function loadPdfMap(): Record<string, PdfEntry> {
  const file = path.join(repoRoot, 'manifest.jsonl')
  const map: Record<string, PdfEntry> = {}
  for (const line of fs.readFileSync(file, 'utf-8').split('\n')) {
    if (!line.trim()) continue
    const row = JSON.parse(line)
    if (row.unit_id) map[row.unit_id] = { file: path.join(repoRoot, row.path), pages: row.pages }
  }
  return map
}

/** 开发期 PDF 取流中间件：/pdf/<unit_id>，支持 HTTP Range（206）。 */
function pdfMiddleware(): Plugin {
  return {
    name: 'dev-pdf-server',
    configureServer(server) {
      const pdfMap = loadPdfMap()
      server.middlewares.use('/pdf/', (req, res, next) => {
        const raw = (req.url ?? '').split('?')[0]
        const unitId = decodeURIComponent(raw.replace(/^\//, ''))
        const entry = pdfMap[unitId]
        if (!entry || !fs.existsSync(entry.file)) {
          res.statusCode = 404
          res.end(`pdf not found for unit ${unitId}`)
          return
        }
        const stat = fs.statSync(entry.file)
        const range = req.headers.range
        const baseHeaders: Record<string, string> = {
          'Content-Type': 'application/pdf',
          'Accept-Ranges': 'bytes',
          'Cache-Control': 'no-cache',
        }
        if (range) {
          const m = /bytes=(\d*)-(\d*)/.exec(String(range))
          let start = m && m[1] ? parseInt(m[1], 10) : 0
          let end = m && m[2] ? parseInt(m[2], 10) : stat.size - 1
          if (isNaN(start) || isNaN(end) || start > end || start >= stat.size) {
            res.statusCode = 416
            res.setHeader('Content-Range', `bytes */${stat.size}`)
            res.end()
            return
          }
          end = Math.min(end, stat.size - 1)
          res.writeHead(206, {
            ...baseHeaders,
            'Content-Range': `bytes ${start}-${end}/${stat.size}`,
            'Content-Length': end - start + 1,
          })
          fs.createReadStream(entry.file, { start, end }).pipe(res)
        } else {
          res.writeHead(200, { ...baseHeaders, 'Content-Length': stat.size })
          fs.createReadStream(entry.file).pipe(res)
        }
      })
    },
  }
}

// 部署前缀：默认根路径；子路径部署（如 https://域名/exam/）时传 VITE_BASE=/exam/
const base = process.env.VITE_BASE || '/'

export default defineConfig({
  base,
  plugins: [vue(), pdfMiddleware()],
  resolve: { alias: { '@': path.resolve(here, 'src') } },
  server: { port: 5174 },
})
