# 使用轻量级 Python 镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 安装 ffmpeg（音频转换需要）
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# 拷贝项目文件
COPY . .

# 暴露端口
EXPOSE 5000

# 启动 Flask
CMD ["python", "app.py"]
