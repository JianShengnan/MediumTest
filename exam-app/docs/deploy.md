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

- 用户数据全在 `exam-app-data` 卷内，备份：`docker run --rm -v exam-app_docker_exam-app-data:/data -v $PWD:/backup alpine tar czf /backup/exam-app-data.tgz -C /data .`
- 内容包为构建产物，随时可由仓库数据重建，无需备份。

---

## 生产实例：212.64.29.21（子路径 `/exam/` 部署）

该机已有 `salary` 栈占用 80/443 与证书（`jsn1024.cn`），因此本应用以**子路径**挂在
`https://jsn1024.cn/exam/`，不新增端口、不新增证书。

### 1. 目录布局

| 用途 | 路径 |
| --- | --- |
| 仓库内容（manifest / pdfs / knowledge / questions / exam-app） | `/home/ubuntu/exam-repo` |
| 服务器侧部署覆盖（不进仓库） | `/home/ubuntu/exam-deploy/compose.override.yml` |

覆盖文件内容：

```yaml
services:
  web:
    build:
      args:
        VITE_BASE: /exam/          # 子路径构建
    networks:
      default:
      salary-net:
        aliases: [exam-web]        # 让既有 nginx 能按名字反代

networks:
  salary-net:
    external: true
    name: salary-tracker_salary-net
```

### 2. 构建与启动

```bash
cd /home/ubuntu/exam-repo/exam-app/docker
sudo docker compose -f docker-compose.yml \
     -f /home/ubuntu/exam-deploy/compose.override.yml up -d --build
```

### 3. 既有 Nginx 增加反代（一次性）

在 `/home/ubuntu/salary-tracker/nginx-locations.conf` 末尾追加（先 `cp` 备份）：

```nginx
location = /exam { return 301 /exam/; }

location ^~ /exam/ {
    proxy_pass http://exam-web:80/;        # 尾斜杠：剥掉 /exam/ 前缀
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_request_buffering off;           # PDF Range 分段取流必需
    proxy_buffering off;
    client_max_body_size 32m;
    proxy_read_timeout 300s;
}
```

校验并热加载（**必须先确认 exam-web 容器已运行**，否则 upstream 解析失败）：

```bash
sudo docker exec salary-frontend nginx -t && sudo docker exec salary-frontend nginx -s reload
```

### 4. 验证

```bash
curl -s https://jsn1024.cn/exam/ -o /dev/null -w '%{http_code}\n'                    # 200
curl -s https://jsn1024.cn/exam/content/content.json | head -c 120                   # 内容包 JSON
curl -s -D- -o /dev/null -H 'Range: bytes=0-1023' https://jsn1024.cn/exam/pdf/u-034 | head -3   # 206
```

### 5. 更新流程

```bash
# 本地：改内容或代码后同步（务必排除 macOS 的 ._ 元数据文件）
rsync -az --delete --exclude node_modules --exclude dist --exclude '._*' \
      --exclude '*.db' --exclude '*.pem' \
      -e "ssh -i exam-app/workboard.pem" exam-app/ ubuntu@212.64.29.21:/home/ubuntu/exam-repo/exam-app/

# 服务器：重建并重启
cd /home/ubuntu/exam-repo/exam-app/docker && \
sudo docker compose -f docker-compose.yml -f /home/ubuntu/exam-deploy/compose.override.yml up -d --build
```

### 6. 注意事项

- **不要用 `tar` 从 macOS 直接打包上传**：会带入 `._xxx` 资源叉文件（形如 `._u-054.jsonl`），
  内容管道会把它当单元产物并报 `unit_id 不在 manifest`。管道已加过滤作为兜底，但传输侧仍应排除。
- 该机内存 1.9 GB、2 核，构建期已加 2 GB swap（`/swap2.img`）；`npm ci` 约需 8–15 分钟。
- HTTPS 由外层 nginx 终结，cookie 保持 `secure`，**不要**设置 `EXAM_APP_INSECURE_COOKIE`。
