# 使用官方 Python 3.11 轻量级镜像作为基础镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量，确保 Python 输出直接打印到终端，不进行缓冲
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 安装系统级依赖 (LibreOffice 用于文件转换)
# 使用 --no-install-recommends 减小体积，并清理 apt 缓存
RUN apt-get update && apt-get install -y --no-install-recommends \
    libreoffice \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 先拷贝依赖文件以利用 Docker 层缓存
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝项目所有文件到 /app 目录 (包括 .git 文件夹以满足测试环境需求)
COPY . .

# 暴露 FastAPI 默认端口 (8000)
EXPOSE 8000

# 启动命令：使用 uvicorn 运行服务，绑定到 0.0.0.0
# 模块路径已更新为重命名后的 processor_service
CMD ["uvicorn", "processor_service.routes.base:app", "--host", "0.0.0.0", "--port", "8000"]
