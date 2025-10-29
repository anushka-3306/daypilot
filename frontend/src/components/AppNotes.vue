<template>
  <div class="privacy-overlay" v-if="isBlurred">
  <button @click="unblurred = true">🔓 Show Content</button>
</div>
  <div :class="{ blurred: isBlurred }" class="widget notes">
    <h3>📝 Quick Notes</h3>
    <textarea 
      v-model="note" 
      placeholder="Write something..." 
      @focus="focused = true" 
      @blur="focused = false"
      :class="{ focused: focused }"
    ></textarea>
    <button @click="saveNote" class="save-btn">💾 Save Note</button>
    <transition name="fade">
      <p class="saved-msg" v-if="noteSaved">✅ Saved!</p>
    </transition>
  </div>
</template>

<script>
export default {
  computed: {
  isBlurred() {
    return JSON.parse(localStorage.getItem("privacyMode")) && !this.unblurred;
  }
},
  data() {
    return {
      note: localStorage.getItem("note") || "",
      noteSaved: false,
      focused: false,
      unblurred: false,
    };
  },
  methods: {
    saveNote() {
      localStorage.setItem("note", this.note);
      this.noteSaved = true;
      setTimeout(() => (this.noteSaved = false), 1500);
    }
  }
};
</script>

<style scoped>
/* Notes Widget */
.notes {
  background: linear-gradient(135deg, #f0f4ff, #dbe4ff);
  border-radius: 20px;
  padding: 25px;
  max-width: 600px;
  box-shadow: 0 12px 28px rgba(0,0,0,0.08);
  transition: all 0.3s ease;
  position: relative;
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

.dark .notes {
  background: linear-gradient(135deg, #1e1e1e, #2c2c2c);
  box-shadow: 0 12px 28px rgba(0,0,0,0.3);
}

.notes h3 {
  font-size: 1.5rem;
  margin-bottom: 15px;
  font-weight: 600;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* Textarea */
.notes textarea {
  width: 100%;
  min-height: 140px;
  padding: 15px;
  border-radius: 15px;
  border: 1px solid rgba(99, 102, 241, 0.4);
  background: rgba(255,255,255,0.9);
  font-family: inherit;
  font-size: 1rem;
  resize: vertical;
  transition: all 0.3s ease;
  outline: none;
}

.notes textarea.focused {
  transform: scale(1.02);
  border-color: #6366f1;
  box-shadow: 0 6px 18px rgba(99,102,241,0.2);
}

.dark .notes textarea {
  background: rgba(0,0,0,0.1);
  color: #eee;
  border-color: rgba(255,255,255,0.2);
}

/* Save Button */
.save-btn {
  margin-top: 12px;
  padding: 10px 18px;
  border-radius: 12px;
  border: none;
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: white;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.25s ease;
}

.save-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(99,102,241,0.4);
}

/* Saved message animation */
.saved-msg {
  margin-top: 10px;
  font-weight: 500;
  color: #10b981;
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.5s;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}
</style>
