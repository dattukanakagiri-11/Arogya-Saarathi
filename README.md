# Arogya Saarathi

### Multilingual Voice-Based Rural Healthcare Assistant

Arogya Saarathi is a multilingual healthcare-access prototype designed to help people, particularly in rural communities, access basic healthcare information and services through a simple text- and voice-based interface.

It supports five Indian languages:
- English
- Telugu
- Hindi
- Tamil
- Kannada

## Features

- **Multilingual Support:** Provides responses in English, Telugu, Hindi, Tamil and Kannada.
- **Voice Interaction:** Supports voice input through the browser's Web Speech API.
- **Symptom Capture:** Uses rule-based recognition to identify a limited set of symptom phrases.
- **Conversational Follow-up:** Collects information about symptom duration and additional symptoms.
- **Patient-Reported Summary:** Generates a summary of the information provided by the user.
- **Hospital Discovery:** Helps users search for nearby hospitals using browser location or a manually entered place.
- **Healthcare Access:** Provides links to Google Maps and eSanjeevani.
- **Government Healthcare Programmes:** Provides links to relevant government healthcare programme information.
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

### Option 1: Run Using Docker

**Prerequisites:**
- Docker Desktop
- Git

**Steps:**

1. Clone the repository:

   ```bash
   git clone https://github.com/dattukanakagiri-11/Arogya-Saarathi.git
   ```

2. Navigate into the project:

   ```bash
   cd Arogya-Saarathi
   ```

3. Build and start the application:

   ```bash
   docker compose up --build
   ```

4. Open your browser:

   ```text
   http://localhost:3000
   ```

5. Stop the application:

   ```bash
   docker compose down
   ```

### Option 2: Run Without Docker

**Prerequisites:**
- Python
- pip

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Start the Flask application:

   ```bash
   python app.py
   ```

3. Open:

   ```text
   http://localhost:3000
   ```

## Voice Input Notes

Voice input uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`).

- Microphone permission is required.
- Browser and device support may vary.
- Speech recognition commonly requires an internet connection.
- Chrome or Edge on desktop are reasonable testing options.
- If speech recognition is unavailable or inaccurate, users can enter their concerns using the text box.

For hosted deployments, HTTPS is recommended because browser microphone and geolocation permissions require a secure context. Localhost is generally treated as a secure context by modern browsers.

## Important Safety Limitations

Arogya Saarathi is a demonstration prototype. It is not a medical device, diagnostic system or clinically validated triage tool.

- Symptom recognition is limited to predefined phrases.
- The system may misunderstand dialects, spelling variations, negation or speech-recognition errors.
- Emergency phrase matching is not comprehensive.
- Failure to detect an emergency phrase does not mean a person is safe.
- The application does not prescribe medicines or recommend treatments.

Users should not rely on this application to rule out medical emergencies or delay professional care.

For urgent or life-threatening situations in India, seek immediate medical assistance or call **112**.

Government programme eligibility, healthcare facility availability and external service information should be verified through the respective official services.

## Disclaimer

This project is developed as a prototype to demonstrate how multilingual voice interaction and digital healthcare-access services can be brought together to improve healthcare accessibility.
