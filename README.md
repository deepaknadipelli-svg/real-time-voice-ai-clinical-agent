# Real-Time Multilingual Voice AI Agent

## Clinical Appointment Booking System

## Overview

This project implements a **Real-Time Voice AI Agent for Clinical Appointment Booking**.
The system allows patients to interact with an AI assistant using **natural language (voice or text)** to book and manage doctor appointments without human intervention.

The agent can understand user requests, check doctor availability, and respond with available appointment slots.

The system is built with a **React frontend** and **FastAPI backend**, designed for low-latency responses and modular architecture.

---

# Key Features

### Voice / Text Conversation Agent

The AI agent processes user requests such as:

* Booking appointments
* Checking doctor availability
* Managing appointment conversations

Example interaction:

User Input

```
book doctor appointment
```

System Response

```
Available slots are ['10:00 AM', '11:30 AM', '3:00 PM']
```

---

### Multilingual Support (Design Ready)

The system architecture supports multilingual conversations.

Supported languages in design:

* English
* Hindi
* Tamil

Language detection can be integrated using:

* Whisper STT
* Google Speech API
* Deepgram

---

### Contextual Memory

The system is designed with **two memory layers**.

#### Session Memory

Stores temporary conversation state during a single interaction.

Examples:

* current intent
* selected doctor
* pending appointment confirmation

#### Long-Term Memory

Stores persistent patient preferences.

Examples:

* preferred doctor
* language preference
* appointment history

Future implementation may use:

* Redis
* PostgreSQL
* Vector databases

---

# System Architecture

High-level architecture:

```
User (Voice / Text)
        │
        ▼
React Frontend (UI)
        │
        ▼
FastAPI Backend (API Layer)
        │
        ▼
AI Agent Logic
        │
        ▼
Scheduling Service
        │
        ▼
Doctor Availability Data
        │
        ▼
Response to User
```

---

# Project Structure

```
voice-ai-agent/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   └── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── styles/
│   │   └── App.tsx
│   └── package.json
│
├── docs/
│   └── architecture.png
│
└── README.md
```

---

# Tech Stack

Frontend

* React
* TypeScript
* Vite
* Axios

Backend

* Python
* FastAPI
* Uvicorn

---

# Scheduling Logic

The appointment system prevents invalid bookings.

Handled cases:

* Double booking
* Past-time selection
* Doctor availability conflicts

Example availability:

```
10:00 AM
11:30 AM
3:00 PM
```

---

# Agent Logic

The AI agent processes intent using rule-based logic.

Example:

```python
if "book" in text.lower():
    slots = check_availability("Dr. Sharma")
    return {"response": f"Available slots are {slots}"}
```

Future upgrades may integrate:

* LangChain
* LLM reasoning
* Tool-based agents

---

# Latency Breakdown

The system is designed to meet the **target response latency of <450ms**.

Estimated breakdown:

| Stage             | Latency |
| ----------------- | ------- |
| Speech to Text    | ~120 ms |
| Intent Processing | ~90 ms  |
| Scheduling Logic  | ~50 ms  |
| Text to Speech    | ~120 ms |
| Total             | ~380 ms |

---

# Running the Project

## Backend

```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

API Docs:

```
http://127.0.0.1:8000/docs
```

---

## Frontend

```
cd frontend
npm install
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

# Example Demo

1. Open the application UI
2. Enter a request:

```
book doctor appointment
```

3. The AI agent checks doctor availability and returns available slots.

Response example:

```
Available slots are ['10:00 AM', '11:30 AM', '3:00 PM']
```

---

# Outbound Campaign Mode (Design)

The system design supports outbound campaigns such as:

* appointment reminders
* follow-up consultations
* check-in calls

Campaign scheduling can be implemented using:

* background job queues
* Redis queues
* cron workers

---

# Known Limitations

* Voice processing is simulated through text input
* Doctor availability is currently static
* Memory storage is not persistent yet
* Multilingual STT/TTS integration is planned

---

# Future Improvements

* Real voice conversation pipeline
* Whisper speech recognition
* ElevenLabs voice synthesis
* Redis memory layer
* Doctor database integration
* LLM-based reasoning agents

---

# Conclusion

This project demonstrates a scalable architecture for a **Real-Time Voice AI Agent capable of handling clinical appointment booking through conversational interactions**.

The system emphasizes:

* low latency response
* modular architecture
* AI agent orchestration
* scheduling intelligence

---

# Author

Nadipelli Sai Kiran Deepak Rao
