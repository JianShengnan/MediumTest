# 服务端镜像：FastAPI + Uvicorn（账号体系、云同步、原 PDF Range 取流）
# 构建上下文：仓库根目录
FROM python:3.12-slim

WORKDIR /app
COPY exam-app/src/server/requirements.txt ./
RUN pip install --no-cache-dir fastapi 'uvicorn[standard]'
COPY exam-app/src/server/ ./

# EXAM_APP_REPO：manifest.jsonl 与 pdfs/ 的挂载点（compose 中只读挂载）
# EXAM_APP_DB：SQLite 路径（compose 挂载命名卷 /data 持久化）
# EXAM_APP_INSECURE_COOKIE=1：仅 HTTP 内网调试使用；生产 HTTPS 不要设置
ENV EXAM_APP_REPO=/repo \
    EXAM_APP_DB=/data/exam_app.db \
    PYTHONUNBUFFERED=1

EXPOSE 8787
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8787"]
