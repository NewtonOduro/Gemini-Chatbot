const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");
const historyContainer = document.getElementById("history");


function removeWelcome() {
    const welcome = document.querySelector(".welcome");

    if (welcome) {
        welcome.remove();
    }
}


function addMessage(role, content) {

    removeWelcome();

    const message = document.createElement("div");

    message.className = `message ${role}`;

    const avatar = document.createElement("div");

    avatar.className = "avatar";

    avatar.textContent =
        role === "user"
            ? "You"
            : "✦";


    const messageContent = document.createElement("div");

    messageContent.className = "message-content";

    messageContent.textContent = content;


    message.appendChild(avatar);

    message.appendChild(messageContent);

    messages.appendChild(message);

    messages.scrollTop = messages.scrollHeight;

    return messageContent;
}


function addLoadingMessage() {

    removeWelcome();

    const message = document.createElement("div");

    message.className = "message assistant";

    message.innerHTML = `
        <div class="avatar">✦</div>

        <div class="message-content">
            Thinking...
        </div>
    `;

    messages.appendChild(message);

    messages.scrollTop = messages.scrollHeight;

    return message;
}


async function sendMessage(message) {

    sendBtn.disabled = true;

    const loadingMessage = addLoadingMessage();

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();

        loadingMessage.remove();

        if (!response.ok) {

            throw new Error(
                data.error ||
                'Server error (${response.status})'
            );

        }


        loadingMessage.remove();

        addMessage(
            "assistant",
            data.answer
        );


        loadHistory();


    } catch (error) {

        loadingMessage.remove();

        console.error(
            "Chat error:",
            error  
        );

        addMessage(
            "assistant",
            `Error: ${error.message}`
        );

    } finally {

        sendBtn.disabled = false;

        messageInput.focus();

    }
}


chatForm.addEventListener(
    "submit",
    async (event) => {

        event.preventDefault();

        const message =
            messageInput.value.trim();

        if (!message) {
            return;
        }

        addMessage(
            "user",
            message
        );

        messageInput.value = "";

        await sendMessage(message);

    }
);


messageInput.addEventListener(
    "keydown",
    (event) => {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            chatForm.requestSubmit();

        }

    }
);


async function loadHistory() {

    try {

        const response =
            await fetch("/api/history");

        const data =
            await response.json();


        historyContainer.innerHTML = "";


        data.messages
            .filter(message => message.role === "user")
            .slice(-20)
            .reverse()
            .forEach(message => {

                const item =
                    document.createElement("div");

                item.textContent =
                    message.content.length > 35
                        ? message.content.substring(0, 35) + "..."
                        : message.content;

                item.style.padding = "10px";
                item.style.cursor = "pointer";
                item.style.borderRadius = "8px";

                historyContainer.appendChild(item);

            });

    } catch (error) {

        console.error(
            "History error:",
            error
        );

    }
}


newChatBtn.addEventListener(
    "click",
    () => {

        messages.innerHTML = `
            <div class="welcome">

                <div class="logo">
                    ✦
                </div>

                <h1>
                    How can I help you?
                </h1>

                <p>
                    Ask me anything.
                </p>

            </div>
        `;

        messageInput.value = "";

    }
);


loadHistory();