<template>
  <div :class="['quick-links-page', { dark: effectiveDarkMode }]">
    <!-- Cosmic Background -->
    <div class="cosmic-background">
      <div class="star star-1"></div>
      <div class="star star-2"></div>
      <div class="star star-3"></div>
      <div class="glow-orb orb-1"></div>
    </div>

    <div class="container">
      <!-- Page Header -->
      <div class="page-header">
        <div class="header-content">
          <div class="header-icon">⚡</div>
          <div>
            <h1>Quick Links</h1>
            <p>Access your favorite sites instantly</p>
          </div>
        </div>
        <button class="btn-add" @click="showAddModal = true">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="12" y1="5" x2="12" y2="19"></line>
            <line x1="5" y1="12" x2="19" y2="12"></line>
          </svg>
          Add Link
        </button>
      </div>

      <!-- Links Grid -->
      <div class="links-grid">
        <div
          v-for="link in links"
          :key="link.id"
          class="link-card"
          @click="openLink(link.url)"
        >
          <div class="link-content">
            <div class="icon-container">
              <img
                v-if="link.icon"
                :src="link.icon"
                class="link-icon"
                alt="icon"
                @error="handleIconError"
              />
              <div v-else class="default-icon">🔗</div>
            </div>
            <div class="link-title">{{ link.title }}</div>
          </div>
          <button
            class="delete-btn"
            @click.stop="deleteLink(link.id)"
            title="Delete link"
          >
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
              <path d="M12 4L4 12M4 4L12 12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
        </div>

        <!-- Empty State -->
        <div v-if="links.length === 0" class="empty-state">
          <div class="empty-icon">🔗</div>
          <p>No links yet. Add your first quick link!</p>
        </div>
      </div>

      <!-- Add Modal -->
      <div
        v-if="showAddModal"
        class="modal-overlay"
        @click="showAddModal = false"
      >
        <div class="modal-content" @click.stop>
          <button class="modal-close" @click="showAddModal = false">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
              <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </button>
          
          <h3 class="modal-title">
            <span class="sparkle">✨</span>
            Add Quick Link
          </h3>
          
          <div class="form-group">
            <label>Title</label>
            <input
              v-model="newLink.title"
              placeholder="My Favorite Site"
              class="cosmic-input"
            />
          </div>

          <div class="form-group">
            <label>URL</label>
            <input
              v-model="newLink.url"
              placeholder="https://example.com"
              class="cosmic-input"
              @input="updateFavicon"
            />
          </div>

          <div class="form-group">
            <label>Icon URL (optional)</label>
            <input
              v-model="newLink.icon"
              placeholder="Auto-detected or custom URL"
              class="cosmic-input"
            />
          </div>

          <!-- Preview -->
          <div v-if="favicon" class="favicon-preview">
            <img :src="favicon" class="preview-icon" />
            <span>Icon Preview</span>
          </div>

          <div class="modal-actions">
            <button class="btn-cancel" @click="showAddModal = false">
              Cancel
            </button>
            <button class="btn-save" @click="addLink">
              <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
              Save Link
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import API from "@/api/api";

export default {
  name: "QuickLinks",
  props: ['isDarkMode'],
  data() {
    return {
      links: [],
      showAddModal: false,
      newLink: {
        title: "",
        url: "",
        icon: "",
      },
      favicon: "",
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    };
  },
  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    }
  },
  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    }
  },
  methods: {
    async fetchLinks() {
      try {
        const res = await API.get("/quicklinks/");
        this.links = res.data;
      } catch (err) {
        console.error("Error fetching links:", err);
      }
    },
    updateFavicon() {
      if (this.newLink.url) {
        let url = this.newLink.url;
        if (!url.startsWith("http")) url = "https://" + url;
        try {
          const domain = new URL(url).hostname;
          this.favicon = `https://www.google.com/s2/favicons?domain=${domain}&sz=64`;
          if (!this.newLink.icon) this.newLink.icon = this.favicon;
        } catch (e) {
          this.favicon = "";
        }
      } else {
        this.favicon = "";
      }
    },
    async addLink() {
      if (!this.newLink.title || !this.newLink.url) {
        alert("Please fill in title and URL");
        return;
      }
      try {
        if (!this.newLink.url.startsWith("http")) {
          this.newLink.url = "https://" + this.newLink.url;
        }
        await API.post("/quicklinks/", this.newLink);
        this.showAddModal = false;
        this.newLink = { title: "", url: "", icon: "" };
        this.favicon = "";
        this.fetchLinks();
      } catch (err) {
        console.error("Error adding link:", err.response?.data || err);
        alert("Failed to add link! Check console for details.");
      }
    },
    async deleteLink(id) {
      if (!confirm("Delete this link?")) return;
      try {
        await API.delete(`/quicklinks/${id}`);
        this.fetchLinks();
      } catch (err) {
        console.error("Error deleting link:", err.response?.data || err);
      }
    },
    openLink(url) {
      window.open(url, "_blank", "noopener,noreferrer");
    },
    handleIconError(e) {
      e.target.style.display = "none";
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
    this.fetchLinks();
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
  },
};
</script>

<style scoped>
.quick-links-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #e0f2fe 0%, #dbeafe 100%);
  padding: 32px 24px;
  position: relative;
  overflow: hidden;
  transition: background 0.5s ease;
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

/* Container */
.container {
  max-width: 1200px;
  margin: 0 auto;
  position: relative;
  z-index: 2;
}

/* Page Header */
.page-header {
  margin-bottom: 32px;
  display: flex;
  justify-content: space-between;
  align-items: center;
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
  font-size: 2rem;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.15);
  animation: pulse 2s ease-in-out infinite;
}

.dark .header-icon {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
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

.btn-add {
  padding: 14px 28px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 16px rgba(59, 130, 246, 0.3);
}

.btn-add:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(59, 130, 246, 0.5);
}

/* Links Grid */
.links-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
  gap: 20px;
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

@media (max-width: 768px) {
  .links-grid {
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
    gap: 16px;
  }
}

.link-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 24px 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-height: 140px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
}

.dark .link-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.link-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg,
    transparent,
    rgba(59, 130, 246, 0.5),
    transparent);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.link-card:hover {
  transform: translateY(-6px) scale(1.02);
  border-color: rgba(59, 130, 246, 0.4);
  box-shadow: 0 12px 32px rgba(59, 130, 246, 0.15);
}

.link-card:hover::before {
  opacity: 1;
}

.link-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  flex: 1;
  width: 100%;
}

.icon-container {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background: rgba(59, 130, 246, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(59, 130, 246, 0.2);
  transition: all 0.3s ease;
}

.dark .icon-container {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

.link-card:hover .icon-container {
  transform: scale(1.1);
  box-shadow: 0 0 24px rgba(59, 130, 246, 0.3);
}

.link-icon {
  width: 36px;
  height: 36px;
  object-fit: contain;
}

.default-icon {
  font-size: 28px;
}

.link-title {
  color: #1a202c;
  font-size: 0.9375rem;
  font-weight: 600;
  text-align: center;
  line-height: 1.4;
  word-break: break-word;
}

.dark .link-title {
  color: #e4e6eb;
}

.delete-btn {
  opacity: 0;
  position: absolute;
  top: 10px;
  right: 10px;
  background: rgba(239, 68, 68, 0.9);
  border: none;
  border-radius: 8px;
  padding: 6px;
  cursor: pointer;
  color: white;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
}

.link-card:hover .delete-btn {
  opacity: 1;
}

.delete-btn:hover {
  background: rgba(220, 38, 38, 1);
  transform: scale(1.1);
}

/* Empty State */
.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .empty-state {
  color: #9ca3af;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 16px;
  opacity: 0.3;
}

.empty-state p {
  font-size: 1.125rem;
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(8px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  padding: 32px;
  width: 90%;
  max-width: 440px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.2);
  position: relative;
  animation: slideUp 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.dark .modal-content {
  background: rgba(26, 31, 46, 0.98);
  border-color: rgba(59, 130, 246, 0.3);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(20px) scale(0.95);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.modal-close {
  position: absolute;
  top: 16px;
  right: 16px;
  background: rgba(59, 130, 246, 0.1);
  border: none;
  border-radius: 8px;
  padding: 8px;
  cursor: pointer;
  color: #6b7280;
  transition: all 0.2s ease;
}

.dark .modal-close {
  background: rgba(59, 130, 246, 0.15);
  color: #9ca3af;
}

.modal-close:hover {
  background: rgba(59, 130, 246, 0.2);
  color: #1a202c;
  transform: rotate(90deg);
}

.dark .modal-close:hover {
  color: #e4e6eb;
}

.modal-title {
  font-size: 1.5rem;
  font-weight: 700;
  background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
}

.sparkle {
  font-size: 1.75rem;
  animation: rotate 3s linear infinite;
}

@keyframes rotate {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  color: #6b7280;
  font-size: 0.75rem;
  font-weight: 600;
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.dark .form-group label {
  color: #9ca3af;
}

.cosmic-input {
  width: 100%;
  background: rgba(59, 130, 246, 0.05);
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 12px;
  padding: 12px 16px;
  color: #1a202c;
  font-size: 0.9375rem;
  transition: all 0.3s ease;
  outline: none;
}

.dark .cosmic-input {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.cosmic-input::placeholder {
  color: #9ca3af;
}

.cosmic-input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
  background: rgba(59, 130, 246, 0.08);
}

.dark .cosmic-input:focus {
  background: rgba(59, 130, 246, 0.15);
}

.favicon-preview {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: rgba(59, 130, 246, 0.1);
  border-radius: 12px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  margin-bottom: 20px;
}

.dark .favicon-preview {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
}

.preview-icon {
  width: 32px;
  height: 32px;
  object-fit: contain;
}

.favicon-preview span {
  color: #6b7280;
  font-size: 0.875rem;
}

.dark .favicon-preview span {
  color: #9ca3af;
}

.modal-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}

.btn-cancel,
.btn-save {
  padding: 12px 24px;
  border-radius: 12px;
  font-weight: 600;
  font-size: 0.9375rem;
  cursor: pointer;
  transition: all 0.3s ease;
  border: none;
}

.btn-cancel {
  background: rgba(59, 130, 246, 0.1);
  color: #1a202c;
}

.dark .btn-cancel {
  background: rgba(59, 130, 246, 0.15);
  color: #e4e6eb;
}

.btn-cancel:hover {
  background: rgba(59, 130, 246, 0.15);
}

.dark .btn-cancel:hover {
  background: rgba(59, 130, 246, 0.2);
}

.btn-save {
  background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
  color: white;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 16px rgba(59, 130, 246, 0.3);
}

.btn-save:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(59, 130, 246, 0.5);
}

/* Responsive */
@media (max-width: 768px) {
  .quick-links-page {
    padding: 20px 16px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .btn-add {
    width: 100%;
    justify-content: center;
  }

  .links-grid {
    grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
  }
}

@media (max-width: 480px) {
  .modal-content {
    padding: 24px 20px;
  }

  .modal-title {
    font-size: 1.25rem;
  }
}
</style>