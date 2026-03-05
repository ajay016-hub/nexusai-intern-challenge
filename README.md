Step 1 — Create the File

In the project root create:

README.md
Step 2 — Paste This Content
# Nexus AI Intern Challenge

This repository contains my implementation for the **Nexus AI Intern Challenge**.  
The project demonstrates backend engineering concepts including **async programming, AI message handling, database schema design, and decision engines**.

---

# Project Structure


nexusai-intern-challenge
│
├── task1
│ ├── ai_handler.py
│ └── test_handler.py
│
├── task2
│ ├── schema.sql
│ ├── repository.py
│ └── test_repository.py
│
├── task3
│ └── data_fetcher.py
│
├── task4
│ ├── escalation_engine.py
│ └── test_escalation.py
│
├── requirements.txt
├── README.md
└── ANSWERS.md


---

# Setup Instructions

## 1. Clone Repository


git clone <repository-link>
cd nexusai-intern-challenge


---

## 2. Create Virtual Environment


python -m venv venv


Activate environment:

Windows:


venv\Scripts\activate


---

## 3. Install Dependencies


pip install -r requirements.txt


---

# Task 1 — AI Message Handler

File:


task1/ai_handler.py


Description:

Implements an async function that processes a customer message and returns a structured response.

Features:

- Async message handling
- Structured response using dataclass
- Channel-based response formatting
- Error handling for empty input and timeout

Run test:


python task1/test_handler.py


---

# Task 2 — Database Schema

Files:


task2/schema.sql
task2/repository.py


Description:

Defines a PostgreSQL schema for storing customer interaction records.

Features:

- call_records table
- constraints for CSAT and confidence
- database indexes
- async repository class for database operations

---

# Task 3 — Parallel Data Fetcher

File:


task3/data_fetcher.py


Description:

Simulates fetching customer data from multiple backend systems:

- CRM system
- Billing system
- Ticket history

Includes:

- sequential data fetching
- parallel fetching using asyncio.gather()

Run:


python task3/data_fetcher.py


---

# Task 4 — Escalation Decision Engine

Files:


task4/escalation_engine.py
task4/test_escalation.py


Description:

Implements logic to determine whether a customer issue should be handled by AI or escalated to a human agent.

Escalation rules include:

- low AI confidence
- angry customer sentiment
- repeated complaints
- service cancellation
- VIP customer billing issues
- incomplete data

Run tests:


pytest task4 -v


---

# Task 5 — Design Questions

Written responses are provided in:


ANSWERS.md


Each answer discusses system design decisions and tradeoffs.

---

# Technologies Used

- Python
- AsyncIO
- PostgreSQL
- asyncpg
- pytest

---

# Author

Ajay Kadamanchi
Step 3 — Save the File

Now your project is fully ready for submission.

Step 4 — Push to GitHub

Run:

git add .
git commit -m "Completed Nexus AI Intern Challenge"
git push