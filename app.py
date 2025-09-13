from flask import Flask, request, render_template, jsonify, send_file, after_this_request
import yt_dlp
import os
import uuid
import glob

app = Flask(__name__)
DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def clean_downloaded_files(keep_file=None):
    for file in glob.glob(f"{DOWNLOAD_DIR}/*"):
        # if keep_file and os.path.abspath(file) == os.path.abspath(keep_file):
        #  continue
        try:
            os.remove(file)
        except OSError:
            pass

def get_video_info(url):
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        return ydl.extract_info(url, download=False)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        if not url:
            return jsonify({"error": "请输入链接"})
        try:
            info = get_video_info(url)
            return render_template("index.html", info=info,url=url, formats=info.get("formats", []))
        except Exception as e:
            return jsonify({"error": str(e)})
    return render_template("index.html")


@app.route("/download", methods=["GET"])
def download():
    url = request.args.get("url")
    format_id = request.args.get("format_id")

    if not url or not format_id:
        return jsonify({"error": "缺少参数 url 或 format_id"})

    # 临时文件名
    filename = os.path.join(DOWNLOAD_DIR, f"{uuid.uuid4()}.%(ext)s")

    ydl_opts = {
        "quiet": True,
        "outtmpl": filename,
        "format": format_id,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            downloaded_file = ydl.prepare_filename(info)

        @after_this_request
        def cleanup(response):
            clean_downloaded_files()
            return response

        return send_file(downloaded_file, as_attachment=True)
    except Exception as e:
        return jsonify({"error": str(e)})


@app.route("/download_audio", methods=["GET"])
def download_audio():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "缺少参数 url"})

    filename = os.path.join(DOWNLOAD_DIR, f"{uuid.uuid4()}.%(ext)s")

    ydl_opts = {
        "quiet": True,
        "outtmpl": filename,
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",  # 也可以改成 "m4a"
                "preferredquality": "192",
            }
        ],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            downloaded_file = os.path.splitext(ydl.prepare_filename(info))[0] + ".mp3"

        @after_this_request
        def cleanup(response):
            clean_downloaded_files()
            return response

        return send_file(downloaded_file, as_attachment=True)
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route("/preview", methods=["GET"])
def preview():
    url = request.args.get("url")
    format_id = request.args.get("format_id")

    if not url or not format_id:
        return "缺少参数 url 或 format_id"

    try:
        ydl_opts = {"quiet": True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            # 找到对应的格式
            video_url = None
            for f in info.get("formats", []):
                if f["format_id"] == format_id:
                    video_url = f["url"]
                    break
        if not video_url:
            return "未找到视频播放地址"
        return render_template("preview.html", video_url=video_url, title=info.get("title", "预览"))
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)
