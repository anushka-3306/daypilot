<template>
  <div class="privacy-overlay" v-if="isBlurred">
  <button @click="unblurred = true">🔓 Show Content</button>
</div>
  <div class="chatbot" :class="{ blurred: isBlurred }">
    <h3>💬 AI Chatbot Assistant</h3>
    <div class="chat-window" ref="chatWindow">
      <div
        v-for="(msg, index) in messages"
        :key="index"
        class="message"
        :class="msg.sender"
      >
        <p>{{ msg.text }}</p>
      </div>
    </div>

    <div class="input-area">
      <input
        v-model="userInput"
        placeholder="Type your message..."
        @keyup.enter="sendMessage"
      />
      <button @click="sendMessage">Send</button>
    </div>
  </div>
</template>

<script>
import API from "@/api/api";

export default {
  computed: {
  isBlurred() {
    return JSON.parse(localStorage.getItem("privacyMode")) && !this.unblurred;
  }
},
  data() {
    return {
      userInput: "",
      messages: JSON.parse(localStorage.getItem("chatMessages")) || [],
      sessionId: localStorage.getItem("chatSessionId") || null,
      unblurred: false,
    };
  },
  mounted() {
    // Show starter message only if messages are empty
    if (this.messages.length === 0) {
      const starter = {
        text: "Hi, I am DayPilot, your smart academic assistant! 💡 Ask me anything about your schedule or tasks.",
        sender: "bot",
      };
      this.messages.push(starter);
    }
    this.scrollToBottom();
  },
  watch: {
    messages: {
      handler(newMessages) {
        localStorage.setItem("chatMessages", JSON.stringify(newMessages));
        this.scrollToBottom();
      },
      deep: true,
    },
    sessionId(newId) {
      localStorage.setItem("chatSessionId", newId);
    },
  },
  methods: {
    async sendMessage() {
      if (!this.userInput.trim()) return;

      // Display user message
      this.messages.push({ text: this.userInput, sender: "user" });
      const query = this.userInput;
      this.userInput = "";

      try {
        const res = await API.post("/chatbot/", {
          message: query,
          session_id: this.sessionId, // optional for Redis session
        });

        // Backend should now return: { reply: "...", session_id: "..." }
        this.messages.push({ text: res.data.reply.reply, sender: "bot" });
        if (res.data.session_id) this.sessionId = res.data.session_id.session_id;
      } catch (error) {
        this.messages.push({
          text: "⚠️ Sorry, I couldn't process that right now.",
          sender: "bot",
        });
      }
    },
    clearChat() {
      this.messages = [];
      localStorage.removeItem("chatMessages");
      localStorage.removeItem("chatSessionId");
      this.sessionId = null;
    },
    scrollToBottom() {
      this.$nextTick(() => {
        const container = this.$refs.chatWindow;
        if (container) container.scrollTop = container.scrollHeight;
      });
    },
  },
};
</script>

<style scoped>
.chatbot {
  width: 400px;
  margin: auto;
  background: #f9f9f9;
  border-radius: 12px;
  padding: 15px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.chat-window {
  height: 350px;
  overflow-y: auto;
  background: #fff;
  padding: 10px;
  border-radius: 8px;
  display: flex;
  flex-direction: column;
}

.message {
  margin: 8px 0;
  max-width: 80%;
  word-wrap: break-word;
  padding: 8px 12px;
  border-radius: 12px;
}

.message.user {
  background: #d1e7ff;
  align-self: flex-end;
  text-align: right;
}

.message.bot {
  background: #e2e2e2;
  align-self: flex-start;
}

.input-area {
  display: flex;
  margin-top: 10px;
}

input {
  flex: 1;
  padding: 8px;
  border-radius: 8px;
  border: 1px solid #ccc;
}

button {
  margin-left: 6px;
  background: #007bff;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 8px 12px;
  cursor: pointer;
}
.blurred {
  filter: blur(8px);
  pointer-events: none; /* prevents interaction while blurred */
  user-select: none;
}

.privacy-overlay {
  position: absolute;
  top: 10px;
  right: 10px;
  z-index: 10;
}

.privacy-overlay button {
  padding: 6px 12px;
  background: #6366f1;
  color: #fff;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}
</style>
