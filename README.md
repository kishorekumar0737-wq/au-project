# 🎓 AU Smart Campus Assistant

<div align="center">

![AU Smart Campus](https://img.shields.io/badge/Andhra%20University-Smart%20Campus-8B5CF6?style=for-the-badge&logo=graduation-cap)
![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql)

**AI-powered campus assistant for Andhra University**

*Navigate • Explore • Connect*

</div>

---

## ✨ Features

### 🤖 AI Chatbot
- Rule-based chatbot with intelligent responses
- Quick action buttons for common queries
- Real-time typing indicators
- Expandable to real AI integration

### 🗺️ Interactive Campus Map
- Visual representation of campus buildings
- Click-to-view location details
- Search functionality
- Coordinates display

### 📅 Events Management
- Filter events by category (Tech, Cultural, Sports)
- Event registration capability
- Date and venue information
- Colorful, animated cards

### 🔍 Lost & Found
- Report lost or found items
- Browse all reported items
- Contact information display
- Status tracking

### ⚙️ Admin Panel
- Add new events
- Add campus locations
- View statistics dashboard
- Content management

---

## 🛠️ Tech Stack

| Frontend | Backend | Database |
|----------|---------|----------|
| React 18 | Flask/Python | MySQL 8 |
| CSS3 + Animations | REST APIs | SQLAlchemy |
| Responsive Design | CORS enabled | Indexed queries |

---

## 📁 Project Structure

```
smart-campus-project/
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── App.css          # Styles & animations
│   │   └── index.js         # Entry point
│   └── package.json
│
├── backend/
│   ├── app.py               # Flask API server
│   └── requirements.txt     # Python dependencies
│
├── database/
│   └── schema.sql           # MySQL schema & data
│
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm
- Python 3.10+
- MySQL 8.0+

### 1️⃣ Clone & Setup Database

```bash
# Create MySQL database
mysql -u root -p < database/schema.sql
```

### 2️⃣ Start Backend Server

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
python app.py
```

Server runs at: `http://localhost:5000`

### 3️⃣ Start Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

App runs at: `http://localhost:3000`

---

## 🎨 Design Features

### Color Palette
| Color | Hex | Usage |
|-------|-----|-------|
| Purple | `#8B5CF6` | Primary accent |
| Pink | `#EC4899` | Secondary accent |
| Teal | `#14B8A6` | Success states |
| Orange | `#F97316` | Warnings |

### Animations
- ✨ Floating shapes in hero section
- 🎯 Smooth page transitions
- 💫 Hover effects on cards
- 📱 Responsive breakpoints

### Typography
- **Headings**: Space Grotesk
- **Body**: Outfit

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/chat` | Send message to chatbot |
| GET | `/api/locations` | Get all campus locations |
| GET | `/api/events` | Get all events |
| POST | `/api/events` | Add new event |
| GET | `/api/lost-items` | Get lost & found items |
| POST | `/api/lost-items` | Report new item |
| GET | `/api/stats` | Get campus statistics |

### Example: Chat API

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Where is the library?"}'
```

Response:
```json
{
  "response": "📚 The Central Library is located near the Arts College building...",
  "topic": "library",
  "status": "success"
}
```

---

## 📱 Responsive Breakpoints

| Device | Width | Layout |
|--------|-------|--------|
| Desktop | 1200px+ | Full grid layout |
| Tablet | 768px - 1199px | Adjusted columns |
| Mobile | < 768px | Single column + mobile nav |

---

## 🔮 Future Enhancements

- [ ] Real AI integration (GPT/Claude API)
- [ ] Google Maps / Leaflet integration
- [ ] Push notifications
- [ ] Voice assistant
- [ ] QR code scanning
- [ ] User authentication
- [ ] Mobile app (React Native)

---

## 👥 Team

**Developed for Tech Expo 2026**

Andhra University, Visakhapatnam

---

## 📄 License

MIT License - Feel free to use and modify!

---

<div align="center">

**Made with 💜 for Andhra University**

</div>
