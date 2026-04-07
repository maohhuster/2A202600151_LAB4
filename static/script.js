document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const chatContainer = document.getElementById('chat-container');
    const typingIndicator = document.getElementById('typing-indicator');
    
    // Generate an anonymous thread id for this session
    const threadId = 'thread_' + Math.random().toString(36).substring(2, 10);

    function scrollToBottom() {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    function addMessage(content, isUser) {
        const wrapper = document.createElement('div');
        wrapper.className = `message-wrapper ${isUser ? 'user-message-wrapper' : 'ai-message-wrapper'}`;
        
        const message = document.createElement('div');
        message.className = `message ${isUser ? 'user-message' : 'ai-message'} fadeInUp`;
        
        const messageContent = document.createElement('div');
        messageContent.className = 'message-content';
        
        // Parse markdown if it's the AI reply
        if (!isUser) {
            messageContent.innerHTML = marked.parse(content);
        } else {
            messageContent.textContent = content; // Text only to prevent XSS
        }
        
        message.appendChild(messageContent);
        wrapper.appendChild(message);
        chatContainer.appendChild(wrapper);
        scrollToBottom();
    }

    async function handleSend() {
        const text = input.value.trim();
        if (!text) return;
        
        // 1. Add user message
        addMessage(text, true);
        input.value = '';
        
        // 2. Show typing indicator
        typingIndicator.style.display = 'block';
        chatContainer.appendChild(typingIndicator); // move to bottom
        scrollToBottom();

        // 3. Call API
        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: text,
                    thread_id: threadId
                })
            });
            
            if (!response.ok) {
                throw new Error('API request failed');
            }
            
            const data = await response.json();
            
            // 4. Hide typing indicator & add AI response
            typingIndicator.style.display = 'none';
            addMessage(data.reply, false);
            
        } catch (error) {
            console.error(error);
            typingIndicator.style.display = 'none';
            addMessage("Xin lỗi, tôi đang gặp sự cố kỹ thuật. Vui lòng thử lại sau.", false);
        }
    }

    // Event listeners
    sendBtn.addEventListener('click', handleSend);
    input.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handleSend();
        }
    });

    // Setup clear markdown defaults
    marked.setOptions({
        breaks: true, // translate newlines to <br>
    });
});
