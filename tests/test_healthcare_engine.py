import unittest
from healthcare_engine import generate_response


class MultilingualConversationTests(unittest.TestCase):
    def assert_intent(self, message, language, intent):
        result = generate_response(message, language, {})
        self.assertEqual(result.get("category"), "small_talk")
        self.assertEqual(result.get("intent"), intent)
        self.assertFalse(result.get("emergency"))

    def test_thanks_never_triggers_emergency_in_all_languages(self):
        phrases = {
            "en-IN": ["Thank you", "Thanks!"],
            "ta-IN": ["நன்றி", "மிக்க நன்றி!", "நன்றி."],
            "hi-IN": ["धन्यवाद", "शुक्रिया", "बहुत बहुत धन्यवाद।"],
            "te-IN": ["ధన్యవాదాలు", "చాలా ధన్యవాదాలు"],
            "kn-IN": ["ಧನ್ಯವಾದಗಳು", "ತುಂಬಾ ಧನ್ಯವಾದಗಳು"],
        }
        for language, messages in phrases.items():
            for message in messages:
                with self.subTest(language=language, message=message):
                    self.assert_intent(message, language, "thanks")

    def test_greetings_in_all_languages(self):
        phrases = {
            "en-IN": "Hello",
            "ta-IN": "வணக்கம்",
            "hi-IN": "नमस्ते",
            "te-IN": "నమస్కారం",
            "kn-IN": "ನಮಸ್ಕಾರ",
        }
        for language, message in phrases.items():
            with self.subTest(language=language):
                self.assert_intent(message, language, "greeting")

    def test_tamil_and_hindi_symptoms_are_recognized(self):
        cases = [
            ("எனக்கு காய்ச்சல் உள்ளது", "ta-IN"),
            ("எனக்கு இருமல் வருகிறது", "ta-IN"),
            ("எனக்கு தலைவலி", "ta-IN"),
            ("मुझे बुखार है", "hi-IN"),
            ("मुझे खांसी है", "hi-IN"),
            ("मुझे सिरदर्द है", "hi-IN"),
        ]
        for message, language in cases:
            with self.subTest(language=language, message=message):
                result = generate_response(message, language, {})
                self.assertEqual(result["category"], "followup")
                self.assertEqual(result["context"]["stage"], "duration")

    def test_real_emergency_phrases_still_trigger(self):
        cases = [
            ("I have chest pain", "en-IN"),
            ("எனக்கு மார்பு வலி", "ta-IN"),
            ("सीने में दर्द", "hi-IN"),
            ("నాకు ఛాతీ నొప్పి", "te-IN"),
            ("ಎದೆ ನೋವು", "kn-IN"),
        ]
        for message, language in cases:
            with self.subTest(language=language, message=message):
                result = generate_response(message, language, {})
                self.assertEqual(result["category"], "emergency")
                self.assertTrue(result["emergency"])

    def test_mixed_thanks_and_emergency_still_flags_emergency(self):
        result = generate_response("நன்றி, எனக்கு மார்பு வலி", "ta-IN", {})
        self.assertEqual(result["category"], "emergency")


if __name__ == "__main__":
    unittest.main()
