async function sendMessage() {

    const messageInput = document.getElementById("message")

    const message = messageInput.value

    if (message === "") {
        return
    }

    const chatBox = document.getElementById("chat-box")

    chatBox.innerHTML += `
        <div class="user">
            <b>You:</b> ${message}
        </div>
    `

    messageInput.value = ""

    const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        }
    )

    const data = await response.json()

    chatBox.innerHTML += `
        <div class="bot">
            <b>Bot:</b> ${data.reply}
        </div>
    `

    chatBox.scrollTop = chatBox.scrollHeight
}
async function loadHistory() {

    const response = await fetch(
        "http://127.0.0.1:8000/history/101"
    )

    const data = await response.json()

    const chatBox = document.getElementById("chat-box")

    chatBox.innerHTML = ""

    data.history.forEach(chat => {

        chatBox.innerHTML += `
            <div class="user">
                <b>You:</b> ${chat.user_message}
            </div>

            <div class="bot">
                <b>Bot:</b> ${chat.bot_reply}
            </div>
        `
    })
}