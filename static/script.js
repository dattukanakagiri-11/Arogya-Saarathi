(() => {
"use strict";
const $ = (id) => document.getElementById(id);
const language = $("language"), micButton = $("micButton"), voiceStatus = $("voiceStatus");
const userInput = $("userInput"), chatForm = $("chatForm"), chatBox = $("chatBox");
const speakButton = $("speakButton"), sendButton = $("sendButton");
let lastResponse = "", recognition = null, listening = false;
let conversationContext = {stage:"start", concerns:[], details:{}};

const ui = {
 "en-IN": {title:"How can we help you today?", welcome:"Speak or type in your preferred language.", tap:"Tap the microphone to speak", listening:"Listening…", placeholder:"Type your health concern…", send:"Send", description:"Tell us what you are experiencing"},
 "ta-IN": {title:"உங்களுக்கு எப்படி உதவலாம்?", welcome:"உங்கள் மொழியில் பேசவும் அல்லது தட்டச்சு செய்யவும்.", tap:"பேச மைக்ரோஃபோனை அழுத்தவும்", listening:"கேட்கிறது…", placeholder:"உங்கள் உடல்நலப் பிரச்சனையை எழுதவும்…", send:"அனுப்பு", description:"உங்களுக்கு உள்ள பிரச்சனையைச் சொல்லுங்கள்"},
 "hi-IN": {title:"हम आपकी कैसे मदद कर सकते हैं?", welcome:"अपनी भाषा में बोलें या लिखें।", tap:"बोलने के लिए माइक्रोफ़ोन दबाएं", listening:"सुन रहा है…", placeholder:"अपनी स्वास्थ्य समस्या लिखें…", send:"भेजें", description:"अपनी परेशानी बताएं"},
 "te-IN": {title:"మేము మీకు ఎలా సహాయం చేయగలం?", welcome:"మీ భాషలో మాట్లాడండి లేదా టైప్ చేయండి.", tap:"మాట్లాడటానికి మైక్రోఫోన్ నొక్కండి", listening:"వింటున్నాను…", placeholder:"మీ ఆరోగ్య సమస్యను టైప్ చేయండి…", send:"పంపండి", description:"మీకు ఉన్న సమస్యను చెప్పండి"},
 "kn-IN": {title:"ನಾವು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು?", welcome:"ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಮಾತನಾಡಿ ಅಥವಾ ಟೈಪ್ ಮಾಡಿ.", tap:"ಮಾತನಾಡಲು ಮೈಕ್ರೊಫೋನ್ ಒತ್ತಿರಿ", listening:"ಕೇಳುತ್ತಿದೆ…", placeholder:"ನಿಮ್ಮ ಆರೋಗ್ಯ ಸಮಸ್ಯೆಯನ್ನು ಟೈಪ್ ಮಾಡಿ…", send:"ಕಳುಹಿಸಿ", description:"ನಿಮ್ಮ ಸಮಸ್ಯೆಯನ್ನು ತಿಳಿಸಿ"}
};
function updateLanguage() {
 const t=ui[language.value] || ui["en-IN"];
 document.documentElement.lang=language.value;
 $("welcomeTitle").textContent=t.title; $("welcomeText").textContent=t.welcome;
 voiceStatus.textContent=t.tap; $("voiceDescription").textContent=t.description;
 userInput.placeholder=t.placeholder; sendButton.textContent=t.send;
}
function addMessage(text,type) {
 const node=document.createElement("div"); node.className="message "+(type==="user"?"user-message":"bot-message");
 node.textContent=text; chatBox.appendChild(node); chatBox.scrollTop=chatBox.scrollHeight; return node;
}
function addLink(label,url) {
 const a=document.createElement("a"); a.className="health-link"; a.textContent=label+" →"; a.href=url;
 if(!url.startsWith("tel:")){a.target="_blank";a.rel="noopener noreferrer";}
 chatBox.appendChild(a); chatBox.scrollTop=chatBox.scrollHeight;
}
function addNavigationLinks() {
 addLink("Find nearby hospitals / PHCs","https://www.google.com/maps/search/?api=1&query=hospitals+and+Primary+Health+Centres");
 addLink("Consult a doctor through eSanjeevani","https://esanjeevani.mohfw.gov.in/");
}
function resetConversation() {
 conversationContext={stage:"start",concerns:[],details:{}}; lastResponse="";
 if(window.speechSynthesis) window.speechSynthesis.cancel();
}
function speechErrorMessage(code) {
 const messages={
  "not-allowed":"Microphone permission is blocked. Allow microphone access in browser site settings.",
  "service-not-allowed":"The browser speech service is unavailable. Try Chrome/Edge and check your internet connection.",
  "no-speech":"No speech was detected. Move closer to the microphone and try again.",
  "audio-capture":"No microphone was found. Check Windows input device settings.",
  "network":"Speech recognition needs a working internet connection in this browser.",
  "language-not-supported":"Speech recognition may not support this language on this browser/device.",
  "aborted":"Voice input was cancelled."
 };
 return messages[code] || ("Voice recognition error: "+code+". You can type your message instead.");
}
const SpeechRecognition=window.SpeechRecognition || window.webkitSpeechRecognition;
if(SpeechRecognition) {
 recognition=new SpeechRecognition(); recognition.continuous=false; recognition.interimResults=true; recognition.maxAlternatives=1;
 recognition.onstart=()=>{listening=true;micButton.classList.add("listening");voiceStatus.textContent=ui[language.value].listening;userInput.value="";};
 recognition.onresult=(event)=>{
  let finalText="", interim="";
  for(let i=event.resultIndex;i<event.results.length;i++){
   const transcript=event.results[i][0].transcript;
   if(event.results[i].isFinal) finalText+=transcript; else interim+=transcript;
  }
  userInput.value=(finalText||interim).trim();
  if(finalText) voiceStatus.textContent="Speech captured. Review the text and press Send.";
 };
 recognition.onerror=(event)=>{voiceStatus.textContent=speechErrorMessage(event.error);};
 recognition.onend=()=>{listening=false;micButton.classList.remove("listening");if(!userInput.value.trim()) voiceStatus.textContent=ui[language.value].tap;};
} else {
 micButton.disabled=true; voiceStatus.textContent="Voice recognition is not supported in this browser. Please type your message.";
}
micButton.addEventListener("click",()=>{
 if(!recognition){alert("This browser does not support speech recognition. Please use the text box.");return;}
 if(listening){recognition.stop();return;}
 try{recognition.lang=language.value;recognition.start();}
 catch(err){voiceStatus.textContent="Could not start microphone. Check permissions or wait a moment and retry.";console.error(err);}
});
function speak(text) {
 if(!text || !("speechSynthesis" in window)){voiceStatus.textContent="Speech playback is unavailable in this browser.";return;}
 window.speechSynthesis.cancel(); const utterance=new SpeechSynthesisUtterance(text);
 utterance.lang=language.value; utterance.rate=0.88; window.speechSynthesis.speak(utterance);
}
speakButton.addEventListener("click",()=>{if(lastResponse)speak(lastResponse);else alert("There is no response to play yet.");});
language.addEventListener("change",()=>{if(recognition && listening) recognition.stop();resetConversation();updateLanguage();});
chatForm.addEventListener("submit",async(event)=>{
 event.preventDefault(); const message=userInput.value.trim(); if(!message||sendButton.disabled)return;
 const selectedLanguage=language.value; addMessage(message,"user"); userInput.value="";
 sendButton.disabled=true; micButton.disabled=true;
 try {
  const response=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message,language:selectedLanguage,context:conversationContext})});
  const data=await response.json(); if(!response.ok)throw new Error(data.error||"Server request failed");
  lastResponse=data.response||"I could not prepare a response.";
  conversationContext=data.context||{stage:"start",concerns:[],details:{}};
  const bot=addMessage(lastResponse,"bot");
  if(data.emergency){bot.classList.add("emergency-message");addLink("Call Emergency – 112","tel:112");addLink("Call Ambulance – 108 (where available)","tel:108");}
  if(data.show_navigation || data.category==="summary") addNavigationLinks();
  speak(lastResponse);
 } catch(err) {
  console.error(err); lastResponse=""; addMessage("The service could not process your message. Please try again. If you may be experiencing an emergency, call 112.", "bot");
 } finally {sendButton.disabled=false;micButton.disabled=!recognition;userInput.focus();}
});
$("hospitalButton").addEventListener("click",()=>{
 if(!navigator.geolocation){manualLocation();return;}
 const useGPS=confirm("Use your current location to search nearby hospitals?\nOK: Use location\nCancel: Enter a place manually");
 if(!useGPS){manualLocation();return;}
 addMessage("Requesting your location…","bot");
 navigator.geolocation.getCurrentPosition(pos=>{
  const {latitude,longitude}=pos.coords;
  addLink("Open nearby hospitals in Google Maps",`https://www.google.com/maps/search/hospitals/@${latitude},${longitude},14z`);
 },()=>manualLocation(),{enableHighAccuracy:false,timeout:10000,maximumAge:60000});
});
function manualLocation(){const place=prompt("Enter your village, town or district:");if(place&&place.trim())addLink("Search hospitals near "+place.trim(),"https://www.google.com/maps/search/?api=1&query="+encodeURIComponent("hospitals and Primary Health Centres near "+place.trim()));}
$("doctorButton").addEventListener("click",()=>window.open("https://esanjeevani.mohfw.gov.in/","_blank","noopener,noreferrer"));
$("schemeButton").addEventListener("click",()=>{
 lastResponse="Government healthcare services\n\n1. Ayushman Bharat PM-JAY – hospitalisation coverage for eligible families.\n2. Ayushman Arogya Mandir – primary healthcare services.\n3. eSanjeevani – online doctor consultation.\n\nCheck official websites for eligibility and availability.";
 addMessage(lastResponse,"bot");addLink("Ayushman Bharat PM-JAY","https://pmjay.gov.in/");addLink("Ayushman Arogya Mandir","https://aam.mohfw.gov.in/");addLink("eSanjeevani","https://esanjeevani.mohfw.gov.in/");
});
$("emergencyButton").addEventListener("click",()=>{
 lastResponse="EMERGENCY ASSISTANCE\n\n112 – National Emergency Response Support System.\n108 – Ambulance service where available.\n\nIf someone may be in immediate danger, seek emergency medical help now.";
 addMessage(lastResponse,"bot");addLink("Call Emergency – 112","tel:112");addLink("Call Ambulance – 108","tel:108");
});
$("clearButton").addEventListener("click",()=>{chatBox.innerHTML="";resetConversation();addMessage("Hello! I am Arogya Saarathi, your healthcare access companion. How can I help?","bot");});
updateLanguage();
})();
