# 🚀 AU Smart Campus - Complete Setup & Run Guide

## 📋 Prerequisites

Before starting, make sure you have these installed:

| Software | Version | Download Link |
|----------|---------|---------------|
| Node.js | 18+ | https://nodejs.org |
| Python | 3.10+ | https://python.org |
| MySQL | 8.0+ | https://dev.mysql.com/downloads/ |

### Check if already installed:
```bash
node --version      # Should show v18.x.x or higher
npm --version       # Should show 9.x.x or higher
python --version    # Should show 3.10.x or higher
mysql --version     # Should show 8.x.x
```

---

## 📁 Step 1: Organize Project Files

Create this folder structure and place your files:

```
C:\SmartCampus\                    (or any folder you prefer)
│
├── frontend\
│   ├── public\
│   │   └── index.html
│   ├── src\
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.js
│   └── package.json
│
├── backend\
│   ├── app.py
│   └── requirements.txt
│
└── database\
    └── schema.sql
```

---

## 🗄️ Step 2: Setup MySQL Database

### Option A: Using MySQL Command Line
```bash
# Login to MySQL
mysql -u root -p

# Enter your MySQL root password when prompted

# Run the schema file
source C:/SmartCampus/database/schema.sql

# Verify tables were created
USE au_smart_campus;
SHOW TABLES;
```

### Option B: Using MySQL Workbench
1. Open MySQL Workbench
2. Connect to your local MySQL server
3. File → Open SQL Script → Select `schema.sql`
4. Click the lightning bolt ⚡ to execute

---

## 🐍 Step 3: Start Backend Server

Open **Terminal/Command Prompt** and run:

```bash
# Navigate to backend folder
cd C:\SmartCampus\backend

# Create virtual environment (first time only)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Start the Flask server
python app.py
```

✅ **Success message:** `Running on http://0.0.0.0:5000`

**Keep this terminal open!**

---

## ⚛️ Step 4: Start Frontend Server

Open a **NEW Terminal/Command Prompt** and run:

```bash
# Navigate to frontend folder
cd C:\SmartCampus\frontend

# Install dependencies (first time only - takes 2-3 minutes)
npm install

# Start React development server
npm start
```

✅ **Success:** Browser opens automatically at `http://localhost:3000`

---

## 🌐 Step 5: Access from Other Devices (Same WiFi Network)

### Find Your Computer's IP Address

**Windows:**
```bash
ipconfig
```
Look for `IPv4 Address` under your WiFi adapter (e.g., `192.168.1.105`)

**Mac/Linux:**
```bash
ifconfig | grep "inet "
# or
ip addr show
```

### Modify Backend for Network Access

Edit `backend/app.py` - the last line should be:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
(This is already set correctly in your file)

### Modify Frontend for Network Access

**Method 1: Using Environment Variable**
```bash
# Windows Command Prompt
set HOST=0.0.0.0 && npm start

# Windows PowerShell
$env:HOST="0.0.0.0"; npm start

# Mac/Linux
HOST=0.0.0.0 npm start
```

**Method 2: Create `.env` file in frontend folder**
Create file: `frontend/.env`
```
HOST=0.0.0.0
DANGEROUSLY_DISABLE_HOST_CHECK=true
```

Then run `npm start` normally.

### Access from Other Device

On your phone/tablet/other computer (connected to same WiFi):

| Service | URL |
|---------|-----|
| Frontend | `http://YOUR_IP:3000` |
| Backend API | `http://YOUR_IP:5000` |

**Example:** If your IP is `192.168.1.105`:
- Open browser on phone → `http://192.168.1.105:3000`

---

## 🔧 Step 6: Connect Frontend to Backend API

Edit `frontend/src/App.jsx` to use your IP for API calls.

Find and update the fetch/axios URLs:
```javascript
// Change from:
fetch('http://localhost:5000/api/chat', ...)

// Change to (for network access):
fetch('http://192.168.1.105:5000/api/chat', ...)

// OR use this for automatic detection:
const API_URL = window.location.hostname === 'localhost' 
  ? 'http://localhost:5000' 
  : `http://${window.location.hostname}:5000`;
```

---

## 🔥 Windows Firewall (If Other Devices Can't Connect)

1. Open **Windows Defender Firewall**
2. Click **Advanced Settings**
3. Click **Inbound Rules** → **New Rule**
4. Select **Port** → Next
5. Select **TCP** → Specific ports: `3000, 5000`
6. Allow the connection → Next → Next
7. Name it "Smart Campus" → Finish

---

## 📱 Quick Access QR Code

Generate a QR code for easy mobile access:
1. Go to https://www.qr-code-generator.com/
2. Enter: `http://YOUR_IP:3000`
3. Scan with phone camera

---

## 🛑 Troubleshooting

| Problem | Solution |
|---------|----------|
| `npm: command not found` | Install Node.js and restart terminal |
| `python: command not found` | Install Python and add to PATH |
| Port 3000 already in use | Run `npx kill-port 3000` then try again |
| Port 5000 already in use | Run `npx kill-port 5000` then try again |
| MySQL connection error | Check MySQL service is running |
| CORS error in browser | Backend already has CORS enabled |
| Can't access from phone | Check firewall settings |
| Modules not found | Run `npm install` or `pip install -r requirements.txt` again |

---

## 🎯 Quick Start Commands (After First Setup)

Every time you want to run the project:

**Terminal 1 (Backend):**
```bash
cd C:\SmartCampus\backend
venv\Scripts\activate
python app.py
```

**Terminal 2 (Frontend):**
```bash
cd C:\SmartCampus\frontend
npm start
```

---

## 📊 Test API Endpoints

Open browser or use Postman:

| Test | URL |
|------|-----|
| API Home | http://localhost:5000/ |
| Locations | http://localhost:5000/api/locations |
| Events | http://localhost:5000/api/events |
| Lost Items | http://localhost:5000/api/lost-items |
| Stats | http://localhost:5000/api/stats |

---

## 🎉 You're Done!

Your AU Smart Campus Assistant should now be running:
- 💻 **Local:** http://localhost:3000
- 📱 **Network:** http://YOUR_IP:3000

Enjoy your Tech Expo! 🎓
