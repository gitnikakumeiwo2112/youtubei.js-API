from flask import Flask, jsonify
import yt_dlp

app = Flask(__name__)

@app.route("/api/stream/<video_id>")
def get_stream(video_id):
    url = f"https://www.youtube.com/watch?v={video_id}"

    ydl_opts = {
        "format": "bestvideo+bestaudio",
        "quiet": True,
        "noplaylist": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            # audio+video のフォーマットだけ抽出
            formats = [
                {
                    "format_id": f["format_id"],
                    "url": f["url"],
                    "ext": f.get("ext"),
                    "height": f.get("height"),
                    "width": f.get("width"),
                    "acodec": f.get("acodec"),
                    "vcodec": f.get("vcodec")
                }
                for f in info["formats"]
                if f.get("acodec") != "none" and f.get("vcodec") != "none"
            ]
        return jsonify(formats)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
