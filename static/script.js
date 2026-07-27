/* ==========================================
   AI Voice Assistant
   script.js
========================================== */

// ------------------------------------------
// Utility Functions
// ------------------------------------------

function getCurrentTime() {

    const now = new Date();

    return now.toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

}


// Load voices (important for Edge & Chrome)

window.speechSynthesis.onvoiceschanged = function () {
    window.speechSynthesis.getVoices();
};


// ------------------------------------------
// Text To Speech
// ------------------------------------------

function speak(text) {

    if (!text || text.trim() === "") {
        return;
    }

    // Stop any previous speech
    window.speechSynthesis.cancel();

    const utterance = new SpeechSynthesisUtterance(text);

    // Get available voices
    const voices = window.speechSynthesis.getVoices();

    // Prefer an English voice
    let selectedVoice = voices.find(
        voice => voice.lang === "en-IN"
    );

    if (!selectedVoice) {
        selectedVoice = voices.find(
            voice => voice.lang.startsWith("en")
        );
    }

    if (selectedVoice) {
        utterance.voice = selectedVoice;
    }

    utterance.lang = "en-IN";
    utterance.rate = 1;
    utterance.pitch = 1;
    utterance.volume = 1;

    utterance.onstart = function () {

        console.log("Assistant started speaking...");

    };

    utterance.onend = function () {

        console.log("Assistant finished speaking.");

    };

    utterance.onerror = function (event) {

        console.error("Speech Error:", event.error);

    };

    window.speechSynthesis.speak(utterance);

}
// ------------------------------------------
// Welcome Message
// ------------------------------------------

window.onload = function () {

    document.querySelector("#welcome .bubble").innerHTML = `
        🤖 <strong>Hello!</strong> I'm your AI Voice Assistant.<br><br>
        How can I help you today?
    `;

};

// ------------------------------------------
// Send Message
// ------------------------------------------

function sendMessage() {

    const input = document.getElementById("message");

    const message = input.value.trim();

    if (message === "") {

        return;

    }

    const chat = document.getElementById("chat");

    chat.innerHTML += `
        <div class="message user">
            <div class="bubble">
                👤 ${message}
                <div class="time">${getCurrentTime()}</div>
            </div>
        </div>
    `;

    input.value = "";

    chat.scrollTop = chat.scrollHeight;

    const typingId = "typing-" + Date.now();

    chat.innerHTML += `
        <div class="message assistant" id="${typingId}">
            <div class="bubble typing">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

    fetch("/ask", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    })

    .then(response => response.json())

    .then(data => {

        const reply = data.reply || "Sorry, I couldn't generate a response.";

        // Check if backend wants to open a website
        if (reply.startsWith("OPEN_URL:")) {

            const url = reply.replace("OPEN_URL:", "");

            window.open(url, "_blank");

            document.getElementById(typingId).innerHTML = `
                <div class="bubble">
                    🤖 Opening website...
                    <div class="time">${getCurrentTime()}</div>
                </div>
            `;

            speak("Opening website.");

        } else {

            document.getElementById(typingId).innerHTML = `
                <div class="bubble">
                    🤖 ${reply.replace(/\n/g, "<br>")}
                    <div class="time">${getCurrentTime()}</div>
                </div>
            `;

            speak(reply);

        }

        chat.scrollTop = chat.scrollHeight;

        if(data.reminder_id){

        checkReminder(data.reminder_id);

    }
    })
    .catch(error => {

        console.error(error);

        document.getElementById(typingId).innerHTML = `
            <div class="bubble">
                ❌ Something went wrong.
            </div>
        `;

    });

}

// ------------------------------------------
// Voice Recognition
// ------------------------------------------

function startListening() {

    if (!("webkitSpeechRecognition" in window)) {

        alert("Speech Recognition is not supported in this browser.");

        return;

    }

    // Stop assistant if it is speaking
    window.speechSynthesis.cancel();

    const recognition = new webkitSpeechRecognition();

    const mic = document.getElementById("micBtn");

    mic.classList.add("listening");
    mic.innerHTML = "🎙";

    recognition.lang = "en-IN";
    recognition.interimResults = true;
    recognition.continuous = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = function(event) {

        let transcript = "";

        for (let i = event.resultIndex; i < event.results.length; i++) {

            transcript += event.results[i][0].transcript;

        }

        document.getElementById("message").value = transcript;

        if (event.results[event.results.length - 1].isFinal) {

            mic.classList.remove("listening");
            mic.innerHTML = "🎤";

            sendMessage();

        }

    };

    recognition.onerror = function(event) {

        console.error(event.error);

        mic.classList.remove("listening");
        mic.innerHTML = "🎤";

    };

    recognition.onend = function() {

        mic.classList.remove("listening");
        mic.innerHTML = "🎤";

    };

    recognition.start();

}

// ------------------------------------------
// Event Listeners
// ------------------------------------------

document.addEventListener("DOMContentLoaded", function () {

    const messageBox = document.getElementById("message");
    const newChatBtn = document.getElementById("newChatBtn");

    messageBox.addEventListener("keypress", function (event) {

        if (event.key === "Enter") {

            event.preventDefault();

            sendMessage();

        }

    });

    newChatBtn.addEventListener("click", function () {

        document.getElementById("chat").innerHTML = `
            <div id="welcome" class="message assistant">
                <div class="bubble">
                    🤖 New conversation started.<br><br>
                    How can I help you today?
                </div>
            </div>
        `;

    });

});

// ----------------------------
// Reminder Checker
// ----------------------------

function checkReminder(reminderId) {

    let interval = setInterval(() => {

        fetch(`/check_reminder/${reminderId}`)

        .then(response => response.json())

        .then(data => {

            if (data.done) {

                clearInterval(interval);

                addBotMessage(data.reply);

                speak(data.reply);

            }

        })

        .catch(error => {
            console.error("Reminder Error:", error);
        });


    }, 1000);

}

function addBotMessage(text){

    const chat = document.getElementById("chat");

    chat.innerHTML += `
        <div class="message assistant">
            <div class="bubble">
                🤖 ${text}
                <div class="time">${getCurrentTime()}</div>
            </div>
        </div>
    `;

    chat.scrollTop = chat.scrollHeight;

}

const attachBtn = document.getElementById("attachBtn");
const fileInput = document.getElementById("fileInput");

attachBtn.onclick = () => {
    fileInput.click();
};

fileInput.onchange = async () => {

    if (!fileInput.files.length) return;

    const file = fileInput.files[0];

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    addBotMessage(data.reply);
    speak(data.reply);

    fileInput.value = "";
};