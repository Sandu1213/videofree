
# YouTube 视频信息 & 下载网站 (基于 yt-dlp + Flask + Docker)

## 📖 项目介绍

这是一个基于 **Flask + yt-dlp** 的小型 Web 应用，
可以通过输入 YouTube等视频链接获取对应视频的信息（标题、作者、时长、缩略图、观看次数等），并展示所有可用的下载格式。

功能包括：

* 查看视频基本信息
* 列出所有可用视频 / 音频格式（分辨率、文件大小、编码等）
* 点击“下载”按钮下载指定格式
* 点击“下载音频”按钮，直接提取音频并转为 MP3
* **下载完成后自动清理 `downloads/` 文件夹**，避免文件积压

此项目仅用于学习和研究，不建议公开部署到互联网环境。

---

## ⚙️ 环境要求

* Python 3.8+
* pip
* [ffmpeg](https://ffmpeg.org/download.html) （必须安装，否则音频转换功能无法使用）
* Docker（可选，用于容器部署）

---

## 🚀 安装与运行方式

### 1️⃣ 本地运行

1. 克隆或下载本项目

   ```bash
   git clone https://github.com/Sandu1213/videofree.git
   cd videofree
   ```

2. 创建虚拟环境（可选）

   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate      # Windows
   ```

3. 安装依赖

   ```bash
   pip install -r requirements.txt
   ```

4. 安装 `ffmpeg`

   * macOS（Homebrew）：

     ```bash
     brew install ffmpeg
     ```
   * Ubuntu / Debian：

     ```bash
     sudo apt update && sudo apt install ffmpeg -y
     ```
   * Windows：
     [下载 ffmpeg.exe](https://www.gyan.dev/ffmpeg/builds/) 并添加到系统 PATH。

5. 启动服务：

   ```bash
   python app.py
   ```

6. 浏览器访问：

   ```
   http://127.0.0.1:5000
   ```

---

### 2️⃣ Docker 部署

在项目根目录下已经提供 Dockerfile：

#### 构建镜像

```bash
docker build -t youtube-info .
```

#### 运行容器

```bash
docker run -it --rm -p 5000:5000 youtube-info
```

或使用 **docker-compose**：

```bash
docker-compose up --build
```

访问地址：
👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

#### 特性

* `downloads/` 文件夹挂载为容器卷
* 下载完成后，后台会自动清理旧文件，只保留最新下载文件

---

## 📂 项目结构

```
youtube-info-downloader/
│── app.py                # Flask 主程序
│── static/
│    └── default_thumbnail.png   # 默认视频封面
│── templates/
│    └── index.html        # 主页面模板
│    └── preview.html      # 预览页面模板
│── downloads/             # 下载临时文件存放目录
│── Dockerfile             # Docker 镜像构建文件
│── docker-compose.yml     # Docker Compose 配置
│── requirements.txt       # Python 依赖
│── README.md              # 使用说明
```

---

## 🌱 功能亮点

* 查询视频信息
* 列出所有可用格式（视频 & 音频）
* 点击“下载”直接下载指定格式
* 点击“下载音频”提取最佳音频并转换 MP3
* 自动清理 `downloads/` 文件夹，避免占用空间

---

## 🌱 未来扩展方向

* [ ] 支持下载 **播放列表**
* [ ] 增加用户选择 **下载目录**
* [ ] 前端界面美化（Bootstrap / Tailwind）
* [ ] 异步下载任务队列（避免大文件阻塞 Flask
---

## ⚠️ 声明

本项目仅用于学习和技术研究。
请勿用于任何侵犯版权的用途，若造成法律问题，后果自负。
