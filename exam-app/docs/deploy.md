# 部署指南（Docker）

## 架构

```
浏览器 → Nginx(web:80) ─┬─ /            静态前端（Vue 构建产物）
                        ├─ /api/*  → server:8787  FastAPI（注册/登录/同步）
                        ├─ /pdf/*  → server:8787  原 PDF Range 取流（206）
                        └─ /content/* 内容包（构建期由 sync_content.py 生成）
```

- **server 容器**：挂载宿主 `manifest.jsonl` 与 `pdfs/`（只读，PDF 不进镜像）；
  SQLite 落在命名卷 `exam-app-data`（`/data/exam_app.db`）。
- **web 容器**：三阶段构建——Python 管道生成 `content.json` → Node 构建 → Nginx 运行时。
  上游知识点/题目更新后，重新 `up -d --build web` 即得到新内容包。

## 步骤（服务器上）

```bash
git clone <仓库> && cd <仓库目录>          # 或 git pull 更新
docker compose -f exam-app/docker/docker-compose.yml up -d --build
```

前端入口：`http://<服务器 IP 或域名>:8080`。

验证：

```bash
curl http://127.0.0.1:8080/api/health                 # {"ok":true,...}
curl -H 'Range: bytes=0-1023' -I http://127.0.0.1:8080/pdf/u-034   # 应返回 206
```

## HTTPS（生产必做）

云同步的会话 cookie 默认带 `secure` 标记，**纯 HTTP 下登录态不会保存**。
两种方式：

1. 外层用 Caddy 自动签发证书，反代到 `8080`（推荐，最省事）：

   ```
   exam.example.com {
       reverse_proxy 127.0.0.1:8080
   }
   ```

2. 或暂时纯 HTTP 调试：在 compose 的 `server.environment` 取消
   `EXAM_APP_INSECURE_COOKIE: "1"` 注释（仅限内网调试，不要长期暴露公网）。

前端「统计 → 云同步」里服务器地址填同域即可（如 `https://exam.example.com`），
无需跨域配置。

## 数据与备份

- 用户数据全在 `exam-app-data` 卷内，备份：`docker run --rm -v exam-app_exam-app-data:/data -v $PWD:/backup alpine tar czf /backup/exam-app-data.tgz -C /data .`
- 内容包为构建产物，随时可由仓库数据重建，无需备份。
