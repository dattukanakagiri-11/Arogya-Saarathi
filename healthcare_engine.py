"""Rule-based multilingual healthcare access guidance.

This prototype is not a diagnostic or clinically validated triage system.
"""
import re

LANGUAGES = {"en-IN", "ta-IN", "hi-IN", "te-IN", "kn-IN"}

SYMPTOMS = {
    # English + common written and conversational variants in the four Indian languages.
    "fever": ["fever", "temperature", "காய்ச்சல்", "ஜுரம்", "காய்ச்சலா", "எனக்கு காய்ச்சல்", "காய்ச்சல் இருக்கு", "बुखार", "बुख़ार", "ज्वर", "मुझे बुखार", "बुखार है", "बुखार हो गया", "నాకు జ్వరం", "జ్వరం", "ಜ್ವರ", "ಜ್ವರ ಇದೆ"],
    "cough": ["cough", "கொளை", "இருமல்", "இருமல் வருகிறது", "எனக்கு இருமல்", "இருமல் இருக்கு", "खांसी", "खाँसी", "मुझे खांसी", "खांसी है", "खांसी हो रही", "దగ్గు", "ಕೆಮ್ಮು", "ಕೆಮ್ಮು ಬರುತ್ತಿದೆ"],
    "headache": ["headache", "தலைவலி", "தலை வலி", "தலை வலிக்கிறது", "எனக்கு தலைவலி", "தலை வலிக்குது", "सिरदर्द", "सिर दर्द", "सिर में दर्द", "मुझे सिरदर्द", "सिर में दर्द है", "తలనొప్పి", "ತಲೆನೋವು", "ತಲೆ ನೋವು"],
    "stomach pain": ["stomach pain", "abdominal pain", "வயிற்று வலி", "வயிறு வலிக்கிறது", "வயிற்றில் வலி", "எனக்கு வயிற்று வலி", "வயிறு வலிக்குது", "पेट दर्द", "पेट में दर्द", "पेट दुख रहा", "मुझे पेट दर्द", "पेट में दर्द है", "కడుపు నొప్పి", "ಹೊಟ್ಟೆ ನೋವು"],
    "vomiting": ["vomiting", "vomit", "வாந்தி", "வாந்தி வருகிறது", "उल्टी", "उल्टी हो रही", "వాంతులు", "వాంతి", "ವಾಂತಿ", "ವಾಂತಿ ಆಗುತ್ತಿದೆ"],
    "diarrhoea": ["diarrhoea", "diarrhea", "loose motion", "வயிற்றுப்போக்கு", "பேதி", "வயிற்றுப் போக்கு", "दस्त", "दस्त लगना", "पतले दस्त", "வిరేచనాలు", "అతిసారం", "ಅತಿಸಾರ", "ಭೇದಿ"],
    "dizziness": ["dizziness", "dizzy", "தலைச்சுற்றல்", "தலை சுற்றுகிறது", "மயக்கம்", "चक्कर", "चक्कर आना", "सिर घूमना", "తల తిరగడం", "తలతిరుగుడు", "ತಲೆಸುತ್ತು", "ತಲೆ ತಿರುಗುತ್ತಿದೆ"],
    "body pain": ["body pain", "body ache", "உடல் வலி", "உடல் வலிக்கிறது", "கை கால் வலி", "बदन दर्द", "शरीर में दर्द", "पूरे शरीर में दर्द", "శరీర నొప్పి", "ఒళ్ళు నొప్పులు", "ದೇಹದ ನೋವು", "ಮೈಕೈ ನೋವು"],
    "injury": ["injury", "wound", "cut", "காயம்", "அடிபட்டது", "வெட்டுக் காயம்", "चोट", "चोट लगी", "घाव", "గాయం", "గాయమైంది", "ಗಾಯ", "ಪೆಟ್ಟಾಗಿದೆ"],
    "skin problem": ["rash", "itching", "skin problem", "தோல் அரிப்பு", "அரிப்பு", "சொறி", "खुजली", "खुजली होना", "दाने", "त्वचा पर दाने", "దురద", "చర్మంపై దద్దుర్లు", "ತುರಿಕೆ", "ಚರ್ಮದ ಮೇಲೆ ಕೆಂಪು ಗುಳ್ಳೆಗಳು"],
}

SYMPTOM_LABELS = {
    "en-IN": {"fever":"fever", "cough":"cough", "headache":"headache", "stomach pain":"stomach pain", "vomiting":"vomiting", "diarrhoea":"diarrhoea", "dizziness":"dizziness", "body pain":"body pain", "injury":"injury", "skin problem":"skin problem"},
    "ta-IN": {"fever":"காய்ச்சல்", "cough":"இருமல்", "headache":"தலைவலி", "stomach pain":"வயிற்று வலி", "vomiting":"வாந்தி", "diarrhoea":"வயிற்றுப்போக்கு", "dizziness":"தலைச்சுற்றல்", "body pain":"உடல் வலி", "injury":"காயம்", "skin problem":"தோல் பிரச்சனை"},
    "hi-IN": {"fever":"बुखार", "cough":"खांसी", "headache":"सिरदर्द", "stomach pain":"पेट दर्द", "vomiting":"उल्टी", "diarrhoea":"दस्त", "dizziness":"चक्कर", "body pain":"शरीर में दर्द", "injury":"चोट", "skin problem":"त्वचा की समस्या"},
    "te-IN": {"fever":"జ్వరం", "cough":"దగ్గు", "headache":"తలనొప్పి", "stomach pain":"కడుపు నొప్పి", "vomiting":"వాంతులు", "diarrhoea":"విరేచనాలు", "dizziness":"తల తిరగడం", "body pain":"శరీర నొప్పి", "injury":"గాయం", "skin problem":"చర్మ సమస్య"},
    "kn-IN": {"fever":"ಜ್ವರ", "cough":"ಕೆಮ್ಮು", "headache":"ತಲೆನೋವು", "stomach pain":"ಹೊಟ್ಟೆ ನೋವು", "vomiting":"ವಾಂತಿ", "diarrhoea":"ಅತಿಸಾರ", "dizziness":"ತಲೆಸುತ್ತು", "body pain":"ದೇಹದ ನೋವು", "injury":"ಗಾಯ", "skin problem":"ಚರ್ಮದ ಸಮಸ್ಯೆ"},
}

EMERGENCY = [
    "chest pain", "chest pressure", "difficulty breathing", "shortness of breath",
    "cannot breathe", "can't breathe", "severe bleeding", "unconscious",
    "not responding", "face drooping", "sudden weakness", "seizure",
    "மார்பு வலி", "மூச்சுத்திணறல்", "மூச்சு விட முடியவில்லை",
    "सीने में दर्द", "सांस लेने में तकलीफ", "सांस नहीं ले पा रहे",
    "ఛాతీ నొప్పి", "శ్వాస తీసుకోవడంలో ఇబ్బంది", "ఊపిరి ఆడటం లేదు",
    "ಎದೆ ನೋವು", "ಉಸಿರಾಟದ ತೊಂದರೆ", "ಉಸಿರಾಡಲು ಆಗುತ್ತಿಲ್ಲ"
]

TEXT = {
"en-IN": {
 "emergency":"Your message may describe an emergency warning sign. Please seek emergency medical help now. Call 112. Do not wait for this app or an online consultation.",
 "ask_duration":"You mentioned {items}. How long have you been experiencing this? For example: since this morning, 2 days, or 1 week.",
 "ask_more":"Thank you. I have noted: {items}. Duration: {duration}. Please mention any other symptoms, or say “no other symptoms”.",
 "summary":"Here is a summary of what you reported:\n{items}\nDuration: {duration}\nAdditional details: {details}\n\nPlease show this summary to a qualified healthcare professional. This app does not diagnose or recommend treatment.",
 "default":"I couldn't identify the concern from those words. Please describe what you are experiencing in a few words, or contact a qualified healthcare professional. If this may be an emergency, call 112.",
 "no_symptom":"I couldn't identify a symptom yet. Please describe the main concern, for example fever, cough, headache, or stomach pain.",
 "duration_saved":"Duration/details noted: {duration}. Please tell me any other symptoms, or say “no other symptoms”.",
 "disclaimer":"This is a patient-reported summary, not a diagnosis."
},
"ta-IN": {
 "emergency":"உங்கள் செய்தி அவசர அறிகுறியைக் குறிக்கக்கூடும். உடனடியாக மருத்துவ உதவியை நாடுங்கள். 112-ஐ அழைக்கவும். இந்த செயலிக்காகக் காத்திருக்க வேண்டாம்.",
 "ask_duration":"நீங்கள் {items} என்று குறிப்பிட்டுள்ளீர்கள். இது எத்தனை நாட்களாக உள்ளது? உதாரணம்: இன்று காலை முதல், 2 நாட்கள்.",
 "ask_more":"நன்றி. பதிவு செய்தவை: {items}. கால அளவு: {duration}. வேறு அறிகுறிகள் இருந்தால் கூறுங்கள்; இல்லையெனில் “வேறு அறிகுறிகள் இல்லை” என்று கூறுங்கள்.",
 "summary":"நீங்கள் தெரிவித்த விவரங்களின் சுருக்கம்:\n{items}\nகால அளவு: {duration}\nகூடுதல் விவரங்கள்: {details}\n\nஇந்தச் சுருக்கத்தை தகுதியான மருத்துவரிடம் காட்டுங்கள். இது நோயறிதல் அல்லது சிகிச்சை ஆலோசனை அல்ல.",
 "default":"உங்கள் பிரச்சனையை தெளிவாகப் புரிந்துகொள்ள முடியவில்லை. காய்ச்சல், இருமல் அல்லது தலைவலி போன்ற முக்கிய அறிகுறியைச் சொல்லுங்கள். அவசரநிலை என்றால் 112-ஐ அழைக்கவும்.",
 "no_symptom":"அறிகுறியை அடையாளம் காண முடியவில்லை. உங்கள் முக்கிய பிரச்சனையை சில சொற்களில் விவரிக்கவும்.",
 "duration_saved":"கால அளவு பதிவு செய்யப்பட்டது: {duration}. வேறு அறிகுறிகள் இருந்தால் கூறுங்கள்; இல்லையெனில் “வேறு அறிகுறிகள் இல்லை” என்று கூறுங்கள்.",
 "disclaimer":"இது நீங்கள் தெரிவித்த விவரங்களின் சுருக்கம் மட்டுமே; நோயறிதல் அல்ல."
},
"hi-IN": {
 "emergency":"आपकी बात किसी आपातकालीन चेतावनी का संकेत हो सकती है। तुरंत चिकित्सा सहायता लें और 112 पर कॉल करें। इस ऐप या ऑनलाइन सलाह का इंतज़ार न करें।",
 "ask_duration":"आपने {items} बताया है। यह कब से हो रहा है? उदाहरण: आज सुबह से, 2 दिन से या 1 सप्ताह से।",
 "ask_more":"धन्यवाद। दर्ज जानकारी: {items}। अवधि: {duration}। कृपया अन्य लक्षण बताएं या कहें “कोई अन्य लक्षण नहीं”।",
 "summary":"आपकी बताई जानकारी का सारांश:\n{items}\nअवधि: {duration}\nअतिरिक्त जानकारी: {details}\n\nयह सारांश किसी योग्य स्वास्थ्यकर्मी को दिखाएं। यह निदान या उपचार की सलाह नहीं है।",
 "default":"मैं आपकी समस्या पहचान नहीं पाया। कृपया मुख्य परेशानी कुछ शब्दों में बताएं। आपात स्थिति में 112 पर कॉल करें।",
 "no_symptom":"अभी लक्षण पहचान नहीं पाया। कृपया अपनी मुख्य परेशानी बताएं।",
 "duration_saved":"अवधि दर्ज की गई: {duration}। अन्य लक्षण बताएं या कहें “कोई अन्य लक्षण नहीं”।",
 "disclaimer":"यह आपके द्वारा बताई गई जानकारी का सारांश है, निदान नहीं।"
},
"te-IN": {
 "emergency":"మీ సందేశం అత్యవసర హెచ్చరిక లక్షణాన్ని సూచించవచ్చు. వెంటనే వైద్య సహాయం పొందండి. 112కు కాల్ చేయండి. ఈ యాప్ లేదా ఆన్‌లైన్ సలహా కోసం వేచి ఉండకండి.",
 "ask_duration":"మీరు {items} గురించి తెలిపారు. ఇది ఎప్పటి నుంచి ఉంది? ఉదాహరణకు: ఈ ఉదయం నుంచి, 2 రోజులుగా.",
 "ask_more":"ధన్యవాదాలు. నమోదు చేసినవి: {items}. వ్యవధి: {duration}. ఇతర లక్షణాలు ఉంటే చెప్పండి; లేకపోతే “ఇతర లక్షణాలు లేవు” అని చెప్పండి.",
 "summary":"మీరు తెలిపిన వివరాల సారాంశం:\n{items}\nవ్యవధి: {duration}\nఅదనపు వివరాలు: {details}\n\nఈ సారాంశాన్ని అర్హత కలిగిన వైద్య నిపుణుడికి చూపించండి. ఇది వ్యాధి నిర్ధారణ లేదా చికిత్స సూచన కాదు.",
 "default":"మీ ఆరోగ్య సమస్యను గుర్తించలేకపోయాను. దయచేసి ప్రధాన సమస్యను కొన్ని పదాల్లో వివరించండి. అత్యవసర పరిస్థితిలో 112కు కాల్ చేయండి.",
 "no_symptom":"ఇంకా లక్షణాన్ని గుర్తించలేకపోయాను. మీ ప్రధాన సమస్యను వివరించండి.",
 "duration_saved":"వ్యవధి నమోదు చేయబడింది: {duration}. ఇతర లక్షణాలు ఉంటే చెప్పండి; లేకపోతే “ఇతర లక్షణాలు లేవు” అని చెప్పండి.",
 "disclaimer":"ఇది మీరు తెలిపిన వివరాల సారాంశం మాత్రమే; వ్యాధి నిర్ధారణ కాదు."
},
"kn-IN": {
 "emergency":"ನಿಮ್ಮ ಸಂದೇಶವು ತುರ್ತು ಎಚ್ಚರಿಕೆಯ ಲಕ್ಷಣವನ್ನು ಸೂಚಿಸಬಹುದು. ತಕ್ಷಣ ವೈದ್ಯಕೀಯ ಸಹಾಯ ಪಡೆಯಿರಿ. 112ಕ್ಕೆ ಕರೆ ಮಾಡಿ. ಈ ಆ್ಯಪ್ ಅಥವಾ ಆನ್‌ಲೈನ್ ಸಲಹೆಗಾಗಿ ಕಾಯಬೇಡಿ.",
 "ask_duration":"ನೀವು {items} ಎಂದು ತಿಳಿಸಿದ್ದಾರೆ. ಇದು ಎಷ್ಟು ಸಮಯದಿಂದ ಇದೆ? ಉದಾಹರಣೆ: ಇಂದು ಬೆಳಗ್ಗೆಯಿಂದ, 2 ದಿನಗಳಿಂದ.",
 "ask_more":"ಧನ್ಯವಾದಗಳು. ದಾಖಲಿಸಿದವು: {items}. ಅವಧಿ: {duration}. ಬೇರೆ ಲಕ್ಷಣಗಳಿದ್ದರೆ ತಿಳಿಸಿ; ಇಲ್ಲದಿದ್ದರೆ “ಬೇರೆ ಲಕ್ಷಣಗಳಿಲ್ಲ” ಎಂದು ಹೇಳಿ.",
 "summary":"ನೀವು ತಿಳಿಸಿದ ಮಾಹಿತಿಯ ಸಾರಾಂಶ:\n{items}\nಅವಧಿ: {duration}\nಹೆಚ್ಚುವರಿ ವಿವರಗಳು: {details}\n\nಈ ಸಾರಾಂಶವನ್ನು ಅರ್ಹ ಆರೋಗ್ಯ ವೃತ್ತಿಪರರಿಗೆ ತೋರಿಸಿ. ಇದು ರೋಗನಿರ್ಣಯ ಅಥವಾ ಚಿಕಿತ್ಸೆಯ ಸಲಹೆಯಲ್ಲ.",
 "default":"ನಿಮ್ಮ ಆರೋಗ್ಯ ಸಮಸ್ಯೆಯನ್ನು ಗುರುತಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಮುಖ್ಯ ಸಮಸ್ಯೆಯನ್ನು ಕೆಲವು ಪದಗಳಲ್ಲಿ ವಿವರಿಸಿ. ತುರ್ತು ಪರಿಸ್ಥಿತಿಯಲ್ಲಿ 112ಕ್ಕೆ ಕರೆ ಮಾಡಿ.",
 "no_symptom":"ಇನ್ನೂ ಲಕ್ಷಣವನ್ನು ಗುರುತಿಸಲಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಮುಖ್ಯ ಸಮಸ್ಯೆಯನ್ನು ತಿಳಿಸಿ.",
 "duration_saved":"ಅವಧಿ ದಾಖಲಿಸಲಾಗಿದೆ: {duration}. ಬೇರೆ ಲಕ್ಷಣಗಳಿದ್ದರೆ ತಿಳಿಸಿ; ಇಲ್ಲದಿದ್ದರೆ “ಬೇರೆ ಲಕ್ಷಣಗಳಿಲ್ಲ” ಎಂದು ಹೇಳಿ.",
 "disclaimer":"ಇದು ನೀವು ತಿಳಿಸಿದ ಮಾಹಿತಿಯ ಸಾರಾಂಶ ಮಾತ್ರ; ರೋಗನಿರ್ಣಯವಲ್ಲ."
}
}

def _find_terms(message, mapping):
    found = []
    for label, terms in mapping.items():
        if any(term in message for term in terms):
            found.append(label)
    return found

def _normalize_text(message):
    """Normalize Unicode text, punctuation, zero-width marks and whitespace.

    This is important for Indic scripts: speech recognition may append danda,
    Tamil punctuation, commas, or invisible joiner characters to short replies.
    """
    import unicodedata
    text = str(message).casefold().replace("\u200b", "").replace("\ufeff", "")
    cleaned = []
    for char in text:
        category = unicodedata.category(char)
        if category.startswith("P") or category.startswith("Z") or char.isspace():
            cleaned.append(" ")
        else:
            cleaned.append(char)
    return re.sub(r"\s+", " ", "".join(cleaned)).strip()


def _emergency_match(message):
    """Match emergency phrases without accidental English substring hits.

    Latin-script terms use word boundaries (so e.g. a word containing
    'pain' as part of a longer unrelated token does not match). Indic phrases
    are matched as normalized complete phrases because they do not all use
    whitespace-separated words.
    """
    normalized = _normalize_text(message)
    for term in EMERGENCY:
        term_norm = _normalize_text(term)
        if not term_norm:
            continue
        if re.search(r"[a-z]", term_norm):
            if re.search(r"(?<![a-z])" + re.escape(term_norm) + r"(?![a-z])", normalized):
                return True
        elif term_norm in normalized:
            return True
    return False


# Standalone small-talk intents. These are checked BEFORE emergency phrases,
# so "thank you" can never accidentally trigger the emergency response.
# Keep exact-phrase matching: a mixed message like "thank you, I have chest pain"
# must still be checked for the emergency phrase.
SMALL_TALK = {
    "greeting": {
        "en-IN": {"hello", "hi", "hey", "hello there", "good morning", "good afternoon", "good evening"},
        "ta-IN": {"வணக்கம்", "வணக்கங்கள்", "காலை வணக்கம்", "மதிய வணக்கம்", "மாலை வணக்கம்", "ஹலோ", "ஹாய்"},
        "hi-IN": {"नमस्ते", "नमस्कार", "प्रणाम", "सुप्रभात", "शुभ प्रभात", "शुभ दोपहर", "शुभ संध्या", "हेलो", "हाय", "आदाब"},
        "te-IN": {"నమస్కారం", "నమస్తే", "శుభోదయం", "శుభ మధ్యాహ్నం", "శుభ సాయంత్రం", "హలో", "హాయ్"},
        "kn-IN": {"ನಮಸ್ಕಾರ", "ನಮಸ್ತೆ", "ಶುಭೋದಯ", "ಶುಭ ಮಧ್ಯಾಹ್ನ", "ಶುಭ ಸಂಜೆ", "ಹಲೋ", "ಹಾಯ್"},
    },
    "thanks": {
        "en-IN": {"thank you", "thanks", "thank u", "thx", "thanks a lot", "thank you so much", "many thanks"},
        "ta-IN": {"நன்றி", "மிக்க நன்றி", "ரொம்ப நன்றி", "மிகவும் நன்றி", "நன்றி உங்களுக்கு", "நன்றி நண்பா", "நன்றி அண்ணா", "நன்றி அக்கா"},
        "hi-IN": {"धन्यवाद", "बहुत धन्यवाद", "बहुत बहुत धन्यवाद", "शुक्रिया", "बहुत शुक्रिया", "शुक्रिया जी", "धन्यवाद जी", "आपका धन्यवाद"},
        "te-IN": {"ధన్యవాదాలు", "చాలా ధన్యవాదాలు", "కృతజ్ఞతలు", "మీకు ధన్యవాదాలు", "థాంక్యూ"},
        "kn-IN": {"ಧನ್ಯವಾದಗಳು", "ತುಂಬಾ ಧನ್ಯವಾದಗಳು", "ಬಹಳ ಧನ್ಯವಾದಗಳು", "ಧನ್ಯವಾದ", "ನಿಮಗೆ ಧನ್ಯವಾದಗಳು", "ಥ್ಯಾಂಕ್ಯೂ"},
    },
    "ack": {
        "en-IN": {"okay", "ok", "alright", "got it"},
        "ta-IN": {"சரி", "சரிங்க", "ஆமாம்", "ஆம்", "பரவாயில்லை"},
        "hi-IN": {"ठीक है", "ठीक", "अच्छा", "समझ गया", "समझ गई", "हाँ", "जी"},
        "te-IN": {"సరే", "అలాగే", "అర్థమైంది", "అవును"},
        "kn-IN": {"ಸರಿ", "ಆಯಿತು", "ಅರ್ಥವಾಯಿತು", "ಹೌದು"},
    },
    "farewell": {
        "en-IN": {"bye", "goodbye", "see you", "see you later", "good night"},
        "ta-IN": {"போய் வருகிறேன்", "பிறகு பார்க்கலாம்", "இனிய இரவு", "சென்று வருகிறேன்"},
        "hi-IN": {"अलविदा", "फिर मिलेंगे", "शुभ रात्रि", "चलता हूँ", "चलती हूँ"},
        "te-IN": {"వీడ్కోలు", "మళ్లీ కలుద్దాం", "శుభ రాత్రి"},
        "kn-IN": {"ವಿದಾಯ", "ಮತ್ತೆ ಸಿಗೋಣ", "ಶುಭ ರಾತ್ರಿ"},
    },
    "how_are_you": {
        "en-IN": {"how are you", "how are you doing"},
        "ta-IN": {"நலமா", "எப்படி இருக்கிறீர்கள்", "எப்படி இருக்கீங்க"},
        "hi-IN": {"आप कैसे हैं", "कैसे हो", "आप कैसे हो"},
        "te-IN": {"ఎలా ఉన్నారు", "బాగున్నారా"},
        "kn-IN": {"ಹೇಗಿದ್ದೀರಾ", "ಚೆನ್ನಾಗಿದ್ದೀರಾ"},
    },
}

SMALL_TALK_REPLY = {
    "greeting": {
        "en-IN": "Hello! I am Arogya Saarathi. How can I help you with your health concerns today?",
        "ta-IN": "வணக்கம்! நான் ஆரோக்கிய சாரதி. இன்று உங்கள் உடல்நலப் பிரச்சனையில் எப்படி உதவலாம்?",
        "hi-IN": "नमस्ते! मैं आरोग्य सारथी हूँ। आज आपकी स्वास्थ्य संबंधी समस्या में कैसे मदद कर सकता हूँ?",
        "te-IN": "నమస్కారం! నేను ఆరోగ్య సారథిని. ఈ రోజు మీ ఆరోగ్య సమస్య విషయంలో ఎలా సహాయపడగలను?",
        "kn-IN": "ನಮಸ್ಕಾರ! ನಾನು ಆರೋಗ್ಯ ಸಾರಥಿ. ಇಂದು ನಿಮ್ಮ ಆರೋಗ್ಯ ಸಮಸ್ಯೆಯಲ್ಲಿ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?",
    },
    "thanks": {
        "en-IN": "You're welcome! If you have a health concern, tell me whenever you're ready.",
        "ta-IN": "மகிழ்ச்சி! உங்களுக்கு உடல்நலப் பிரச்சனை ஏதேனும் இருந்தால், தயாரானபோது சொல்லுங்கள்.",
        "hi-IN": "आपका स्वागत है! स्वास्थ्य संबंधी कोई परेशानी हो तो जब चाहें बता सकते हैं।",
        "te-IN": "మీకు స్వాగతం! మీకు ఏదైనా ఆరోగ్య సమస్య ఉంటే, సిద్ధంగా ఉన్నప్పుడు చెప్పండి.",
        "kn-IN": "ಸ್ವಾಗತ! ನಿಮಗೆ ಯಾವುದೇ ಆರೋಗ್ಯ ಸಮಸ್ಯೆಯಿದ್ದರೆ, ಸಿದ್ಧರಾದಾಗ ತಿಳಿಸಿ.",
    },
    "ack": {
        "en-IN": "Okay. I'm here if you need help with a health concern.",
        "ta-IN": "சரி. உடல்நலப் பிரச்சனையில் உதவி தேவைப்பட்டால் நான் இங்கே இருக்கிறேன்.",
        "hi-IN": "ठीक है। स्वास्थ्य संबंधी मदद चाहिए तो मैं यहाँ हूँ।",
        "te-IN": "సరే. ఆరోగ్య సమస్య విషయంలో సహాయం కావాలంటే నేను ఇங்கே ఉన్నాను.",
        "kn-IN": "ಸರಿ. ಆರೋಗ್ಯ ಸಮಸ್ಯೆಗೆ ಸಹಾಯ ಬೇಕಿದ್ದರೆ ನಾನು ಇಲ್ಲಿದ್ದೇನೆ.",
    },
    "farewell": {
        "en-IN": "Goodbye! Take care. You can return whenever you need help.",
        "ta-IN": "சென்று வாருங்கள்! கவனமாக இருங்கள். உதவி தேவைப்பட்டால் மீண்டும் வரலாம்.",
        "hi-IN": "अलविदा! अपना ध्यान रखें। जरूरत पड़ने पर फिर से आएँ।",
        "te-IN": "వీడ్కోలు! జాగ్రత్తగా ఉండండి. అవసరమైతే మళ్లీ సహాయం పొందవచ్చు.",
        "kn-IN": "ವಿದಾಯ! ನಿಮ್ಮ ಆರೋಗ್ಯದ ಕಾಳಜಿ ವಹಿಸಿ. ಸಹಾಯ ಬೇಕಾದಾಗ ಮತ್ತೆ ಬನ್ನಿ.",
    },
    "how_are_you": {
        "en-IN": "I'm here and ready to help. How can I support you with your health concerns?",
        "ta-IN": "உதவ நான் தயாராக இருக்கிறேன். உங்கள் உடல்நலப் பிரச்சனையில் எப்படி உதவலாம்?",
        "hi-IN": "मैं आपकी मदद के लिए तैयार हूँ। आपकी स्वास्थ्य संबंधी समस्या क्या है?",
        "te-IN": "మీకు సహాయం చేయడానికి సిద్ధంగా ఉన్నాను. మీ ఆరోగ్య సమస్య ఏమిటి?",
        "kn-IN": "ನಿಮಗೆ ಸಹಾಯ ಮಾಡಲು ಸಿದ್ಧನಿದ್ದೇನೆ. ನಿಮ್ಮ ಆರೋಗ್ಯ ಸಮಸ್ಯೆ ಏನು?",
    },
}


def _small_talk_intent(message, language):
    normalized = _normalize_text(message)
    # Accept English courtesy phrases in every selected language, while native
    # phrases are matched against the chosen locale. Exact matching prevents a
    # greeting keyword from masking a symptom in a longer sentence.
    for intent, locales in SMALL_TALK.items():
        phrases = set(locales.get("en-IN", set())) | set(locales.get(language, set()))
        if normalized in {_normalize_text(phrase) for phrase in phrases}:
            return intent
    return None


def generate_response(message, language="en-IN", context=None):
    language = language if language in LANGUAGES else "en-IN"
    t = TEXT[language]
    msg = message.casefold().strip()
    state = dict(context) if isinstance(context, dict) else {}
    stage = state.get("stage", "start")
    concerns = state.get("concerns", [])
    concerns = concerns if isinstance(concerns, list) else []
    details = dict(state.get("details", {})) if isinstance(state.get("details", {}), dict) else {}

    # Handle standalone greetings/thanks before emergency matching. This is
    # deliberately first so a courtesy phrase can never trigger 112. Exact
    # matching means mixed messages containing an emergency phrase still pass
    # through to the emergency check below.
    small_talk_intent = _small_talk_intent(msg, language)
    if small_talk_intent:
        return {"response": SMALL_TALK_REPLY[small_talk_intent][language],
                "category": "small_talk", "intent": small_talk_intent,
                "emergency": False,
                "context": {"stage": stage, "concerns": concerns, "details": details}}

    if _emergency_match(msg):
        return {"response": t["emergency"], "category": "emergency",
                "emergency": True, "context": {"stage": "start", "concerns": [], "details": {}}}

    detected = _find_terms(msg, SYMPTOMS)
    localized_detected = [SYMPTOM_LABELS[language].get(item, item) for item in detected]

    if stage == "duration":
        details["duration"] = message.strip()
        if detected:
            concerns = list(dict.fromkeys(concerns + detected))
        state = {"stage": "other_symptoms", "concerns": concerns, "details": details}
        localized_concerns = [SYMPTOM_LABELS[language].get(item, item) for item in concerns]
        return {"response": t["ask_more"].format(items=", ".join(localized_concerns) or "your concern",
                    duration=details["duration"]),
                "category": "followup", "emergency": False, "context": state}

    if stage == "other_symptoms":
        if detected:
            concerns = list(dict.fromkeys(concerns + detected))
        no_other = any(x in msg for x in ["no other", "nothing else", "none",
            "வேறு அறிகுறிகள் இல்லை", "कोई अन्य लक्षण नहीं", "ఇతర లక్షణాలు లేవు", "ಬೇರೆ ಲಕ್ಷಣಗಳಿಲ್ಲ"])
        details["additional_symptoms"] = "None reported" if no_other else (message.strip() if not detected else ", ".join(detected))
        localized_concerns = [SYMPTOM_LABELS[language].get(item, item) for item in concerns]
        summary = t["summary"].format(items=", ".join(localized_concerns) or "Not identified",
                    duration=details.get("duration", "Not provided"),
                    details=details["additional_symptoms"])
        return {"response": summary, "category": "summary", "emergency": False,
                "show_navigation": True,
                "context": {"stage": "complete", "concerns": concerns, "details": details}}

    if detected:
        concerns = list(dict.fromkeys(concerns + detected))
        state = {"stage": "duration", "concerns": concerns, "details": {}}
        localized_concerns = [SYMPTOM_LABELS[language].get(item, item) for item in concerns]
        return {"response": t["ask_duration"].format(items=", ".join(localized_concerns)),
                "category": "followup", "emergency": False, "context": state}

    return {"response": t["default"], "category": "general", "emergency": False,
            "context": {"stage": "start", "concerns": [], "details": {}}}
