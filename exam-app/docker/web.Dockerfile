# 前端镜像：三阶段构建（内容管道 → Vite 构建 → Nginx 运行时）
# 构建上下文：仓库根目录（docker compose -f exam-app/docker/docker-compose.yml build）

# ---- 阶段 1：运行内容同步管道，生成 content.json ----
FROM python:3.12-slim AS content
WORKDIR /repo
COPY manifest.jsonl ./
COPY knowledge/ ./knowledge/
COPY questions/ ./questions/
COPY exam-app/src/pipeline/ ./exam-app/src/pipeline/
RUN python3 exam-app/src/pipeline/sync_content.py \
      --output /repo/content.json --source docker-build

# ---- 阶段 2：前端构建 ----
FROM node:22-alpine AS build
# 部署前缀：'/' 为根路径；子路径部署（如 https://域名/exam/）传 /exam/
ARG VITE_BASE=/
# npm 源：留空用官方源；国内网络可传 https://registry.npmmirror.com
ARG NPM_REGISTRY=""
ENV VITE_BASE=$VITE_BASE
WORKDIR /app
COPY exam-app/src/web/package.json exam-app/src/web/package-lock.json* ./
RUN if [ -n "$NPM_REGISTRY" ]; then npm config set registry "$NPM_REGISTRY"; fi && \
    npm ci --no-audit --no-fund
COPY exam-app/src/web/ ./
COPY --from=content /repo/content.json ./public/content/content.json
RUN npm run build

# ---- 阶段 3：Nginx 运行时 ----
FROM nginx:1.27-alpine
COPY --from=build /app/dist/ /usr/share/nginx/html/
COPY exam-app/docker/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
