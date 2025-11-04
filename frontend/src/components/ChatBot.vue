<template>
  <div :class="['chatbot-page', { dark: effectiveDarkMode }]">
    <!-- Cosmic Background -->
    <div class="cosmic-background">
      <div class="star star-1"></div>
      <div class="star star-2"></div>
      <div class="star star-3"></div>
      <div class="glow-orb orb-1"></div>
    </div>

    <!-- Privacy Overlay -->
    <div class="privacy-overlay" v-if="isBlurred">
      <div class="privacy-card">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
          <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
        </svg>
        <h3>Privacy Mode Active</h3>
        <p>Your chat is protected</p>
        <button @click="unblurred = true" class="unlock-btn">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
            <path d="M7 11V7a5 5 0 0 1 9.9-1"></path>
          </svg>
          Unlock & View
        </button>
      </div>
    </div>

    <div class="container">
      <!-- Page Header -->
      <div class="page-header">
        <div class="header-content">
          <div class="header-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 8V4H8"></path>
              <rect width="16" height="12" x="4" y="8" rx="2"></rect>
              <path d="M2 14h2"></path>
              <path d="M20 14h2"></path>
              <path d="M15 13v2"></path>
              <path d="M9 13v2"></path>
            </svg>
          </div>
          <div>
            <h1>AI Assistant</h1>
            <p>Your personal productivity companion</p>
          </div>
        </div>
      </div>

      <!-- Chat Container -->
      <div :class="['chat-container', { blurred: isBlurred }]">
        <div class="chat-layout">
          <!-- Robot Mascot -->
          <div class="robot-section">
            <div class="robot-container">
              <div ref="lottieContainer" class="lottie-robot"></div>
              <div class="robot-info">
                <h3>DayPilot Assistant</h3>
                <div class="status-indicator">
                  <span class="status-dot"></span>
                  <span>Online & Ready</span>
                </div>
              </div>
            </div>

            <!-- Voice Settings -->
            <div class="voice-settings">
              <h4>Voice Settings</h4>
              <div class="setting-item">
                <label>
                  <input type="checkbox" v-model="autoPlayVoice" />
                  Auto-play voice responses
                </label>
              </div>
              <div class="setting-item">
                <label>Voice Speed</label>
                <input type="range" v-model="voiceSpeed" min="0.5" max="2" step="0.1" class="speed-slider" />
                <span class="speed-value">{{ voiceSpeed }}x</span>
              </div>
            </div>

            <!-- Quick Actions -->
            <div class="quick-actions">
              <h4>Quick Actions</h4>
              <button @click="sendQuickMessage('Show my schedule for today')" class="quick-btn">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                  <line x1="16" y1="2" x2="16" y2="6"></line>
                  <line x1="8" y1="2" x2="8" y2="6"></line>
                  <line x1="3" y1="10" x2="21" y2="10"></line>
                </svg>
                Today's Schedule
              </button>
              <button @click="sendQuickMessage('What are my habits?')" class="quick-btn">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
                </svg>
                My Habits
              </button>
              <button @click="sendQuickMessage('Give me productivity tips')" class="quick-btn">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <circle cx="12" cy="12" r="10"></circle>
                  <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path>
                  <line x1="12" y1="17" x2="12.01" y2="17"></line>
                </svg>
                Tips & Advice
              </button>
              <button @click="clearChat" class="quick-btn clear-btn">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="3 6 5 6 21 6"></polyline>
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                </svg>
                Clear Chat
              </button>
            </div>
          </div>

          <!-- Chat Window -->
          <div class="chat-section">
            <div class="chat-card">
              <div class="chat-header">
                <div class="chat-header-info">
                  <div class="avatar">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M12 8V4H8"></path>
                      <rect width="16" height="12" x="4" y="8" rx="2"></rect>
                      <path d="M2 14h2"></path>
                      <path d="M20 14h2"></path>
                      <path d="M15 13v2"></path>
                      <path d="M9 13v2"></path>
                    </svg>
                  </div>
                  <div>
                    <h4>DayPilot AI</h4>
                    <span class="online-status">Active now</span>
                  </div>
                </div>
              </div>

              <div class="chat-messages" ref="chatWindow">
                <div
                  v-for="(msg, index) in messages"
                  :key="index"
                  :class="['message-wrapper', msg.sender]"
                >
                  <div class="message-bubble">
                    <p class="message-text" v-html="formatMarkdown(msg.text)"></p>
                    <div class="message-footer">
                      <span class="message-time">{{ msg.time }}</span>
                      <button 
                        v-if="msg.sender === 'bot'" 
                        @click="speakMessage(msg.text)"
                        class="speak-btn"
                        :class="{ speaking: currentlySpeaking === index }"
                      >
                        <svg v-if="currentlySpeaking !== index" xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                          <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
                          <path d="M15.54 8.46a5 5 0 0 1 0 7.07"></path>
                        </svg>
                        <svg v-else xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                          <rect x="6" y="4" width="4" height="16"></rect>
                          <rect x="14" y="4" width="4" height="16"></rect>
                        </svg>
                      </button>
                    </div>
                  </div>
                </div>

                <!-- Typing Indicator -->
                <div v-if="isTyping" class="message-wrapper bot">
                  <div class="message-bubble typing-bubble">
                    <div class="typing-indicator">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                </div>
              </div>

              <div class="chat-input-area">
                <!-- Voice Recording Indicator -->
                <div v-if="isRecording" class="recording-indicator">
                  <div class="recording-pulse"></div>
                  <span>Recording... Tap to stop</span>
                </div>

                <div class="input-container">
                  <input
                    v-model="userInput"
                    placeholder="Type your message..."
                    @keyup.enter="sendMessage"
                    class="chat-input"
                    :disabled="isRecording"
                  />
                  <button 
                    @click="toggleRecording" 
                    :class="['voice-btn', { recording: isRecording }]"
                    :title="isRecording ? 'Stop recording' : 'Start voice input'"
                  >
                    <svg v-if="!isRecording" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"></path>
                      <path d="M19 10v2a7 7 0 0 1-14 0v-2"></path>
                      <line x1="12" y1="19" x2="12" y2="23"></line>
                      <line x1="8" y1="23" x2="16" y2="23"></line>
                    </svg>
                    <svg v-else xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="currentColor">
                      <rect x="6" y="6" width="12" height="12" rx="2"></rect>
                    </svg>
                  </button>
                  <button @click="sendMessage" class="send-btn" :disabled="!userInput.trim() || isRecording">
                    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <line x1="22" y1="2" x2="11" y2="13"></line>
                      <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
                    </svg>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import API from "@/api/api";
import lottie from "lottie-web";
import robotAnimation from "@/assets/robot-chat.json";
import { marked } from "marked";

export default {
  props: ['isDarkMode'],
  data() {
    return {
      userInput: "",
      messages: [],
      sessionId: localStorage.getItem("chatSessionId") ||
        `session_${(JSON.parse(localStorage.getItem("user") || "{}").id) || "guest"}_${Date.now()}`,
      unblurred: false,
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
      isTyping: false,
      userName: JSON.parse(localStorage.getItem("user")).full_name || "User",
      
      // Voice features
      isRecording: false,
      recognition: null,
      synthesis: null,
      autoPlayVoice: JSON.parse(localStorage.getItem("autoPlayVoice")) ?? true,
      voiceSpeed: parseFloat(localStorage.getItem("voiceSpeed")) || 1.0,
      currentlySpeaking: null,
    };
  },

  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    },

    isBlurred() {
      return JSON.parse(localStorage.getItem("privacyMode")) && !this.unblurred;
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    },

    messages: {
      handler(newMessages) {
        const user = JSON.parse(localStorage.getItem("user") || "{}");
        const userId = user.id || "guest";
        localStorage.setItem(`chatMessages_${userId}`, JSON.stringify(newMessages));
        this.scrollToBottom();
      },
      deep: true,
    },

    sessionId(newId) {
      localStorage.setItem("chatSessionId", newId);
    },

    autoPlayVoice(newVal) {
      localStorage.setItem("autoPlayVoice", JSON.stringify(newVal));
    },

    voiceSpeed(newVal) {
      localStorage.setItem("voiceSpeed", newVal);
    }
  },

  methods: {
    formatMarkdown(text) {
      return marked(text || "");
    },

    initializeChat() {
      const user = JSON.parse(localStorage.getItem("user") || "{}");
      const userId = user.id || "guest";
      const storedMessages = JSON.parse(localStorage.getItem(`chatMessages_${userId}`) || "[]");

      if (storedMessages.length > 0) {
        this.messages = storedMessages;
      } else {
        const greeting = this.getGreeting();
        const welcomeMessage = {
          text: `${greeting} I'm DayPilot, your smart productivity assistant! 🤖`,
          sender: "bot",
          time: this.getCurrentTime()
        };
        
        const introMessage = {
          text: `I can help you manage your schedule, track habits, and boost your productivity. You can type or use voice input! 🎤`,
          sender: "bot",
          time: this.getCurrentTime()
        };

        this.messages.push(welcomeMessage);
        
        setTimeout(() => {
          this.messages.push(introMessage);
        }, 1000);
      }
    },

    getGreeting() {
      const hour = new Date().getHours();
      const firstName = this.userName.split(' ')[0];
      
      if (hour < 12) {
        return `Good morning, ${firstName}! ☀️`;
      } else if (hour < 18) {
        return `Good afternoon, ${firstName}! 🌤️`;
      } else {
        return `Good evening, ${firstName}! 🌙`;
      }
    },

    getCurrentTime() {
      const now = new Date();
      return now.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      });
    },

    async sendMessage() {
      if (!this.userInput.trim()) return;

      const userMessage = {
        text: this.userInput,
        sender: "user",
        time: this.getCurrentTime()
      };

      this.messages.push(userMessage);
      const query = this.userInput;
      this.userInput = "";
      
      this.isTyping = true;

      try {
        const res = await API.post("/chatbot/", {
          message: query,
          session_id: this.sessionId,
        });

        await new Promise(resolve => setTimeout(resolve, 800));

        this.isTyping = false;

        const botMessage = {
          text: res.data.reply,
          sender: "bot",
          time: this.getCurrentTime()
        };

        this.messages.push(botMessage);
        
        if (res.data.session_id) {
          this.sessionId = res.data.session_id;
        }

        // Auto-play voice response
        if (this.autoPlayVoice) {
          await this.$nextTick();
          this.speakMessage(res.data.reply, this.messages.length - 1);
        }
      } catch (error) {
        this.isTyping = false;
        this.messages.push({
          text: "⚠️ Sorry, I couldn't process that right now. Please try again.",
          sender: "bot",
          time: this.getCurrentTime()
        });
      }
    },

    sendQuickMessage(message) {
      this.userInput = message;
      this.sendMessage();
    },

    // Voice Input Methods
    initSpeechRecognition() {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      
      if (!SpeechRecognition) {
        console.warn("Speech recognition not supported");
        return false;
      }

      this.recognition = new SpeechRecognition();
      this.recognition.continuous = false;
      this.recognition.interimResults = false;
      this.recognition.lang = 'en-US';

      this.recognition.onresult = (event) => {
        const transcript = event.results[0][0].transcript;
        this.userInput = transcript;
        this.isRecording = false;
        
        // Auto-send after voice input
        setTimeout(() => {
          this.sendMessage();
        }, 500);
      };

      this.recognition.onerror = (event) => {
        console.error("Speech recognition error:", event.error);
        this.isRecording = false;
        
        if (event.error === 'no-speech') {
          alert("No speech detected. Please try again.");
        } else if (event.error === 'not-allowed') {
          alert("Microphone access denied. Please enable it in your browser settings.");
        }
      };

      this.recognition.onend = () => {
        this.isRecording = false;
      };

      return true;
    },

    toggleRecording() {
      if (!this.recognition) {
        const initialized = this.initSpeechRecognition();
        if (!initialized) {
          alert("Speech recognition is not supported in your browser. Please use Chrome, Edge, or Safari.");
          return;
        }
      }

      if (this.isRecording) {
        this.recognition.stop();
        this.isRecording = false;
      } else {
        try {
          this.recognition.start();
          this.isRecording = true;
        } catch (error) {
          console.error("Failed to start recording:", error);
          this.isRecording = false;
        }
      }
    },

    // Voice Output Methods
    initSpeechSynthesis() {
      if ('speechSynthesis' in window) {
        this.synthesis = window.speechSynthesis;
        return true;
      }
      console.warn("Speech synthesis not supported");
      return false;
    },

    speakMessage(text, messageIndex = null) {
  if (!this.synthesis) {
    const initialized = this.initSpeechSynthesis();
    if (!initialized) {
      alert("Text-to-speech is not supported in your browser.");
      return;
    }
  }

  // Stop current speech if speaking
  if (this.synthesis.speaking) {
    this.synthesis.cancel();
    if (this.currentlySpeaking === messageIndex) {
      this.currentlySpeaking = null;
      return;
    }
  }

  // Remove markdown, HTML, and emojis from text
  const cleanText = text
    .replace(/[*_~`#]/g, '')                                // remove markdown symbols
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')                 // remove markdown links
    .replace(/!\[([^\]]*)\]\([^)]+\)/g, '')                  // remove images
    .replace(/<[^>]+>/g, '')                                 // remove HTML tags
    .replace(
      /([\u2700-\u27BF]|[\uE000-\uF8FF]|\uD83C[\uDC00-\uDFFF]|\uD83D[\uDC00-\uDFFF]|\uD83E[\uDD00-\uDDFF])/g,
      ''
    )                                                        // remove emojis
    .trim();

  const utterance = new SpeechSynthesisUtterance(cleanText);
  utterance.rate = this.voiceSpeed;
  utterance.pitch = 1.0;
  utterance.volume = 1.0;

  // Try to use a more natural voice
  const voices = this.synthesis.getVoices();
  const preferredVoice = voices.find(
    voice =>
      voice.lang.startsWith('en') &&
      (voice.name.includes('Google') || voice.name.includes('Natural'))
  ) || voices.find(voice => voice.lang.startsWith('en'));

  if (preferredVoice) {
    utterance.voice = preferredVoice;
  }

  utterance.onstart = () => {
    this.currentlySpeaking = messageIndex;
  };

  utterance.onend = () => {
    this.currentlySpeaking = null;
  };

  utterance.onerror = () => {
    this.currentlySpeaking = null;
  };

  this.synthesis.speak(utterance);
},


    initLottie() {
      if (this.$refs.lottieContainer) {
        this.robotAnimInstance = lottie.loadAnimation({
          container: this.$refs.lottieContainer,
          renderer: "svg",
          loop: true,
          autoplay: true,
          animationData: robotAnimation,
        });
      }
    },

    clearChat() {
      if (confirm("Clear all chat history?")) {
        this.messages = [];
        const user = JSON.parse(localStorage.getItem("user") || "{}");
        const userId = user.id || "guest";
        localStorage.removeItem(`chatMessages_${userId}`);
        localStorage.removeItem("chatSessionId");
        this.sessionId = null;
        this.initializeChat();
      }
    },

    scrollToBottom() {
      this.$nextTick(() => {
        const container = this.$refs.chatWindow;
        if (container) {
          container.scrollTop = container.scrollHeight;
        }
      });
    },

    handleStorageChange(e) {
      if (e.key === 'darkMode') {
        this.localDarkMode = JSON.parse(e.newValue);
      }
    },

    handleDarkModeChange(e) {
      this.localDarkMode = e.detail;
    },
  },

  mounted() {
    this.initializeChat();
    this.scrollToBottom();
    this.initLottie();
    this.initSpeechRecognition();
    this.initSpeechSynthesis();
    
    window.addEventListener('storage', this.handleStorageChange);
    window.addEventListener('darkModeChanged', this.handleDarkModeChange);
    
    const storedDarkMode = localStorage.getItem("darkMode");
    if (storedDarkMode !== null) {
      this.localDarkMode = JSON.parse(storedDarkMode);
    }
  },

  beforeUnmount() {
    window.removeEventListener('storage', this.handleStorageChange);
    window.removeEventListener('darkModeChanged', this.handleDarkModeChange);
    if (this.robotAnimInstance) this.robotAnimInstance.destroy();
    if (this.recognition) this.recognition.stop();
    if (this.synthesis && this.synthesis.speaking) this.synthesis.cancel();
  },
};
</script>

<style scoped>
.lottie-robot {
  width: 180px;
  height: 180px;
  margin: 0 auto 24px;
  animation: float-robot 3s ease-in-out infinite;
}

@keyframes float-robot {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.chatbot-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #e8f1f8 100%);
  padding: 32px 24px;
  position: relative;
  overflow: hidden;
}

.dark {
  background: linear-gradient(135deg, #0a0e1a 0%, #161d2f 100%);
}

/* Cosmic Background */
.cosmic-background {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 0;
}

.star {
  position: absolute;
  width: 2px;
  height: 2px;
  background: #60a5fa;
  border-radius: 50%;
  animation: twinkle 3s ease-in-out infinite;
  box-shadow: 0 0 4px #60a5fa;
}

.star-1 { top: 15%; left: 20%; animation-delay: 0s; }
.star-2 { top: 40%; right: 30%; animation-delay: 1s; }
.star-3 { bottom: 30%; left: 40%; animation-delay: 2s; }

@keyframes twinkle {
  0%, 100% { opacity: 0.3; transform: scale(1); }
  50% { opacity: 1; transform: scale(1.5); }
}

.glow-orb {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  opacity: 0.15;
  animation: float-orb 20s ease-in-out infinite;
}

.orb-1 {
  width: 400px;
  height: 400px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  top: -100px;
  right: -100px;
}

.dark .orb-1 {
  background: linear-gradient(135deg, #1e40af, #6366f1);
  opacity: 0.2;
}

@keyframes float-orb {
  0%, 100% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(30px, -30px) scale(1.1); }
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

.page-header {
  margin-bottom: 32px;
  animation: slideDown 0.6s ease;
}

@keyframes slideDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.header-content {
  display: flex;
  align-items: center;
  gap: 16px;
}

.header-icon {
  width: 60px;
  height: 60px;
  border-radius: 16px;
  background: rgba(59, 130, 246, 0.1);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(59, 130, 246, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #3b82f6;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.15);
}

.dark .header-icon {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.page-header h1 {
  font-size: 2rem;
  font-weight: 700;
  margin: 0;
  background: linear-gradient(135deg, #1a202c 0%, #3b82f6 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.dark .page-header h1 {
  background: linear-gradient(135deg, #e4e6eb 0%, #60a5fa 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.page-header p {
  color: #6b7280;
  margin: 4px 0 0 0;
  font-size: 0.9375rem;
}

.dark .page-header p {
  color: #9ca3af;
}

.privacy-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(10px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.privacy-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  padding: 40px;
  text-align: center;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  animation: scaleIn 0.4s ease;
  max-width: 400px;
}

.dark .privacy-card {
  background: rgba(26, 31, 46, 0.95);
}

@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.privacy-card svg {
  color: #3b82f6;
  margin-bottom: 20px;
}

.dark .privacy-card svg {
  color: #60a5fa;
}

.privacy-card h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin: 0 0 8px 0;
  color: #1a202c;
}

.dark .privacy-card h3 {
  color: #e4e6eb;
}

.privacy-card p {
  color: #6b7280;
  margin: 0 0 24px 0;
}

.dark .privacy-card p {
  color: #9ca3af;
}

.unlock-btn {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  border: none;
  padding: 12px 32px;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.unlock-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4);
}

.blurred {
  filter: blur(12px);
  pointer-events: none;
  user-select: none;
}

.chat-container {
  animation: fadeInUp 0.8s ease;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.chat-layout {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: 24px;
}

.robot-section {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.robot-container {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 32px;
  text-align: center;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
}

.dark .robot-container {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.robot-info h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0 0 8px 0;
  color: #1a202c;
}

.dark .robot-info h3 {
  color: #e4e6eb;
}

.status-indicator {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  font-size: 0.875rem;
  color: #6b7280;
}

.dark .status-indicator {
  color: #9ca3af;
}

.status-dot {
  width: 8px;
  height: 8px;
  background: #10b981;
  border-radius: 50%;
  animation: pulse-dot 2s ease-in-out infinite;
}

@keyframes pulse-dot {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

/* Voice Settings */
.voice-settings {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 20px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
}

.dark .voice-settings {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.voice-settings h4 {
  font-size: 0.875rem;
  font-weight: 600;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin: 0 0 12px 0;
}

.dark .voice-settings h4 {
  color: #9ca3af;
}

.setting-item {
  margin-bottom: 12px;
}

.setting-item:last-child {
  margin-bottom: 0;
}

.setting-item label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.875rem;
  color: #374151;
  cursor: pointer;
}

.dark .setting-item label {
  color: #d1d5db;
}

.setting-item input[type="checkbox"] {
  width: 16px;
  height: 16px;
  cursor: pointer;
  accent-color: #3b82f6;
}

.speed-slider {
  width: 100%;
  margin: 8px 0;
  accent-color: #3b82f6;
}

.speed-value {
  font-size: 0.875rem;
  color: #3b82f6;
  font-weight: 600;
}

.dark .speed-value {
  color: #60a5fa;
}

.quick-actions {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 20px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
}

.dark .quick-actions {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.quick-actions h4 {
  font-size: 0.875rem;
  font-weight: 600;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin: 0 0 12px 0;
}

.dark .quick-actions h4 {
  color: #9ca3af;
}

.quick-btn {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  background: rgba(59, 130, 246, 0.05);
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 12px;
  color: #3b82f6;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-bottom: 8px;
  text-align: left;
}

.quick-btn:last-child {
  margin-bottom: 0;
}

.quick-btn:hover {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  transform: translateX(4px);
}

.dark .quick-btn {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.dark .quick-btn:hover {
  background: rgba(59, 130, 246, 0.15);
}

.clear-btn {
  background: rgba(239, 68, 68, 0.05);
  border-color: rgba(239, 68, 68, 0.2);
  color: #dc2626;
  margin-top: 12px;
}

.clear-btn:hover {
  background: rgba(239, 68, 68, 0.1);
  border-color: rgba(239, 68, 68, 0.3);
}

.dark .clear-btn {
  background: rgba(239, 68, 68, 0.1);
  border-color: rgba(239, 68, 68, 0.3);
  color: #f87171;
}

.chat-section {
  display: flex;
  flex-direction: column;
}

.chat-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  height: 700px;
}

.dark .chat-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.chat-header {
  padding: 20px 24px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
  background: rgba(59, 130, 246, 0.03);
}

.dark .chat-header {
  border-color: rgba(59, 130, 246, 0.2);
  background: rgba(59, 130, 246, 0.05);
}

.chat-header-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.avatar {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
}

.chat-header-info h4 {
  font-size: 1rem;
  font-weight: 600;
  margin: 0 0 2px 0;
  color: #1a202c;
}

.dark .chat-header-info h4 {
  color: #e4e6eb;
}

.online-status {
  font-size: 0.75rem;
  color: #10b981;
  display: flex;
  align-items: center;
  gap: 4px;
}

.online-status::before {
  content: '';
  width: 6px;
  height: 6px;
  background: #10b981;
  border-radius: 50%;
  display: inline-block;
}

.chat-messages {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.chat-messages::-webkit-scrollbar {
  width: 6px;
}

.chat-messages::-webkit-scrollbar-track {
  background: transparent;
}

.chat-messages::-webkit-scrollbar-thumb {
  background: rgba(59, 130, 246, 0.3);
  border-radius: 3px;
}

.chat-messages::-webkit-scrollbar-thumb:hover {
  background: rgba(59, 130, 246, 0.5);
}

.message-wrapper {
  display: flex;
  gap: 8px;
  animation: slideInMessage 0.3s ease;
}

@keyframes slideInMessage {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.message-wrapper.user {
  justify-content: flex-end;
}

.message-bubble {
  max-width: 70%;
  padding: 12px 16px;
  border-radius: 16px;
  position: relative;
}

.message-wrapper.bot .message-bubble {
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 16px 16px 16px 4px;
}

.dark .message-wrapper.bot .message-bubble {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

.message-wrapper.user .message-bubble {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  border-radius: 16px 16px 4px 16px;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.message-text {
  margin: 0 0 6px 0;
  font-size: 0.9375rem;
  line-height: 1.5;
  color: #1a202c;
}

.dark .message-text {
  color: #e4e6eb;
}

.message-wrapper.user .message-text {
  color: white;
}

.message-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.message-time {
  font-size: 0.6875rem;
  opacity: 0.7;
  color: #6b7280;
}

.dark .message-time {
  color: #9ca3af;
}

.message-wrapper.user .message-time {
  color: rgba(255, 255, 255, 0.8);
}

.speak-btn {
  background: transparent;
  border: none;
  padding: 4px;
  cursor: pointer;
  color: #6b7280;
  transition: all 0.2s ease;
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.speak-btn:hover {
  color: #3b82f6;
  background: rgba(59, 130, 246, 0.1);
}

.dark .speak-btn {
  color: #9ca3af;
}

.dark .speak-btn:hover {
  color: #60a5fa;
  background: rgba(59, 130, 246, 0.15);
}

.speak-btn.speaking {
  color: #3b82f6;
  animation: pulse-speak 1.5s ease-in-out infinite;
}

.dark .speak-btn.speaking {
  color: #60a5fa;
}

@keyframes pulse-speak {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.6; }
}

.typing-bubble {
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 16px 20px;
}

.dark .typing-bubble {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

.typing-indicator {
  display: flex;
  gap: 4px;
  align-items: center;
}

.typing-indicator span {
  width: 8px;
  height: 8px;
  background: #3b82f6;
  border-radius: 50%;
  animation: typing 1.4s infinite;
}

.dark .typing-indicator span {
  background: #60a5fa;
}

.typing-indicator span:nth-child(1) {
  animation-delay: 0s;
}

.typing-indicator span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing-indicator span:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes typing {
  0%, 60%, 100% {
    transform: translateY(0);
    opacity: 0.7;
  }
  30% {
    transform: translateY(-10px);
    opacity: 1;
  }
}

/* Recording Indicator */
.recording-indicator {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 20px;
  background: rgba(239, 68, 68, 0.1);
  border: 1px solid rgba(239, 68, 68, 0.3);
  border-radius: 12px;
  margin-bottom: 12px;
  animation: slideInUp 0.3s ease;
}

@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.recording-pulse {
  width: 12px;
  height: 12px;
  background: #ef4444;
  border-radius: 50%;
  animation: pulse-record 1s ease-in-out infinite;
}

@keyframes pulse-record {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.3);
    opacity: 0.7;
  }
}

.recording-indicator span {
  font-size: 0.875rem;
  color: #dc2626;
  font-weight: 500;
}

.dark .recording-indicator span {
  color: #f87171;
}

.chat-input-area {
  padding: 20px 24px;
  border-top: 1px solid rgba(59, 130, 246, 0.1);
  background: rgba(59, 130, 246, 0.03);
}

.dark .chat-input-area {
  border-color: rgba(59, 130, 246, 0.2);
  background: rgba(59, 130, 246, 0.05);
}

.input-container {
  display: flex;
  gap: 12px;
  align-items: center;
}

.chat-input {
  flex: 1;
  padding: 12px 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 12px;
  font-size: 0.9375rem;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  transition: all 0.3s ease;
}

.chat-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.chat-input:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.dark .chat-input {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.voice-btn {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.2);
  color: #3b82f6;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.voice-btn:hover {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  transform: translateY(-2px);
}

.voice-btn.recording {
  background: linear-gradient(135deg, #ef4444, #dc2626);
  border-color: transparent;
  color: white;
  animation: pulse-record-btn 1.5s ease-in-out infinite;
}

@keyframes pulse-record-btn {
  0%, 100% {
    box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
  }
  50% {
    box-shadow: 0 0 0 10px rgba(239, 68, 68, 0);
  }
}

.dark .voice-btn {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.send-btn {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  border: none;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.send-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

.send-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Responsive */
@media (max-width: 1024px) {
  .chat-layout {
    grid-template-columns: 1fr;
  }

  .robot-section {
    order: 2;
  }

  .chat-section {
    order: 1;
  }

  .robot-container {
    display: flex;
    align-items: center;
    gap: 24px;
    text-align: left;
  }

  .lottie-robot {
    width: 120px;
    height: 120px;
    margin: 0;
  }

  .voice-settings, .quick-actions {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }

  .voice-settings h4, .quick-actions h4 {
    grid-column: 1 / -1;
  }

  .setting-item {
    grid-column: 1 / -1;
  }

  .clear-btn {
    grid-column: 1 / -1;
  }
}

@media (max-width: 768px) {
  .chatbot-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .chat-card {
    height: 600px;
  }

  .message-bubble {
    max-width: 85%;
  }

  .robot-container {
    flex-direction: column;
    text-align: center;
  }

  .voice-settings, .quick-actions {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .chat-card {
    height: 500px;
  }

  .chat-messages {
    padding: 16px;
  }

  .chat-input-area {
    padding: 16px;
  }

  .message-bubble {
    max-width: 90%;
  }

  .lottie-robot {
    width: 100px;
    height: 100px;
  }

  .voice-btn, .send-btn {
    width: 44px;
    height: 44px;
  }
}
</style>