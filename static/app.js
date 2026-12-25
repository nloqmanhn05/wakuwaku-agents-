document.addEventListener('DOMContentLoaded', () => {
    const sessionId = Math.random().toString(36).substring(2, 15);
    const textInput = document.getElementById('text-input');
    const sendButton = document.getElementById('send-button');
    const characterImage = document.getElementById('character-image');
    const status = document.getElementById('status');

    const openMouthImg = `/static/images/mouth_open.jpg?v=${sessionId}`;
    const closedMouthImg = `/static/images/mouth_closed.jpg?v=${sessionId}`;

    // Apply cache-busted source immediately and preload images
    characterImage.src = closedMouthImg;
    const preloadOpen = new Image();
    preloadOpen.src = openMouthImg;
    const preloadClosed = new Image();
    preloadClosed.src = closedMouthImg;

    let selectedVoice = null;
    let lipSyncInterval;
    let activeUtterance = null;
    let speakTimeout = null;

    function loadPreferredVoice() {
        const allVoices = speechSynthesis.getVoices();
        if (allVoices.length === 0) return;

        selectedVoice =
            allVoices.find(voice => voice.name === 'Microsoft David - English (United States)') ||
            allVoices.find(voice => voice.lang === 'en-US' && voice.localService) ||
            allVoices.find(voice => voice.lang === 'en-US') ||
            null;
    }

    loadPreferredVoice();
    if (speechSynthesis.onvoiceschanged !== undefined) {
        speechSynthesis.onvoiceschanged = loadPreferredVoice;
    }

    const typewriter = (text, element, speed = 50) => {
        if (window.Intl && Intl.Segmenter) {
            const segmenter = new Intl.Segmenter(undefined, { granularity: 'grapheme' });
            const segments = Array.from(segmenter.segment(text)).map(s => s.segment);

            let i = 0;
            element.innerHTML = "";

            function type() {
                if (i < segments.length) {
                    element.innerHTML += segments[i];
                    i++;
                    setTimeout(type, speed);
                }
            }
            type();
        } else {
            let i = 0;
            element.innerHTML = "";
            function type() {
                if (i < text.length) {
                    element.innerHTML += text.charAt(i);
                    i++;
                    setTimeout(type, speed);
                }
            }
            type();
        }
    };

    const speak = (text) => {
        clearTimeout(speakTimeout);
        clearInterval(lipSyncInterval);
        characterImage.src = closedMouthImg;

        const startSpeaking = () => {
            const utterance = new SpeechSynthesisUtterance(text);
            activeUtterance = utterance;

            if (!selectedVoice) {
                loadPreferredVoice();
            }
            if (selectedVoice) {
                utterance.voice = selectedVoice;
                utterance.lang = 'en-US';
            }

            utterance.onstart = () => {
                clearInterval(lipSyncInterval);
                let mouthOpen = true;
                lipSyncInterval = setInterval(() => {
                    characterImage.src = mouthOpen ? openMouthImg : closedMouthImg;
                    mouthOpen = !mouthOpen;
                }, 150);
            };

            utterance.onend = () => {
                clearInterval(lipSyncInterval);
                characterImage.src = closedMouthImg;
                activeUtterance = null;
            };

            utterance.onerror = (event) => {
                console.error('SpeechSynthesis error:', event);
                clearInterval(lipSyncInterval);
                characterImage.src = closedMouthImg;
                activeUtterance = null;
            };

            speechSynthesis.resume();
            speechSynthesis.speak(utterance);
        };

        if (speechSynthesis.speaking || speechSynthesis.pending) {
            speechSynthesis.cancel();
            speakTimeout = setTimeout(startSpeaking, 50);
        } else {
            startSpeaking();
        }
    };

    const handleSendMessage = async () => {
        const message = textInput.value.trim();
        if (!message) return;

        textInput.value = '';
        textInput.style.height = '50px';
        status.textContent = "Thinking...";

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message, session_id: sessionId }),
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            typewriter(data.response, status);
            speak(data.response);
        } catch (error) {
            console.error('Error:', error);
            const errorMessage = 'Sorry, something went wrong. Please try again.';
            typewriter(errorMessage, status);
            speak(errorMessage);
        }
    };

    sendButton.addEventListener('click', handleSendMessage);

    textInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSendMessage();
        }
    });

    textInput.addEventListener('input', () => {
        textInput.style.height = 'auto';
        textInput.style.height = `${textInput.scrollHeight}px`;
    });
});
