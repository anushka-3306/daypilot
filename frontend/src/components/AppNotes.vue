<template>
  <div :class="['notes-page', { dark: effectiveDarkMode }]">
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
        <p>Your notes are protected</p>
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
              <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
              <polyline points="14 2 14 8 20 8"></polyline>
              <line x1="16" y1="13" x2="8" y2="13"></line>
              <line x1="16" y1="17" x2="8" y2="17"></line>
              <line x1="10" y1="9" x2="8" y2="9"></line>
            </svg>
          </div>
          <div>
            <h1>Quick Notes</h1>
            <p>Capture your thoughts and ideas instantly</p>
          </div>
        </div>
      </div>

      <!-- Notes Content -->
      <div :class="['notes-container', { blurred: isBlurred }]">
        <div class="notes-layout">
          <!-- Main Notes Area -->
          <div class="notes-main">
            <!-- Tabs -->
            <div class="notes-tabs">
              <button
                v-for="(tab, index) in tabs"
                :key="index"
                :class="['tab-btn', { active: activeTab === index }]"
                @click="switchTab(index)"
              >
                <span class="tab-icon" v-html="tab.icon"></span>
                <span>{{ tab.name }}</span>
                <span class="tab-badge" v-if="tab.notes.length > 0">{{ tab.notes.length }}</span>
              </button>
              <button class="tab-btn add-tab" @click="showNewTab = true">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <line x1="12" y1="5" x2="12" y2="19"></line>
                  <line x1="5" y1="12" x2="19" y2="12"></line>
                </svg>
              </button>
            </div>

            <!-- Editor Card -->
            <div class="editor-card">
              <div class="editor-header">
                <input
                  v-model="currentNoteTitle"
                  placeholder="Note title..."
                  class="note-title-input"
                  @input="autoSave"
                />
                <div class="editor-actions">
                  <button @click="formatText('bold')" class="format-btn" title="Bold">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M6 4h8a4 4 0 0 1 4 4 4 4 0 0 1-4 4H6z"></path>
                      <path d="M6 12h9a4 4 0 0 1 4 4 4 4 0 0 1-4 4H6z"></path>
                    </svg>
                  </button>
                  <button @click="formatText('italic')" class="format-btn" title="Italic">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <line x1="19" y1="4" x2="10" y2="4"></line>
                      <line x1="14" y1="20" x2="5" y2="20"></line>
                      <line x1="15" y1="4" x2="9" y2="20"></line>
                    </svg>
                  </button>
                  <span class="divider"></span>
                  <button @click="insertBullet" class="format-btn" title="Bullet List">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <line x1="8" y1="6" x2="21" y2="6"></line>
                      <line x1="8" y1="12" x2="21" y2="12"></line>
                      <line x1="8" y1="18" x2="21" y2="18"></line>
                      <line x1="3" y1="6" x2="3.01" y2="6"></line>
                      <line x1="3" y1="12" x2="3.01" y2="12"></line>
                      <line x1="3" y1="18" x2="3.01" y2="18"></line>
                    </svg>
                  </button>
                </div>
              </div>

              <textarea
                ref="noteTextarea"
                v-model="currentNoteContent"
                placeholder="Start typing your note..."
                class="note-editor"
                @input="autoSave"
              ></textarea>

              <div class="editor-footer">
                <div class="word-count">
                  <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
                  </svg>
                  <span>{{ wordCount }} words • {{ charCount }} characters</span>
                </div>
                <div class="save-status">
                  <transition name="fade">
                    <span v-if="saveStatus === 'saving'" class="status saving">
                      <div class="mini-spinner"></div>
                      Saving...
                    </span>
                    <span v-else-if="saveStatus === 'saved'" class="status saved">
                      <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <polyline points="20 6 9 17 4 12"></polyline>
                      </svg>
                      Saved
                    </span>
                  </transition>
                  <span class="last-saved">{{ lastSaved }}</span>
                </div>
              </div>
            </div>

            <!-- Quick Actions -->
            <div class="quick-actions-bar">
              <button @click="saveNote" class="action-btn primary">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path>
                  <polyline points="17 21 17 13 7 13 7 21"></polyline>
                  <polyline points="7 3 7 8 15 8"></polyline>
                </svg>
                Save Note
              </button>
              <button @click="createNewNote" class="action-btn">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
                  <polyline points="14 2 14 8 20 8"></polyline>
                  <line x1="12" y1="18" x2="12" y2="12"></line>
                  <line x1="9" y1="15" x2="15" y2="15"></line>
                </svg>
                New Note
              </button>
              <button @click="clearNote" class="action-btn danger">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="3 6 5 6 21 6"></polyline>
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                </svg>
                Clear
              </button>
            </div>
          </div>

          <!-- Sidebar -->
          <div class="notes-sidebar">
            <!-- Search -->
            <div class="search-box">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="11" cy="11" r="8"></circle>
                <path d="m21 21-4.35-4.35"></path>
              </svg>
              <input v-model="searchQuery" placeholder="Search notes..." />
            </div>

            <!-- Notes List -->
            <div class="notes-list">
              <div class="list-header">
                <h4>Recent Notes</h4>
                <span class="notes-count">{{ filteredNotes.length }}</span>
              </div>

              <div v-if="filteredNotes.length === 0" class="empty-notes">
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
                </svg>
                <p>No notes yet</p>
              </div>

              <div
                v-for="(note, index) in filteredNotes"
                :key="index"
                :class="['note-item', { active: selectedNoteIndex === index }]"
                @click="selectNote(index)"
              >
                <div class="note-item-header">
                  <h5>{{ note.title || 'Untitled Note' }}</h5>
                  <button @click.stop="deleteNote(index)" class="delete-btn">
                    <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <line x1="18" y1="6" x2="6" y2="18"></line>
                      <line x1="6" y1="6" x2="18" y2="18"></line>
                    </svg>
                  </button>
                </div>
                <p class="note-preview">{{ getPreview(note.content) }}</p>
                <span class="note-date">{{ formatDate(note.date) }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: ['isDarkMode'],
  data() {
    return {
      tabs: [
        {
          name: 'Personal',
          icon: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>',
          notes: []
        },
        {
          name: 'Work',
          icon: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg>',
          notes: []
        },
        {
          name: 'Ideas',
          icon: '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20m0-20a5.75 5.75 0 1 1 0 11.5A5.75 5.75 0 0 1 12 2z"></path></svg>',
          notes: []
        }
      ],
      activeTab: 0,
      currentNoteTitle: '',
      currentNoteContent: '',
      selectedNoteIndex: -1,
      searchQuery: '',
      saveStatus: '',
      lastSaved: '',
      unblurred: false,
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
      autoSaveTimeout: null,
      showNewTab: false,
    };
  },

  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    },

    isBlurred() {
      return JSON.parse(localStorage.getItem("privacyMode")) && !this.unblurred;
    },

    wordCount() {
      if (!this.currentNoteContent) return 0;
      return this.currentNoteContent.trim().split(/\s+/).filter(word => word.length > 0).length;
    },

    charCount() {
      return this.currentNoteContent.length;
    },

    filteredNotes() {
      const notes = this.tabs[this.activeTab].notes;
      if (!this.searchQuery) return notes;
      
      const query = this.searchQuery.toLowerCase();
      return notes.filter(note =>
        note.title.toLowerCase().includes(query) ||
        note.content.toLowerCase().includes(query)
      );
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    }
  },

  methods: {
    loadNotes() {
      const savedTabs = localStorage.getItem('noteTabs');
      if (savedTabs) {
        this.tabs = JSON.parse(savedTabs);
      }
    },

    saveNotes() {
      localStorage.setItem('noteTabs', JSON.stringify(this.tabs));
    },

    switchTab(index) {
      if (this.currentNoteContent.trim() || this.currentNoteTitle.trim()) {
        this.saveNote();
      }
      this.activeTab = index;
      this.selectedNoteIndex = -1;
      this.currentNoteTitle = '';
      this.currentNoteContent = '';
    },

    saveNote() {
      if (!this.currentNoteContent.trim() && !this.currentNoteTitle.trim()) return;

      const note = {
        title: this.currentNoteTitle || 'Untitled Note',
        content: this.currentNoteContent,
        date: new Date().toISOString()
      };

      if (this.selectedNoteIndex >= 0) {
        this.tabs[this.activeTab].notes.splice(this.selectedNoteIndex, 1, note);
      } else {
        this.tabs[this.activeTab].notes.unshift(note);
      }

      this.saveNotes();
      this.saveStatus = 'saved';
      this.updateLastSaved();
      
      setTimeout(() => {
        this.saveStatus = '';
      }, 2000);
    },

    autoSave() {
      clearTimeout(this.autoSaveTimeout);
      this.saveStatus = 'saving';
      
      this.autoSaveTimeout = setTimeout(() => {
        this.saveNote();
      }, 1000);
    },

    createNewNote() {
      if (this.currentNoteContent.trim() || this.currentNoteTitle.trim()) {
        this.saveNote();
      }
      this.selectedNoteIndex = -1;
      this.currentNoteTitle = '';
      this.currentNoteContent = '';
      this.$refs.noteTextarea.focus();
    },

    selectNote(index) {
      const note = this.filteredNotes[index];
      this.selectedNoteIndex = index;
      this.currentNoteTitle = note.title;
      this.currentNoteContent = note.content;
    },

    deleteNote(index) {
      if (confirm('Delete this note?')) {
        this.tabs[this.activeTab].notes.splice(index, 1);
        this.saveNotes();
        
        if (this.selectedNoteIndex === index) {
          this.currentNoteTitle = '';
          this.currentNoteContent = '';
          this.selectedNoteIndex = -1;
        }
      }
    },

    clearNote() {
      if (confirm('Clear current note?')) {
        this.currentNoteTitle = '';
        this.currentNoteContent = '';
        this.selectedNoteIndex = -1;
      }
    },

    formatText(format) {
      const textarea = this.$refs.noteTextarea;
      const start = textarea.selectionStart;
      const end = textarea.selectionEnd;
      const selectedText = this.currentNoteContent.substring(start, end);

      if (!selectedText) return;

      let formattedText = selectedText;
      if (format === 'bold') {
        formattedText = `**${selectedText}**`;
      } else if (format === 'italic') {
        formattedText = `*${selectedText}*`;
      }

      this.currentNoteContent =
        this.currentNoteContent.substring(0, start) +
        formattedText +
        this.currentNoteContent.substring(end);

      this.$nextTick(() => {
        textarea.focus();
        textarea.setSelectionRange(start, start + formattedText.length);
      });

      this.autoSave();
    },

    insertBullet() {
      const textarea = this.$refs.noteTextarea;
      const start = textarea.selectionStart;
      const bullet = '\n• ';
      
      this.currentNoteContent =
        this.currentNoteContent.substring(0, start) +
        bullet +
        this.currentNoteContent.substring(start);

      this.$nextTick(() => {
        textarea.focus();
        textarea.setSelectionRange(start + bullet.length, start + bullet.length);
      });

      this.autoSave();
    },

    getPreview(content) {
      if (!content) return 'No content';
      return content.substring(0, 80) + (content.length > 80 ? '...' : '');
    },

    formatDate(dateString) {
      const date = new Date(dateString);
      const now = new Date();
      const diffTime = Math.abs(now - date);
      const diffHours = Math.floor(diffTime / (1000 * 60 * 60));
      const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24));

      if (diffHours < 1) return 'Just now';
      if (diffHours < 24) return `${diffHours}h ago`;
      if (diffDays < 7) return `${diffDays}d ago`;
      
      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    },

    updateLastSaved() {
      const now = new Date();
      this.lastSaved = now.toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit'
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
    this.loadNotes();

    window.addEventListener('storage', this.handleStorageChange);
    window.addEventListener('darkModeChanged', this.handleDarkModeChange);
    
    const storedDarkMode = localStorage.getItem("darkMode");
    if (storedDarkMode !== null) {
      this.localDarkMode = JSON.parse(storedDarkMode);
    }
  },

  beforeUnmount() {
    if (this.currentNoteContent.trim() || this.currentNoteTitle.trim()) {
      this.saveNote();
    }
    window.removeEventListener('storage', this.handleStorageChange);
    window.removeEventListener('darkModeChanged', this.handleDarkModeChange);
  },
};
</script>

<style scoped>
.notes-page {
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

/* Privacy Overlay */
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

/* Container */
.container {
  max-width: 1600px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

/* Page Header */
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

/* Notes Container */
.notes-container {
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

.notes-layout {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 24px;
}

/* Main Notes Area */
.notes-main {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* Tabs */
.notes-tabs {
  display: flex;
  gap: 8px;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  padding: 8px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.05);
}

.dark .notes-tabs {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.2);
}

.tab-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 20px;
  border-radius: 10px;
  border: none;
  background: transparent;
  color: #6b7280;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
  position: relative;
}

.tab-btn:hover {
  background: rgba(59, 130, 246, 0.05);
  color: #3b82f6;
}

.tab-btn.active {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.dark .tab-btn {
  color: #9ca3af;
}

.dark .tab-btn:hover {
  background: rgba(59, 130, 246, 0.1);
  color: #60a5fa;
}

.tab-icon {
  display: flex;
}

.tab-badge {
  position: absolute;
  top: 4px;
  right: 4px;
  background: rgba(255, 255, 255, 0.3);
  color: white;
  font-size: 0.625rem;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 10px;
}

.tab-btn.active .tab-badge {
  background: rgba(255, 255, 255, 0.3);
}

.tab-btn.add-tab {
  flex: 0 0 auto;
  width: 40px;
  padding: 10px;
}

/* Editor Card */
.editor-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
  overflow: hidden;
}

.dark .editor-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.editor-header {
  padding: 20px 24px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.dark .editor-header {
  border-color: rgba(59, 130, 246, 0.2);
}

.note-title-input {
  flex: 1;
  padding: 8px 0;
  border: none;
  background: transparent;
  font-size: 1.25rem;
  font-weight: 600;
  color: #1a202c;
  outline: none;
}

.dark .note-title-input {
  color: #e4e6eb;
}

.note-title-input::placeholder {
  color: #9ca3af;
}

.editor-actions {
  display: flex;
  gap: 4px;
  align-items: center;
}

.format-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  background: rgba(59, 130, 246, 0.05);
  color: #3b82f6;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.format-btn:hover {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

.dark .format-btn {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.divider {
  width: 1px;
  height: 20px;
  background: rgba(59, 130, 246, 0.2);
  margin: 0 4px;
}

.note-editor {
  width: 100%;
  min-height: 400px;
  padding: 24px;
  border: none;
  background: transparent;
  font-size: 1rem;
  line-height: 1.6;
  color: #1a202c;
  resize: vertical;
  outline: none;
  font-family: inherit;
}

.dark .note-editor {
  color: #e4e6eb;
}

.note-editor::placeholder {
  color: #9ca3af;
}

.editor-footer {
  padding: 16px 24px;
  border-top: 1px solid rgba(59, 130, 246, 0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: rgba(59, 130, 246, 0.02);
}

.dark .editor-footer {
  border-color: rgba(59, 130, 246, 0.2);
  background: rgba(59, 130, 246, 0.05);
}

.word-count {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.8125rem;
  color: #6b7280;
}

.dark .word-count {
  color: #9ca3af;
}

.save-status {
  display: flex;
  align-items: center;
  gap: 12px;
}

.status {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.8125rem;
  font-weight: 500;
}

.status.saving {
  color: #3b82f6;
}

.status.saved {
  color: #10b981;
}

.mini-spinner {
  width: 12px;
  height: 12px;
  border: 2px solid rgba(59, 130, 246, 0.2);
  border-top-color: #3b82f6;
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.last-saved {
  font-size: 0.75rem;
  color: #9ca3af;
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s;
}

.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* Quick Actions Bar */
.quick-actions-bar {
  display: flex;
  gap: 12px;
}

.action-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 20px;
  border-radius: 12px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  background: rgba(59, 130, 246, 0.05);
  color: #3b82f6;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.action-btn:hover {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
}

.action-btn.primary {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  border: none;
  color: white;
}

.action-btn.primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

.action-btn.danger {
  background: rgba(239, 68, 68, 0.05);
  border-color: rgba(239, 68, 68, 0.2);
  color: #dc2626;
}

.action-btn.danger:hover {
  background: rgba(239, 68, 68, 0.1);
  border-color: rgba(239, 68, 68, 0.3);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.2);
}

.dark .action-btn {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.dark .action-btn.danger {
  background: rgba(239, 68, 68, 0.1);
  border-color: rgba(239, 68, 68, 0.3);
  color: #f87171;
}

/* Sidebar */
.notes-sidebar {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* Search Box */
.search-box {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 12px 16px;
  display: flex;
  align-items: center;
  gap: 10px;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.05);
}

.dark .search-box {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.search-box svg {
  color: #6b7280;
  flex-shrink: 0;
}

.dark .search-box svg {
  color: #9ca3af;
}

.search-box input {
  flex: 1;
  border: none;
  background: transparent;
  font-size: 0.875rem;
  color: #1a202c;
  outline: none;
}

.dark .search-box input {
  color: #e4e6eb;
}

.search-box input::placeholder {
  color: #9ca3af;
}

/* Notes List */
.notes-list {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 20px;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
  max-height: 600px;
  overflow-y: auto;
}

.dark .notes-list {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.notes-list::-webkit-scrollbar {
  width: 6px;
}

.notes-list::-webkit-scrollbar-track {
  background: transparent;
}

.notes-list::-webkit-scrollbar-thumb {
  background: rgba(59, 130, 246, 0.3);
  border-radius: 3px;
}

.list-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .list-header {
  border-color: rgba(59, 130, 246, 0.2);
}

.list-header h4 {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1a202c;
  margin: 0;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.dark .list-header h4 {
  color: #e4e6eb;
}

.notes-count {
  font-size: 0.75rem;
  color: #6b7280;
  background: rgba(59, 130, 246, 0.1);
  padding: 4px 8px;
  border-radius: 8px;
  font-weight: 600;
}

.dark .notes-count {
  color: #9ca3af;
  background: rgba(59, 130, 246, 0.2);
}

/* Empty Notes */
.empty-notes {
  text-align: center;
  padding: 40px 20px;
  color: #9ca3af;
}

.empty-notes svg {
  opacity: 0.3;
  margin-bottom: 12px;
}

.empty-notes p {
  margin: 0;
  font-size: 0.875rem;
}

/* Note Item */
.note-item {
  padding: 12px;
  border-radius: 12px;
  margin-bottom: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid transparent;
}

.note-item:hover {
  background: rgba(59, 130, 246, 0.05);
  border-color: rgba(59, 130, 246, 0.1);
}

.note-item.active {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.05));
  border-color: rgba(59, 130, 246, 0.3);
}

.dark .note-item:hover {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.2);
}

.dark .note-item.active {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.1));
  border-color: rgba(59, 130, 246, 0.3);
}

.note-item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.note-item-header h5 {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1a202c;
  margin: 0;
}

.dark .note-item-header h5 {
  color: #e4e6eb;
}

.delete-btn {
  width: 24px;
  height: 24px;
  border-radius: 6px;
  border: none;
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
  display: none;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
}

.note-item:hover .delete-btn {
  display: flex;
}

.delete-btn:hover {
  background: rgba(239, 68, 68, 0.2);
}

.note-preview {
  font-size: 0.8125rem;
  color: #6b7280;
  margin: 0 0 6px 0;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.dark .note-preview {
  color: #9ca3af;
}

.note-date {
  font-size: 0.6875rem;
  color: #9ca3af;
}

/* Responsive */
@media (max-width: 1200px) {
  .notes-layout {
    grid-template-columns: 1fr;
  }

  .notes-sidebar {
    order: 2;
  }

  .notes-main {
    order: 1;
  }
}

@media (max-width: 768px) {
  .notes-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .notes-tabs {
    overflow-x: auto;
  }

  .tab-btn {
    flex: 0 0 auto;
    white-space: nowrap;
  }

  .quick-actions-bar {
    flex-direction: column;
  }

  .note-editor {
    min-height: 300px;
  }
}

@media (max-width: 480px) {
  .editor-header {
    flex-direction: column;
    align-items: stretch;
  }

  .editor-actions {
    justify-content: flex-start;
  }

  .editor-footer {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
}
</style>