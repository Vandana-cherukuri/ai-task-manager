# 🧠 AI Task Manager

A lightweight AI-powered task management application that helps users create, analyze, and manage tasks efficiently.  
The system uses AI to break down task descriptions into actionable steps and assigns priority automatically.

## 🚀 Features

- Create tasks with title and description
- AI-powered task analysis (steps + priority)
- View all tasks in a clean UI
- Mark tasks as completed
- Graceful AI fallback when API key is unavailable
- Fully decoupled frontend and backend

## 🏗️ Tech Stack

### Backend
- Python
- Flask (REST API)
- SQLAlchemy ORM
- SQLite (relational database)

### Frontend
- React (Vite)
- JavaScript
- CSS (custom, component-scoped)

### AI
- OpenAI API (optional)
- Fallback logic for reliability during demos

---

## 📂 Project Structure
ai-task-manager
│
├── backend
│ ├── app.py
│ ├── models.py
│ ├── routes.py
│ ├── ai_helper.py
│ ├── config.py
│ └── requirements.txt
│
├── frontend
│ ├── src
│ │ ├── components
│ │ │ ├── TaskForm.jsx
│ │ │ ├── TaskList.jsx
│ │ │ └── *.css
│ │ ├── api.js
│ │ ├── App.jsx
│ │ ├── App.css
│ │ ├── index.css
│ │ └── main.jsx
└── README.md

## ⚙️ Setup Instructions

### Backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
Backend runs on:
👉 http://127.0.0.1:5000

### frontend
cd frontend
npm install
npm run dev
Frontend runs on:
👉 http://localhost:5173

🤖 AI Integration

AI analyzes task descriptions

Generates step-by-step breakdown

Assigns priority (Low / Medium / High)

Fallback logic ensures app works without API key