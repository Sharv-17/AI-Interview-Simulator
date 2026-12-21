# AI Interview Simulator 🤖

An adaptive AI-powered interview simulator that dynamically adjusts interview questions based on candidate performance and provides personalized feedback.

## Overview

AI Interview Simulator is designed to provide a realistic interview practice environment for students and job seekers.

Unlike traditional interview practice platforms that rely on fixed question sets, the system adapts the interview based on the candidate's responses.

The platform supports both voice-based and text-based responses and evaluates answers for technical quality, relevance, clarity, and communication.

## Key Features

- 🧠 Adaptive AI interview questioning
- 🎯 Dynamic difficulty adjustment
- 🎙️ Voice-based interviews
- ⌨️ Text-based responses
- 🤖 AI-powered answer evaluation
- 📊 Interview performance scoring
- 💬 Personalized feedback
- 📈 Communication analysis
- 📝 Final interview performance report
- ⏱️ Timed interview questions
- 🔒 Basic interview integrity monitoring

## Planned Architecture

The system will consist of several major components:

- Frontend
- Backend API
- Adaptive Interview Engine
- AI Evaluation Engine
- Voice Processing
- Database
- Analytics


## Project Status

🚀 **Live — Deployed for testing and active development**

ANVORA is a cloud-hosted AI-powered technical interview simulator. The application includes adaptive question selection, AI-based answer evaluation, user authentication, interview management, and performance reports.

**Live application:** https://anvora-dun.vercel.app

## Repository Structure

```text
AI-Interview-Simulator/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── frontend/
│   │   ├── src/
│   │   ├── public/
│   │   ├── scripts/
│   │   ├── package.json
│   │   └── vite.config.js
│   │
│   ├── migrations/
│   ├── tests/
│   ├── requirements.txt
│   ├── requirements-whisper.txt
│   └── alembic.ini
│
├── docs/
│   └── PROJECT_PLAN.md
│
├── .gitattributes
├── .gitignore
└── README.md
```

*Note: The tree above is a high-level representation. Additional files and subdirectories are omitted for readability.*
