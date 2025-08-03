const userId = "demo_user123"; // For demo, use user login/session id if real

function addToChat(role, text) {
    const chat = document.getElementById("chatbox");
    chat.innerHTML += `<b>${role}:</b> ${text}<br>`;
    chat.scrollTop = chat.scrollHeight;
}
async function sendMessage() {
    const input = document.getElementById("input");
    const msg = input.value.trim();
    if (!msg) return;
    
    addToChat("You", msg);
    input.value = "";

    try {
        const resp = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ user_id: userId, prompt: msg })
        });

        const data = await resp.json();
        // Handle both response formats (data.reply or data.response)
        const botResponse = data.reply || data.response || "No response from bot";
        
        // Check if response is an error message
        if (typeof botResponse === 'object' && botResponse.message) {
            addToChat("Error", botResponse.message);
        } else {
            addToChat("Bot", botResponse);
        }
    } catch (error) {
        console.error("Error:", error);
        addToChat("Error", "Failed to get response from bot");
    }
}

function addToChat(role, text) {
    const chat = document.getElementById("chatbox");
    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role.toLowerCase()}-message`;
    messageDiv.innerHTML = text;
    chat.appendChild(messageDiv);
    chat.scrollTop = chat.scrollHeight;
}