<template>
  <div :class="['settings-page', { dark: effectiveDarkMode }]">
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
          <div class="header-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="3"></circle>
              <path d="M12 1v6m0 6v6m-6-6H0m6 0h6m3.5-3.5 4-4m-4 4 4 4m-15-4-4-4m4 4-4 4"></path>
            </svg>
          </div>
          <div>
            <h1>Settings</h1>
            <p>Customize your experience</p>
          </div>
        </div>
      </div>

      <div class="settings-grid">
        <!-- Privacy & Security Section -->
        <section class="settings-section">
          <div class="section-header">
            <div class="section-icon">🔒</div>
            <h2>Privacy & Security</h2>
          </div>

          <div class="settings-list">
            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Profile Visibility</span>
                <span class="label-desc">Control who can view your profile</span>
              </div>
              <select v-model="settings.profileVisibility" class="cosmic-select">
                <option value="public">Public</option>
                <option value="private">Private</option>
              </select>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Privacy Mode</span>
                <span class="label-desc">Hide sensitive data when sharing screen</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.privacyMode" />
                <span class="toggle-slider"></span>
              </label>
            </div>

            <div class="setting-item danger-item">
              <div class="setting-label">
                <span class="label-text">Data Reset</span>
                <span class="label-desc">Permanently clear all your data</span>
              </div>
              <button class="danger-btn" @click="resetData">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="3 6 5 6 21 6"></polyline>
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                </svg>
                Clear All
              </button>
            </div>
          </div>
        </section>

        <!-- Notifications & Alerts Section -->
        <section class="settings-section">
          <div class="section-header">
            <div class="section-icon">🔔</div>
            <h2>Notifications & Alerts</h2>
          </div>

          <div class="settings-list">
            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Email Notifications</span>
                <span class="label-desc">Receive updates via email</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.emailNotifications" />
                <span class="toggle-slider"></span>
              </label>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Push Notifications</span>
                <span class="label-desc">Get instant browser notifications</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.pushNotifications" />
                <span class="toggle-slider"></span>
              </label>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Timetable Notifications</span>
                <span class="label-desc">Reminders for scheduled events</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.timetableNotifications" />
                <span class="toggle-slider"></span>
              </label>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Habit Notifications</span>
                <span class="label-desc">Daily habit tracking reminders</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.habitNotifications" />
                <span class="toggle-slider"></span>
              </label>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Daily Email Report</span>
                <span class="label-desc">Receive daily summary reports</span>
              </div>
              <label class="toggle-switch">
                <input type="checkbox" v-model="settings.dailyEmailReport" />
                <span class="toggle-slider"></span>
              </label>
            </div>
          </div>
        </section>

        <!-- Time Preferences Section -->
        <section class="settings-section">
          <div class="section-header">
            <div class="section-icon">⏰</div>
            <h2>Time Preferences</h2>
          </div>

          <div class="settings-list">
            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Do Not Disturb</span>
                <span class="label-desc">Quiet hours for notifications</span>
              </div>
              <div class="time-range">
                <input type="time" v-model="settings.dndStart" class="cosmic-time" />
                <span class="time-separator">to</span>
                <input type="time" v-model="settings.dndEnd" class="cosmic-time" />
              </div>
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Daily Email Time</span>
                <span class="label-desc">When to receive daily reports</span>
              </div>
              <input type="time" v-model="settings.dailyEmailTime" class="cosmic-time" />
            </div>

            <div class="setting-item">
              <div class="setting-label">
                <span class="label-text">Habit Reminder Time</span>
                <span class="label-desc">Daily habit check-in time</span>
              </div>
              <input type="time" v-model="settings.habitReminderTime" class="cosmic-time" />
            </div>
          </div>
        </section>
      </div>

      <!-- Save Button -->
      <div class="action-bar">
        <button class="save-btn" @click="saveSettings">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path>
            <polyline points="17 21 17 13 7 13 7 21"></polyline>
            <polyline points="7 3 7 8 15 8"></polyline>
          </svg>
          Save Changes
        </button>
        <p v-if="statusMessage" :class="['status-message', statusClass]">{{ statusMessage }}</p>
      </div>
    </div>
  </div>
</template>

<script>
import API from "@/api/api";

export default {
  name: "AppSettings",
  props: ['isDarkMode'],
  data() {
    return {
      settings: {
        profileVisibility: "public",
        privacyMode: false,
        emailNotifications: true,
        pushNotifications: false,
        timetableNotifications: true,
        habitNotifications: true,
        dailyEmailReport: true,
        dndStart: "22:00",
        dndEnd: "07:00",
        dailyEmailTime: "21:30",
        habitReminderTime: "08:00",
      },
      statusMessage: "",
      statusClass: "",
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
    async fetchSettings() {
      try {
        const res = await API.get("/settings/");
        this.settings = res.data;
      } catch (err) {
        console.error("Failed to fetch settings:", err);
        this.showStatus("Failed to load settings", "error");
      }
    },
    async saveSettings() {
      try {
        await API.put("/settings/", this.settings);
        localStorage.setItem("privacyMode", this.settings.privacyMode);
        this.showStatus("Settings saved successfully!", "success");
      } catch (err) {
        console.error("Failed to update settings:", err);
        this.showStatus("Failed to save settings", "error");
      }
    },
    resetData() {
      if (confirm("⚠️ Are you sure you want to clear all data? This action cannot be undone.")) {
        this.settings = {
          profileVisibility: "public",
          privacyMode: false,
          emailNotifications: true,
          pushNotifications: false,
          timetableNotifications: true,
          habitNotifications: true,
          dailyEmailReport: true,
          dndStart: "22:00",
          dndEnd: "07:00",
          dailyEmailTime: "21:30",
          habitReminderTime: "08:00",
        };
        this.saveSettings();
      }
    },
    showStatus(message, type) {
      this.statusMessage = message;
      this.statusClass = type;
      setTimeout(() => {
        this.statusMessage = "";
        this.statusClass = "";
      }, 3000);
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
    this.fetchSettings();
    window.addEventListener('storage', this.handleStorageChange);
    window.addEventListener('darkModeChanged', this.handleDarkModeChange);
    localStorage.setItem("privacyMode", this.settings.privacyMode);
    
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
.settings-page {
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
  max-width: 1000px;
  margin: 0 auto;
  position: relative;
  z-index: 2;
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
  animation: rotate-slow 20s linear infinite;
}

.dark .header-icon {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

@keyframes rotate-slow {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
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

/* Settings Grid */
.settings-grid {
  display: flex;
  flex-direction: column;
  gap: 24px;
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

/* Settings Section */
.settings-section {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 32px;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
  transition: all 0.3s ease;
}

.dark .settings-section {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.settings-section:hover {
  box-shadow: 0 12px 40px rgba(59, 130, 246, 0.18);
}

.section-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .section-header {
  border-color: rgba(59, 130, 246, 0.2);
}

.section-icon {
  font-size: 1.75rem;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59, 130, 246, 0.1);
  border-radius: 12px;
}

.dark .section-icon {
  background: rgba(59, 130, 246, 0.15);
}

.section-header h2 {
  font-size: 1.375rem;
  font-weight: 700;
  margin: 0;
  color: #1a202c;
}

.dark .section-header h2 {
  color: #e4e6eb;
}

/* Settings List */
.settings-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px;
  background: rgba(59, 130, 246, 0.03);
  border-radius: 12px;
  transition: all 0.3s ease;
  gap: 20px;
}

.dark .setting-item {
  background: rgba(59, 130, 246, 0.05);
}

.setting-item:hover {
  background: rgba(59, 130, 246, 0.08);
}

.dark .setting-item:hover {
  background: rgba(59, 130, 246, 0.1);
}

.setting-label {
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex: 1;
}

.label-text {
  font-weight: 600;
  font-size: 0.9375rem;
  color: #1a202c;
}

.dark .label-text {
  color: #e4e6eb;
}

.label-desc {
  font-size: 0.8125rem;
  color: #6b7280;
  line-height: 1.4;
}

.dark .label-desc {
  color: #9ca3af;
}

/* Custom Select */
.cosmic-select {
  padding: 10px 16px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  font-size: 0.9375rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  outline: none;
  min-width: 140px;
}

.dark .cosmic-select {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.cosmic-select:hover {
  border-color: rgba(59, 130, 246, 0.4);
}

.cosmic-select:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

/* Toggle Switch */
.toggle-switch {
  position: relative;
  display: inline-block;
  width: 52px;
  height: 28px;
  cursor: pointer;
}

.toggle-switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.toggle-slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(203, 213, 225, 0.5);
  transition: 0.3s;
  border-radius: 28px;
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.dark .toggle-slider {
  background-color: rgba(71, 85, 105, 0.5);
  border-color: rgba(59, 130, 246, 0.3);
}

.toggle-slider:before {
  position: absolute;
  content: "";
  height: 20px;
  width: 20px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  transition: 0.3s;
  border-radius: 50%;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

.toggle-switch input:checked + .toggle-slider {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  border-color: transparent;
}

.toggle-switch input:checked + .toggle-slider:before {
  transform: translateX(24px);
}

.toggle-switch:hover .toggle-slider {
  box-shadow: 0 0 8px rgba(59, 130, 246, 0.3);
}

/* Time Input */
.time-range {
  display: flex;
  align-items: center;
  gap: 12px;
}

.time-separator {
  color: #6b7280;
  font-weight: 500;
  font-size: 0.875rem;
}

.dark .time-separator {
  color: #9ca3af;
}

.cosmic-time {
  padding: 10px 14px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  font-size: 0.9375rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  outline: none;
  min-width: 120px;
}

.dark .cosmic-time {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.cosmic-time:hover {
  border-color: rgba(59, 130, 246, 0.4);
}

.cosmic-time:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

/* Danger Item */
.danger-item {
  border: 1px solid rgba(239, 68, 68, 0.2);
  background: rgba(239, 68, 68, 0.03);
}

.dark .danger-item {
  border-color: rgba(239, 68, 68, 0.3);
  background: rgba(239, 68, 68, 0.05);
}

.danger-btn {
  padding: 10px 20px;
  background: linear-gradient(135deg, #ef4444, #dc2626);
  color: white;
  border: none;
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.9375rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.danger-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(239, 68, 68, 0.4);
}

.danger-btn:active {
  transform: translateY(0);
}

/* Action Bar */
.action-bar {
  margin-top: 32px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  animation: fadeIn 0.8s ease 0.3s backwards;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.save-btn {
  padding: 16px 48px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  border: none;
  border-radius: 14px;
  font-weight: 700;
  font-size: 1.0625rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4);
}

.save-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 32px rgba(59, 130, 246, 0.5);
}

.save-btn:active {
  transform: translateY(-1px);
}

/* Status Message */
.status-message {
  padding: 12px 24px;
  border-radius: 12px;
  font-weight: 600;
  font-size: 0.9375rem;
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

.status-message.success {
  background: rgba(34, 197, 94, 0.1);
  color: #16a34a;
  border: 1px solid rgba(34, 197, 94, 0.2);
}

.dark .status-message.success {
  background: rgba(34, 197, 94, 0.15);
  color: #4ade80;
  border-color: rgba(34, 197, 94, 0.3);
}

.status-message.error {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
  border: 1px solid rgba(239, 68, 68, 0.2);
}

.dark .status-message.error {
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
  border-color: rgba(239, 68, 68, 0.3);
}

/* Responsive */
@media (max-width: 768px) {
  .settings-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .settings-section {
    padding: 24px 20px;
  }

  .setting-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }

  .time-range {
    width: 100%;
    justify-content: space-between;
  }

  .cosmic-select,
  .cosmic-time {
    width: 100%;
  }

  .toggle-switch {
    align-self: flex-end;
  }

  .save-btn {
    width: 100%;
    justify-content: center;
    padding: 16px 24px;
  }
}

@media (max-width: 480px) {
  .section-header h2 {
    font-size: 1.125rem;
  }

  .label-text {
    font-size: 0.875rem;
  }

  .label-desc {
    font-size: 0.75rem;
  }

  .time-range {
    flex-direction: column;
    align-items: stretch;
  }

  .time-separator {
    text-align: center;
  }
}
</style>