# Co-Pilot to Co-Worker: Trust-Aware AI Interface

## Overview

This project focuses on designing a Trust-Aware Interface for Human-AI Collaboration. 
The system simulates an AI agent that generates decisions and presents them with confidence scores and explanations, allowing users to understand and control AI behavior.

The goal is to improve transparency, trust, and usability in AI-driven systems.

---

## Features

- AI Decision Generation (Rule-based)
- Confidence Score Visualization
- Explanation of AI Decisions
- Human-in-the-Loop Interaction
  - Approve
  - Modify
  - Reject
- Interaction Logging (logs.txt)
- Web-based Interface using Flask

---

## Project Concept

AI should assist humans, not replace them.

This system ensures:
- AI provides suggestions
- Humans make final decisions

---

## System Architecture

User Input
→ Frontend (HTML, CSS, Bootstrap)
→ Flask Backend (Python)
→ AI Agent (Decision Logic)
→ Trust Layer (Confidence + Explanation)
→ Result Display
→ User Action (Approve / Reject / Modify)
→ Logging (logs.txt)

---

## Technologies Used

Frontend:
- HTML
- CSS
- Bootstrap

Backend:
- Python
- Flask

Logic:
- Rule-Based AI System

---

## Project Structure

project/
│
├── app.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── result.html
│
├── static/
│   ├── css/style.css
│   ├── js/script.js
│
├── utils/
│   ├── agent.py
│   ├── trust.py
│
└── logs.txt

---

## Installation & Setup

1. Clone Repository
git clone https://github.com/Yash-Ghyar/Co-Pilot-to-Co-Worker.git
cd Co-Pilot-to-Co-Worker

2. Create Virtual Environment
conda create -n hci_project python=3.10
conda activate hci_project

3. Install Dependencies
pip install -r requirements.txt

4. Run Application
python app.py

Open in browser:
http://127.0.0.1:5000

---

## Example Workflow

1. User enters a task
   Example: Evaluate loan eligibility

2. AI generates decision
   Example: Task Needs Review

3. System shows:
   - Confidence (e.g., 72%)
   - Explanation

4. User selects:
   - Approve / Modify / Reject

5. Interaction is logged

---

## Dataset (Reference)

Human-AI Interaction Dataset  
https://www.kaggle.com/datasets/eshaalnmalik/human-ai-interaction

---

## Use Cases

- Banking (Loan approval)
- Fraud detection
- System monitoring
- Decision support systems

---

## Future Scope

- Integration with Machine Learning models
- Real-time multi-agent dashboards
- Advanced Explainable AI (XAI)
- Cloud deployment

---

## Authors

- Yash Ghyar
- [Add Team Members]

---

## License

This project is developed for academic purposes.

---

## Final Note

AI suggests, human decides.
