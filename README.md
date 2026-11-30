# Arogya Saarathi

### Multilingual Voice-Based Rural Healthcare Assistant

Arogya Saarathi is a multilingual healthcare-access prototype designed to help people, particularly in rural communities, access basic healthcare information and services through a simple voice- and text-based interface.

The application supports five languages:

- English
- Telugu
- Hindi
- Tamil
- Kannada

## Key Features

- **Multilingual Support:** Interact with the application in five languages.
- **Voice Interaction:** Supports voice input through the browser's Web Speech API.
- **Symptom Capture:** Identifies a limited set of symptom phrases using rule-based logic.
- **Conversational Follow-up:** Collects symptom duration and additional symptoms.
- **Patient-Reported Summary:** Generates a summary based on the information provided by the user.
- **Hospital Discovery:** Helps users find nearby hospitals using browser location or manually entered locations.
- **Healthcare Access:** Provides links to Google Maps and eSanjeevani.
- **Government Healthcare Schemes:** Provides links to relevant government healthcare programmes.
- **Emergency Access:** Recognizes selected emergency-related phrases and provides emergency calling links.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Healthcare Engine | Rule-based Python logic |
| Voice Input | Web Speech API |
| Voice Output | SpeechSynthesis API |
| Location | Browser Geolocation API |
| Deployment | Docker, Docker Compose |
| WSGI Server | Gunicorn |

## Project Structure

```text
Arogya-Saarathi/
│
├── app.py
├── healthcare_engine.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── script.js
│   └── style.css
│
└── tests/
    └── test_healthcare_engine.py
```

## Installation and Setup

### Prerequisites

- Python 3.x
- Docker Desktop (for Docker installation)
- Git

### Option 1: Run Using Docker

**Step 1: Clone the repository**

```bash
git clone https://github.com/dattukanakagiri-11/Arogya-Saarathi.git
```

**Step 2: Navigate to the project directory**

```bash
cd Arogya-Saarathi
```

**Step 3: Build and start the application**

```bash
docker compose up --build
```

**Step 4: Access the application**

Open your browser and visit:

**http://localhost:3000**

**Step 5: Stop the application**

```bash
docker compose down
```

### Option 2: Run Without Docker

**Step 1: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 2: Start the application**

```bash
python app.py
```

**Step 3: Access the application**

Open your browser and visit:

**http://localhost:3000**

## Voice Input and Browser Compatibility

Voice input uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`).

- Microphone permission is required.
- Browser and device compatibility may vary.
- Speech recognition commonly requires an internet connection.
- Chrome and Edge are recommended for initial testing.
- If voice recognition is unavailable or inaccurate, users can enter their concerns using the text input.

For hosted deployments, HTTPS is recommended because browser microphone and geolocation permissions require a secure context. Localhost is generally treated as a secure context by modern browsers.

## Important Safety Limitations

Arogya Saarathi is a demonstration prototype. It is not a medical device, diagnostic system or clinically validated triage application.

- Symptom recognition is limited to predefined phrases.
- The system may misunderstand dialects, spelling variations, negation or speech-recognition errors.
- Emergency phrase matching is not comprehensive.
- Failure to detect an emergency phrase does not mean a person is safe.
- The application does not prescribe medicines or recommend treatments.

Users should not rely on this application to rule out medical emergencies or delay professional medical care.

For urgent or life-threatening situations in India, seek immediate medical assistance or call **112**.

Government programme eligibility, healthcare facility availability and external service information should be verified through the respective official services.

## Disclaimer

This project is developed as a prototype to demonstrate how multilingual voice interaction and digital healthcare-access services can be integrated to improve healthcare accessibility, particularly in rural communities.
