# 🛡️ AI-Powered SOC Monitoring & Automated Alert Triage

## 📌 Project Overview
An automated, privacy-first **AI SOC Monitoring** pipeline built on **Ubuntu Server**. This project integrates **Wazuh SIEM** with a locally hosted Large Language Model (**Llama 3.2 via Ollama**) using a custom **Python** script to analyze high-severity security alerts in real time and provide immediate mitigation commands—without exposing sensitive log data to external cloud APIs.

## 🛠️ Tech Stack
* **OS:** Ubuntu Server
* **SIEM:** Wazuh
* **AI Engine:** Ollama (`llama32` running locally)
* **Language:** Python 3 (`json`, `time`, `urllib.request`)

## 🚀 Implementation & Proof of Concept

### 1. Local LLM Setup (`Ollama`)
Verifying that the `llama32` model is installed and running locally on the Ubuntu server.
![Ollama Setup](1.jpg)

### 2. Python Automation Script (`ai_soc.py`)
Custom Python script monitoring Wazuh's `alerts.json` in real time, filtering high-severity alerts (Level 5+), and querying the local AI API.
![Python Script](2.jpg)

### 3. Attack Simulation
Simulating an unauthorized SSH login attempt (`hacker` user) from a Windows host against the Ubuntu server.
![Attack Simulation](3.jpg)

### 4. Real-Time AI Triage & Response
Automated 4-point threat analysis and actionable Linux mitigation commands generated instantly upon detecting SSH and PAM alerts.
![AI Triage Output](4.jpg)
