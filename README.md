# 🌾 Kisan Rescue Line
### AI-Powered Voice-First Agricultural Crop Rescue System
demo link: https://kisanrescueline-cm4gknwcpfgjkfneso9zsi.streamlit.app/
**Kisan Rescue Line** is a smart agricultural support platform designed to help farmers find solutions when their harvested crops are at risk due to storage shortages, delayed transportation, or difficulty finding buyers.

Instead of simply providing information, the platform helps farmers identify possible crop rescue options through a voice-first interface and an automated rescue-matching engine.

## 🚨 Problem Statement

Farmers can face significant losses when:
- Nearby cold storage facilities are full.
- They cannot find suitable buyers in time.
- Transportation is unavailable or insufficient.
- Market information is difficult to access.
- Language and digital-literacy barriers make online services difficult to use.

These problems can lead to crop wastage and financial losses.

## 💡 Our Solution

Kisan Rescue Line provides a unified platform where farmers can enter their crop details using voice or a form.

The system analyses the request and identifies possible:
- Cold storage facilities.
- Agricultural buyers.
- Transportation providers.
- Alternative storage and transport combinations.

The goal is to help farmers discover possible solutions before their harvested crops are wasted.

## ✨ Key Features

### 🎙️ 1. Voice-Based Farmer Input
Farmers can speak their crop details instead of manually typing everything. The recognized speech is used to automatically populate the input form.

### 🌱 2. Crop Rescue Engine
The backend processes the farmer's crop, district, and quantity to identify suitable rescue options.

### 🏬 3. Smart Cold Storage Matching
Identifies matching cold storage facilities and distributes the requested quantity across available demo capacity.

### 🤝 4. Buyer Matching
Searches for potential buyers based on crop requirements and quantity.

### 🚚 5. Transportation Matching
Identifies suitable transportation providers based on vehicle capacity and location.

### 🔄 6. Alternative Rescue Options
If one facility cannot accommodate the entire quantity, the system can identify multiple facilities to cover the requirement.

### ☁️ 7. AWS Cloud Backend
AWS services power the backend processing and resource-data retrieval.

## 🏗️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | Python, Streamlit |
| Voice Input | Streamlit Mic Recorder |
| Backend | AWS Lambda |
| API | Amazon API Gateway |
| Database | Amazon DynamoDB |
| Version Control | GitHub |
| Deployment | Streamlit Community Cloud |

## 🔄 System Workflow

1. Farmer opens Kisan Rescue Line.
2. Farmer speaks or enters crop details.
3. Speech recognition converts voice into text.
4. Crop, district, and quantity are extracted and populated in the form.
5. Farmer submits the request.
6. API Gateway forwards the request to AWS Lambda.
7. Lambda processes the request and retrieves matching resource records from DynamoDB.
8. The rescue engine identifies possible storage, buyer, and transportation matches.
9. Results are displayed to the farmer.

## ☁️ Cloud Architecture

**Farmer → Streamlit Web Application → Amazon API Gateway → AWS Lambda → Amazon DynamoDB → Rescue Results**

## 🌐 Live Demo

[Open Kisan Rescue Line](https://YOUR-STREAMLIT-APP-LINK)

## 💻 GitHub Repository

[View Source Code](https://github.com/KRITHIKA-S-797/KisanRescueLine)

## ⚙️ Run Locally

Clone the repository:

```bash
git clone https://github.com/KRITHIKA-S-797/KisanRescueLine.git
```

Navigate into the project:

```bash
cd KisanRescueLine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## ⚠️ Demo Data Disclaimer

The current hackathon prototype uses simulated demonstration records for cold storage facilities, buyers, and transportation providers.

These records do not represent confirmed real-world availability, verified providers, actual bookings, or reservations. The prototype demonstrates the rescue-matching workflow.

## 🚀 Future Enhancements

- Integration with verified
