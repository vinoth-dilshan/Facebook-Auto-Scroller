# Facebook Auto Scroller

Auto-scroll Facebook with a modern dark UI.

## 🚀 Quick Start

### Method 1: Native (Recommended)
```powershell
pip install -r requirements.txt
python main.py
```

### Method 2: Docker
```powershell
docker build -t fb-scroller -f docker/Dockerfile .
docker run --rm fb-scroller
```

## 📋 Features
- Modern dark theme UI
- Auto-scrolls Facebook feed
- Waits for login automatically
- Adjustable scroll speed (1-10s)
- Real-time activity logging
- Start/Stop controls

## 🎮 How to Use
1. Click **START** button
2. Chrome opens with Facebook
3. **Manually login** in browser
4. Auto-scroll begins automatically
5. Adjust speed with delay setting
6. View logs in Activity panel
7. Click **STOP** to end

## 📁 Project Structure
```
facebook-auto-scroller/
├── src/              # Core logic
├── ui/               # GUI interface
├── assets/           # Styles
├── docker/           # Container setup
├── main.py          # Entry point
└── requirements.txt # Dependencies
```

## ⚠️ Important Notes
- Requires Chrome installed
- First run needs manual login
- Use reasonable scroll speeds
- For educational purposes
- Respect Facebook's Terms

## 🔧 Troubleshooting
**Chrome not found?** Install Chrome normally.
**Login not detected?** Login within 5 minutes.
**GUI issues?** Run natively, not Docker.
**Import errors?** Run `pip install -r requirements.txt`.

## 🐳 Docker Commands
```powershell
# Quick run
.\run-docker.ps1

# With persistent login
docker run --rm -v "$(pwd)/chrome-data:/root/.config/chromium" fb-scroller

# Stop all containers
docker stop $(docker ps -aq)
```

**Tip:** For best results, run natively on Windows.


