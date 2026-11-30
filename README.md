<<<<<<< HEAD
# Arogya Saarathi

A multilingual healthcare-access prototype for English, Telugu, Tamil, Hindi and Kannada. It provides a simple text/voice interface, limited rule-based symptom capture, a patient-reported summary, and links to healthcare access services.

## Run with Docker
1. Install and start Docker Desktop.
2. From this folder, run `docker compose up --build`.
3. Open `http://localhost:3000`.
4. Stop with `docker compose down`.

## Run without Docker
`pip install -r requirements.txt` then `python app.py`, and open `http://localhost:3000`.

## Voice input notes
Voice input uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`). It is browser- and device-dependent and commonly requires an internet connection and microphone permission. Chrome or Edge on desktop is a reasonable test target, but support for each Indian language varies by browser/device. The microphone button fills the text box; review the recognized text and press Send. If speech recognition is unavailable or inaccurate, use the text box. Text chat does not depend on microphone access.

For a hosted deployment, use HTTPS so browser microphone and geolocation permissions can work. Localhost is treated as a secure context by modern browsers.

## Features
- English, Telugu, Tamil, Hindi and Kannada interface responses.
- Voice input with visible status/error messages and typed fallback.
- Rule-based recognition of a limited set of symptom phrases.
- Follow-up capture for duration and additional symptoms.
- Patient-reported summary and links to Google Maps and eSanjeevani.
- Emergency warning phrase matching and `tel:112` / `tel:108` links.
- Hospital search by browser location or manually entered place.
- Government healthcare programme links.
- Docker deployment and Gunicorn WSGI server.

## Important safety limitations
This is a demonstration prototype, not a medical device, diagnostic system, or clinically validated triage tool. Phrase matching is limited and may miss symptoms, misunderstand negation, dialects, spelling variations, or speech-recognition errors. An emergency warning match is not comprehensive, and no match does not mean a person is safe. Do not use the app to rule out emergencies or delay care. For urgent or life-threatening symptoms, seek immediate local medical assistance; in India call 112. The app does not prescribe medicines or treatment.

Government programme eligibility, local facility availability, and external website availability must be verified with the relevant official service.
=======
# Arogya-Saarathi
Multilingual Voice-Based Rural Healthcare Assistant
>>>>>>> b25b97550c0834fe021f0b11bb54594726cc199e
