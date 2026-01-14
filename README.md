# 🎯 Smart ATS Auditor (Prompt Engineering Project)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![AI](https://img.shields.io/badge/AI-Llama--3-orange)

**Smart ATS Auditor** is a context-aware AI tool designed to optimize resumes against specific Job Descriptions (JDs). Unlike generic rewriters, this tool mimics an Applicant Tracking System (ATS) to calculate match scores, identify keyword gaps, and generate "human-like" improvements using advanced Prompt Engineering techniques.

---

## 📸 Project Demo

### 1. The Input Interface
*A clean, glassmorphism-styled dashboard accepting Resume text and Target JD.*

![Input Interface](screenshots/input_ui1.png)


![Input Interface](screenshots/input_ui2.png)

### 2. The AI Analysis (Output)
*Real-time feedback loop showing match score, missing keywords, and tailored summary.*
![Analysis Result](screenshots/output.png)

---

## 🛠️ How It Works (The Prompt Engineering Logic)

This project relies on **Structured Prompting** rather than simple text generation.
* **Role Play:** The AI is assigned a strict persona ("Expert Technical Recruiter").
* **Context Injection:** Both the Resume and JD are passed as separate context blocks.
* **Chain-of-Thought:** The model analyzes the gap *before* suggesting fixes.
* **JSON Enforcement:** The output is forced into a strict JSON schema for programmatically rendering the UI elements (Score bars, Tags).

---

## 🚀 Features
* **✅ Smart Scoring:** Calculates a 0-100% match score based on semantic relevance, not just keyword counting.
* **✅ Gap Analysis:** Extracts specific technical skills missing from the resume.
* **✅ Auto-Drafting:** Rewrites the "Professional Summary" section to naturally include missing keywords.
* **✅ Modern UI:** Custom CSS implementation for a dark-themed, professional aesthetic.

---

## 💻 Tech Stack
* **Language:** Python
* **Framework:** Streamlit (Web UI)
* **AI Model:** Llama-3-70b (via Groq API)
* **Styling:** CSS3 (Glassmorphism design)

---
**👨‍💻 Developed by Mohd Abdul Wasay**