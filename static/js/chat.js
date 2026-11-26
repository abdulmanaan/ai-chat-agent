const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatMessages = document.getElementById('chatMessages');
const chatWelcome = document.getElementById('chatWelcome');

// Auto-resize textarea as user types
if (messageInput) {
    messageInput.addEventListener('input', function () {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 160) + 'px';
    });

    messageInput.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
}

if (sendBtn) {
    sendBtn.addEventListener('click', function () {
        sendMessage();
    });
}

function sendMessage() {
    const text = messageInput.value.trim();
    if (!text) return;

    if (chatWelcome) {
        chatWelcome.style.display = 'none';
    }

    appendMessage('user', text);

    messageInput.value = '';
    messageInput.style.height = 'auto';

    const typingId = showTyping();

    fetch('/chat/send/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken'),
        },
        body: JSON.stringify({ message: text }),
    })
    .then(res => res.json())
    .then(data => {
        removeTyping(typingId);

        if (data.limit_reached) {
            showPremiumBanner();
            disableInput();
            updateCounter(0);
        } else if (data.error) {
            appendMessage('ai', data.error);
        } else {
            appendMessage('ai', data.response);
            updateCounter(data.messages_left);

            // Show banner when the very last message is used
            if (data.messages_left === 0) {
                showPremiumBanner();
                disableInput();
            }
        }
    })
    .catch(() => {
        removeTyping(typingId);
        appendMessage('ai', 'Something went wrong. Please try again.');
    });
}

// Show a simple limit banner inside the chat messages area
function showPremiumBanner() {
    if (document.getElementById('premiumBanner')) return;

    const banner = document.createElement('div');
    banner.id = 'premiumBanner';
    banner.classList.add('premium-banner');
    banner.innerHTML = `
        <p class="premium-banner-title">Daily limit reached</p>
        <p class="premium-banner-text">
            You have used all 100 free messages for today.
            To continue chatting, you will need a Premium plan.
            Your free limit resets automatically every day at midnight.
        </p>
    `;
    chatMessages.appendChild(banner);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Disable the text input area
function disableInput() {
    const inputArea = document.querySelector('.chat-input-area');
    if (inputArea) {
        inputArea.innerHTML = `
            <div class="chat-input-wrapper input-disabled">
                <textarea
                    class="chat-input"
                    placeholder="Daily limit reached. Come back tomorrow."
                    rows="1"
                    disabled
                ></textarea>
            </div>
            <p class="chat-input-hint">Your limit resets at midnight.</p>
        `;
    }
}

function appendMessage(sender, text) {
    const wrapper = document.createElement('div');
    wrapper.classList.add('message-wrapper');
    wrapper.classList.add(sender === 'user' ? 'message-user' : 'message-ai');

    if (sender === 'ai') {
        const avatar = document.createElement('div');
        avatar.classList.add('ai-avatar');
        avatar.textContent = '✦';
        wrapper.appendChild(avatar);
    }

    const bubble = document.createElement('div');
    bubble.classList.add('message-bubble');
    bubble.textContent = text;
    wrapper.appendChild(bubble);

    chatMessages.appendChild(wrapper);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showTyping() {
    const id = 'typing-' + Date.now();
    const wrapper = document.createElement('div');
    wrapper.classList.add('message-wrapper', 'message-ai');
    wrapper.id = id;

    const avatar = document.createElement('div');
    avatar.classList.add('ai-avatar');
    avatar.textContent = '✦';

    const bubble = document.createElement('div');
    bubble.classList.add('message-bubble', 'typing-bubble');
    bubble.innerHTML = '<span></span><span></span><span></span>';

    wrapper.appendChild(avatar);
    wrapper.appendChild(bubble);
    chatMessages.appendChild(wrapper);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return id;
}

function removeTyping(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function updateCounter(left) {
    const counter = document.getElementById('messageCounter');
    if (counter) {
        counter.textContent = left + ' messages left today';
        if (left <= 10) {
            counter.classList.add('counter-low');
        }
    }
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        document.cookie.split(';').forEach(function (cookie) {
            cookie = cookie.trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
            }
        });
    }
    return cookieValue;
}

// Scroll to bottom on page load
window.addEventListener('load', function () {
    if (chatMessages) {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
});
