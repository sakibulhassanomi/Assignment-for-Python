# Python Internship Assessment - Tasks 1 & 2

This repository contains my submission for the Python Developer Internship. It includes an Algorithmic Trading Bot and a Samsung Phone AI Advisor built with modern RAG architecture.

---

## 📂 Project Structure

```text
/
├── Task_1_Golden_Cross_Bot/
│   ├── main.py
│   └── requirements.txt
├── Task_2_Samsung_Advisor/
│   ├── main.py
│   ├── database_setup.sql
│   ├── requirements.txt
│   └── .env.example
└── README.md

Task 1: Golden Cross Trading Bot
A backtesting tool designed to simulate stock market trading using the Golden Cross strategy (50-day MA crossing above 200-day MA).

Key Features:
Data Acquisition: Downloads historical data using yfinance.

Strategy: Executes a "BUY" position on a Golden Cross and a "SELL" position when the trend reverses.

Evaluation: Calculates final profit/loss based on a $5000 initial budget.

How to Run:
Navigate to the folder: cd Task_1_Golden_Cross_Bot

Install dependencies: pip install -r requirements.txt

Run the bot: python main.py

📱 Task 2: Samsung Phone Advisor (RAG + Multi-Agent)
A smart assistant for Samsung smartphones that combines a RAG (Retrieval-Augmented Generation) module with a Multi-Agent System using FastAPI and PostgreSQL.

System Workflow:
Agent 1 (Data Extractor): Extracts factual technical specifications from a PostgreSQL database.

Agent 2 (Review Generator): Generates natural language reviews and comparisons.

API: Served via FastAPI with a unified /ask endpoint.

How to Run:
Database Setup:

Execute the queries in database_setup.sql in your PostgreSQL environment.

Environment Variables:

Create a .env file based on .env.example and add your database credentials.

Install Dependencies:

pip install -r requirements.txt

Start the API:

uvicorn main:app --reload

Test the Endpoint:

Open http://127.0.0.1:8000/docs and send a POST request to /ask.

Technologies Used
Language: Python 3.13

Libraries: Pandas, YFinance, FastAPI, Psycopg2, SQLAlchemy

Database: PostgreSQL

AI Integration: OpenAI API / RAG Logic
