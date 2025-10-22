<template>
  <div class="chatbot">
    <h3>💬 AI Chatbot Assistant</h3>
    <div class="chat-window">
      <div v-for="(msg, index) in messages" :key="index" class="message" :class="msg.sender">
        <p>{{ msg.text }}</p>
      </div>
    </div>

    <div class="input-area">
      <input v-model="userInput" placeholder="Type your message..." @keyup.enter="sendMessage" />
      <button @click="sendMessage">Send</button>
    </div>
  </div>
</template>

<script>
import API from '@/api/api';

export default {
  data() {
    return {
      userInput: "",
      messages: [],
      userId: localStorage.getItem("user_id") || 1, // adjust as per your auth system
    };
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
        });

        this.messages.push({ text: res.data.reply, sender: "bot" });
      } catch (error) {
        this.messages.push({
          text: "⚠️ Sorry, I couldn't process that right now.",
          sender: "bot",
        });
      }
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
</style>
