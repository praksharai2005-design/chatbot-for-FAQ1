const form = document.querySelector("#chat-form");
const input = document.querySelector("#question");
const messages = document.querySelector("#messages");
const suggestions = document.querySelector("#suggestions");

function addMessage(text, sender, score) {
  const row = document.createElement("div");
  row.className = `message-row ${sender === "user" ? "user-row" : "bot-row"}`;
  if (sender === "bot") {
    const avatar = document.createElement("div");
    avatar.className = "avatar small";
    avatar.textContent = "N";
    row.append(avatar);
  }
  const message = document.createElement("div");
  message.className = `message ${sender === "user" ? "user-message" : "bot-message"}`;
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  const time = document.createElement("time");
  time.textContent = score ? `Matched FAQ - ${Math.round(score * 100)}%` : "Just now";
  message.append(paragraph, time);
  row.append(message);
  messages.append(row);
  messages.scrollTop = messages.scrollHeight;
}

async function askQuestion(question) {
  addMessage(question, "user");
  const typing = document.createElement("div");
  typing.className = "message-row bot-row";
  typing.innerHTML = '<div class="avatar small">N</div><div class="message bot-message"><p class="typing">Searching the help center...</p></div>';
  messages.append(typing);
  messages.scrollTop = messages.scrollHeight;
  try {
    const response = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question }) });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    typing.remove();
    addMessage(data.answer, "bot", data.faq?.score);
  } catch (error) {
    typing.remove();
    addMessage(error.message, "bot");
  }
}

form.addEventListener("submit", (event) => { event.preventDefault(); const question = input.value.trim(); if (question) { input.value = ""; askQuestion(question); } });
suggestions.addEventListener("click", (event) => { if (event.target.matches("button")) askQuestion(event.target.dataset.question); });
document.querySelector("#clear-chat").addEventListener("click", () => { messages.innerHTML = '<div class="message-row bot-row"><div class="avatar small">N</div><div class="message bot-message"><p>Hi, I’m Northstar. What can I help you find today?</p><time>Just now</time></div></div>'; messages.append(suggestions); });
