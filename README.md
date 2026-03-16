# 🎬 VideoSnatch — YouTube & Pinterest Downloader

## Project Structure
```
video-downloader/
├── app.py            ← Python Flask backend
├── index.html        ← Frontend website
├── requirements.txt  ← Python dependencies
└── downloads/        ← Videos saved here automatically
```

## ✅ Setup Instructions

### Step 1 — Install Python dependencies
Open a terminal in VS Code and run:
```bash
pip install -r requirements.txt
```

### Step 2 — Run the backend server
```bash
python app.py
```
You'll see:
```
✅ Server running at http://127.0.0.1:5000
📁 Downloads saved to: /path/to/downloads
```

### Step 3 — Open the website
Open `index.html` in VS Code and use the **Live Server** extension  
(Right-click → "Open with Live Server")  
OR just open `http://127.0.0.1:5000` directly in your browser.

## 🎯 How to Use
1. Paste a YouTube or Pinterest video URL
2. Click **Download**
3. Watch the progress bar
4. Video is saved to the `downloads/` folder automatically!

## 📦 Supported Platforms
- ✅ YouTube (youtube.com, youtu.be)
- ✅ Pinterest (pinterest.com, pin.it)

## 🛠️ VS Code Extensions Recommended
- Python (ms-python.python)
- Live Server (ritwickdey.LiveServer)
