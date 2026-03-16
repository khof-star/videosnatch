# 🚀 VideoSnatch — Deploy to Railway (Free, Public URL)

## Files in this project
```
videosnatch/
├── app.py            ← Flask backend (Python)
├── index.html        ← Website frontend
├── requirements.txt  ← Python packages
├── Procfile          ← Tells Railway how to start the app
├── runtime.txt       ← Python version
└── .gitignore        ← Files to exclude from Git
```

---

## ✅ Step 1 — Test Locally First

```bash
# Install packages
pip install -r requirements.txt

# Run the server
python app.py

# Open browser → http://127.0.0.1:5000
```

---

## 🌐 Step 2 — Deploy to Railway (FREE public URL)

Railway gives you a free public HTTPS URL like:
`https://videosnatch-production.up.railway.app`

### 2a — Push code to GitHub

1. Go to https://github.com and create a **New Repository** (name it `videosnatch`)
2. On your computer, open terminal in the project folder and run:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/videosnatch.git
git push -u origin main
```

### 2b — Deploy on Railway

1. Go to **https://railway.app** → Sign up free (use GitHub login)
2. Click **"New Project"**
3. Click **"Deploy from GitHub repo"**
4. Select your `videosnatch` repository
5. Railway auto-detects Python and deploys it!
6. Click **"Settings"** → **"Generate Domain"** → you get your free URL!

That's it — your app is live! 🎉

---

## 🌐 Alternative: Deploy to Render (also FREE)

1. Go to **https://render.com** → Sign up free
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repo
4. Set:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120`
5. Click **Deploy** → get your free URL!

---

## ❓ Why NOT Netlify?

Netlify only hosts **static websites** (HTML/CSS/JS).
It cannot run Python code. Your app needs a Python backend
to actually download videos, so you need Railway or Render.

---

## 🎯 How the app works for users

1. User pastes YouTube or Pinterest URL
2. Server (Python) downloads the video to a temp folder
3. Server sends the video file directly to the user's browser
4. Browser saves it to the user's **Downloads folder** automatically
5. Temp file is deleted from server after sending

No files are permanently stored on the server!
