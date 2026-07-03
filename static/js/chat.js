// ── Section Detection ──
const SECTION_LABELS = {
  hero: "Hero / Overview",
  features: "Features",
  pricing: "Pricing",
  faq: "FAQ",
  general: "General"
};

let currentSection = "hero";
const sectionLabel = document.getElementById("current-section-label");

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting && entry.intersectionRatio > 0.4) {
      const sec = entry.target.dataset.section;
      if (sec && sec !== currentSection) {
        currentSection = sec;
        sectionLabel.textContent = SECTION_LABELS[sec] || sec;
        // Visual pulse on label
        sectionLabel.style.transition = "color 0.3s";
        sectionLabel.style.color = "#a5b4fc";
        setTimeout(() => { sectionLabel.style.color = ""; }, 700);
      }
    }
  });
}, { threshold: 0.4 });

document.querySelectorAll(".section[data-section]").forEach(el => observer.observe(el));

// ── Chat State ──
const chatHistory = [];
let isOpen = false;

const chatbot = document.getElementById("chatbot");
const launcher = document.getElementById("chat-launcher");
const badge = document.getElementById("launcher-badge");
const messagesEl = document.getElementById("chat-messages");
const input = document.getElementById("chat-input");
const sendBtn = document.getElementById("chat-send");
const toggleBtn = document.getElementById("chat-toggle");

// ── Open/Close ──
function openChat() {
  chatbot.classList.remove("hidden");
  launcher.style.display = "none";
  badge.classList.add("hidden");
  isOpen = true;
  input.focus();
}

function closeChat() {
  chatbot.classList.add("hidden");
  launcher.style.display = "flex";
  isOpen = false;
}

launcher.addEventListener("click", openChat);
toggleBtn.addEventListener("click", closeChat);

// Start closed
chatbot.classList.add("hidden");

// ── Render Message ──
function addMessage(role, text, section) {
  const wrap = document.createElement("div");
  wrap.className = `chat-msg ${role}`;

  const bubble = document.createElement("div");
  bubble.className = "msg-bubble";

  if (role === "assistant" && section) {
    const chip = document.createElement("div");
    chip.className = "section-chip";
    chip.textContent = `📍 ${SECTION_LABELS[section] || section}`;
    bubble.appendChild(chip);
    bubble.appendChild(document.createElement("br"));
  }

  bubble.appendChild(document.createTextNode(text));
  wrap.appendChild(bubble);
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return wrap;
}

function showTyping() {
  const wrap = document.createElement("div");
  wrap.className = "chat-msg assistant typing-indicator";
  wrap.innerHTML = `<div class="msg-bubble">
    <div class="dot"></div><div class="dot"></div><div class="dot"></div>
  </div>`;
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return wrap;
}

// ── Send Message ──
async function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  input.value = "";
  sendBtn.disabled = true;
  input.disabled = true;

  addMessage("user", text);
  chatHistory.push({ role: "user", content: text });

  const typing = showTyping();

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: text,
        section: currentSection,
        history: chatHistory.slice(-6)
      })
    });

    const data = await res.json();
    typing.remove();

    if (data.error) {
      addMessage("assistant", "Sorry, something went wrong. Please try again.");
    } else {
      addMessage("assistant", data.reply, data.section);
      chatHistory.push({ role: "assistant", content: data.reply });
    }
  } catch (err) {
    typing.remove();
    addMessage("assistant", "Network error — please check your connection and try again.");
  }

  sendBtn.disabled = false;
  input.disabled = false;
  input.focus();
}

sendBtn.addEventListener("click", sendMessage);
input.addEventListener("keydown", e => { if (e.key === "Enter" && !e.shiftKey) sendMessage(); });
