from flask import Flask, request, jsonify, send_file, render_template_string
from flask_cors import CORS
import yt_dlp
import os
import re
import threading
import uuid
import tempfile
import shutil

app = Flask(__name__)
CORS(app)

# Temp folder for downloads (auto-cleaned)
TEMP_DIR = tempfile.gettempdir()

# In-memory task tracker
tasks = {}


def detect_platform(url):
    if re.search(r'youtube\.com|youtu\.be', url):
        return 'youtube'
    elif re.search(r'pinterest\.com|pin\.it', url):
        return 'pinterest'
    return 'unknown'


def do_download(task_id, url, out_dir):
    tasks[task_id]['status'] = 'downloading'

    def progress_hook(d):
        if d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            downloaded = d.get('downloaded_bytes', 0)
            if total > 0:
                tasks[task_id]['progress'] = int(downloaded / total * 100)
        elif d['status'] == 'finished':
            tasks[task_id]['progress'] = 99

    ydl_opts = {
        'outtmpl': os.path.join(out_dir, '%(title)s.%(ext)s'),
        'progress_hooks': [progress_hook],
        'quiet': True,
        'no_warnings': True,
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'merge_output_format': 'mp4',
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            # Find the downloaded file
            expected = ydl.prepare_filename(info)
            base = os.path.splitext(expected)[0]
            filepath = None
            for ext in ['.mp4', '.mkv', '.webm', '.mov', '.avi']:
                candidate = base + ext
                if os.path.exists(candidate):
                    filepath = candidate
                    break
            # Fallback: find any file in out_dir
            if not filepath:
                files = os.listdir(out_dir)
                if files:
                    filepath = os.path.join(out_dir, files[0])

            if filepath and os.path.exists(filepath):
                tasks[task_id]['status'] = 'done'
                tasks[task_id]['progress'] = 100
                tasks[task_id]['filepath'] = filepath
                tasks[task_id]['filename'] = os.path.basename(filepath)
                tasks[task_id]['title'] = info.get('title', 'video')
            else:
                tasks[task_id]['status'] = 'error'
                tasks[task_id]['error'] = 'Could not locate downloaded file'
    except Exception as e:
        tasks[task_id]['status'] = 'error'
        tasks[task_id]['error'] = str(e)


@app.route('/')
def index():
    with open(os.path.join(os.path.dirname(__file__), 'index.html'), 'r') as f:
        return f.read()


@app.route('/api/download', methods=['POST'])
def start_download():
    data = request.get_json()
    url = (data or {}).get('url', '').strip()

    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    platform = detect_platform(url)
    if platform == 'unknown':
        return jsonify({'error': 'Only YouTube and Pinterest URLs are supported'}), 400

    task_id = str(uuid.uuid4())
    out_dir = os.path.join(TEMP_DIR, f'vs_{task_id}')
    os.makedirs(out_dir, exist_ok=True)

    tasks[task_id] = {
        'status': 'queued',
        'progress': 0,
        'filepath': None,
        'filename': '',
        'error': '',
        'out_dir': out_dir,
        'platform': platform
    }

    thread = threading.Thread(target=do_download, args=(task_id, url, out_dir), daemon=True)
    thread.start()

    return jsonify({'task_id': task_id, 'platform': platform})


@app.route('/api/status/<task_id>')
def get_status(task_id):
    task = tasks.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify({
        'status': task['status'],
        'progress': task['progress'],
        'filename': task.get('filename', ''),
        'error': task.get('error', ''),
        'title': task.get('title', '')
    })


@app.route('/api/file/<task_id>')
def serve_file(task_id):
    task = tasks.get(task_id)
    if not task or task['status'] != 'done':
        return jsonify({'error': 'File not ready'}), 404

    filepath = task.get('filepath')
    if not filepath or not os.path.exists(filepath):
        return jsonify({'error': 'File not found on server'}), 404

    filename = task.get('filename', 'video.mp4')

    def cleanup():
        try:
            out_dir = task.get('out_dir')
            if out_dir and os.path.exists(out_dir):
                shutil.rmtree(out_dir, ignore_errors=True)
            tasks.pop(task_id, None)
        except Exception:
            pass

    response = send_file(
        filepath,
        as_attachment=True,
        download_name=filename,
        mimetype='video/mp4'
    )
    # Clean up after sending
    threading.Thread(target=cleanup, daemon=True).start()
    return response


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'\n✅ VideoSnatch running at http://127.0.0.1:{port}\n')
    app.run(host='0.0.0.0', port=port, debug=False)