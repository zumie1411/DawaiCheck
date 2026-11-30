# DawaiCheck 🌿
### Making Health Information Easier to Understand, Access and Navigate

<p align="center">
  <strong>An accessibility-first, multilingual health information navigator</strong>
</p>

<p align="center">
  Built for the <strong>AWS ShipIt Challenge</strong> · Techfest IIT Bombay
</p>

---

## 🌐 Live Prototype

**Try DawaiCheck:**  
https://staging.d17d01qpg8hrfz.amplifyapp.com/index.html

**Source Code:**  
https://github.com/zumie1411/DawaiCheck

---

## 💡 The Problem

Access to health information is not equal for everyone.

For many people in India, understanding health-related information can be difficult because of:

- Language barriers and limited access to information in familiar languages.
- Complex medical terminology.
- Digital literacy challenges.
- Difficulty navigating online health resources.
- Accessibility barriers for people who prefer audio-based guidance.

Information may be available online, but that does not necessarily mean everyone can understand or use it.

## 💚 Our Solution

**DawaiCheck** is an accessibility-first health information navigator designed to make general health information easier to understand and navigate.

It aims to reduce language and digital-access barriers through a simple interface, multilingual options, audio support and links to useful health resources.

The goal is simple: make health information more approachable, especially for people who may find conventional digital platforms difficult to use.

## ✨ Key Features

| Feature | What it does |
|---|---|
| 🌍 Multilingual Interface | Provides language options to make navigation more accessible. |
| 🔊 Audio Assistance | Uses browser-based speech features to read supported content aloud. |
| 🧩 Simplified Information | Presents information in a more approachable format. |
| 📄 Document Assistance Demo | Provides a basic document-upload interaction without medical interpretation. |
| 🔎 Text Recognition | Includes browser-based OCR functionality for supported English text. |
| 🏥 Health Resources | Provides access to structured health information and facility resources. |
| ♿ Accessibility-First Design | Focuses on straightforward navigation and usability. |

*Language availability and speech quality depend on the browser, device and installed speech voices. OCR currently focuses on English text.*

## 🇮🇳 Designed with Accessibility in Mind

India's linguistic and digital diversity makes accessible information especially important.

DawaiCheck considers users who:

- Prefer information in familiar languages.
- Find lengthy written instructions difficult to navigate.
- Benefit from audio-based interaction.
- Need a simpler way to discover health-related resources.
- May require assistance from a family member or caregiver.

We want technology to reduce barriers, not create new ones.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| HTML5 | Application structure |
| CSS3 | Responsive interface and styling |
| JavaScript | Frontend functionality |
| Flask | Python backend API |
| JSON | Structured resource and demo data |
| Tesseract.js | Browser-based text recognition |
| Web Speech API | Browser-supported speech features |
| AWS Amplify | Frontend hosting |

## ☁️ AWS Deployment

The DawaiCheck frontend is deployed using **AWS Amplify**.

**Live deployment:**  
https://staging.d17d01qpg8hrfz.amplifyapp.com/index.html

The repository also includes a Flask backend and a prepared AWS Lambda Web Function deployment package.

Backend deployment and frontend-to-backend integration are not yet confirmed as operational. We distinguish the deployed frontend from the prepared backend components rather than claiming an integration that has not been verified.

## 📁 Project Structure

```text
DawaiCheck/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── data/
│   ├── demo_records.json
│   ├── facilities.json
│   └── resources.json
│
├── submission/
│   ├── IDEA_BRIEF.md
│   ├── AWS_BUILD_SUMMARY.md
│   └── DEMO_SCRIPT.md
│
├── backend.zip
├── frontend.zip
└── README.md
```

## 🚀 Run Locally

### Requirements
- Python 3
- pip

### 1. Clone the repository

```bash
git clone https://github.com/zumie1411/DawaiCheck.git
cd DawaiCheck
```

### 2. Install backend dependencies

```bash
py -m pip install -r backend/requirements.txt
```

### 3. Start the Flask application

```bash
py backend/app.py
```

### 4. Open the application

Visit:

```text
http://127.0.0.1:5000/
```

## 🔒 Responsible Use & Limitations

DawaiCheck is an educational prototype for improving access to general health information.

- It is not a medical diagnosis system.
- It does not prescribe medicines or recommend dosages.
- Document upload demonstrations do not constitute medical document verification.
- Demo records are illustrative and must not be treated as verified medical data.
- OCR output may contain recognition errors.
- Users should consult qualified healthcare professionals for medical decisions.

We believe accessibility and responsible communication must go together.

## 🔭 Future Scope

Potential future improvements include:

- Broader Indian language support and more reliable speech options.
- Improved offline accessibility.
- Better document accessibility and text recognition.
- Integration with verified public health information sources.
- More accessible interfaces for users with different digital literacy levels.
- A securely deployed and tested backend service.

## 🎯 Hackathon

**Challenge:** AWS ShipIt Challenge  
**Event:** Techfest, IIT Bombay  
**Project:** DawaiCheck

DawaiCheck was built around one central idea:

> Health information should be easier to access, understand and navigate, regardless of language or digital literacy.

## 👩‍💻 Built By

**Zumainaah Ahmed**

BCA Student | Saroj Mohan Institute of Technology

GitHub: https://github.com/zumie1411

---

<p align="center">
  <strong>DawaiCheck — Making information more accessible, one interaction at a time.</strong>
</p>
