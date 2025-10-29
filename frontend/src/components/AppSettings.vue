<template>
  <div class="settings-page">
    <h1 class="settings-title">⚙️ Settings</h1>

    <div class="settings-container">

      

      <!-- PRIVACY -->
      <section class="settings-section">
        <h2>🔒 Privacy & Security</h2>

        <div class="setting-item">
          <label>Profile Visibility</label>
          <select v-model="settings.profileVisibility">
            <option value="public">Public</option>
            <option value="private">Private</option>
          </select>
        </div>

        <div class="setting-item">
          <label>Privacy Mode <span><p class="setting-desc">Hide sensitive data when sharing or presenting your screen.</p></span></label>
          <input type="checkbox" v-model="settings.privacyMode" />
          
        </div>

        <div class="setting-item">
          <label>Data Reset</label>
          <button class="danger-btn" @click="resetData">Clear All Data</button>
        </div>
      </section>

      <!-- NOTIFICATIONS -->
      <section class="settings-section">
        <h2>🔔 Notifications & Alerts</h2>

        <div class="setting-item">
          <label>Email Notifications</label>
          <input type="checkbox" v-model="settings.emailNotifications" />
        </div>

        <div class="setting-item">
          <label>Push Notifications</label>
          <input type="checkbox" v-model="settings.pushNotifications" />
        </div>

        <div class="setting-item">
          <label>Do Not Disturb</label>
          <div class="time-range">
            <input type="time" v-model="settings.dndStart" /> -
            <input type="time" v-model="settings.dndEnd" />
          </div>
        </div>
      </section>

      <button class="save-btn" @click="saveSettings">💾 Save Changes</button>
    </div>
  </div>
</template>

<script>
import API from '@/api/api';

export default {
  name: "SettingsPage",
  data() {
  return {
    settings: {
     
      profileVisibility: "public",
      privacyMode: false,
      emailNotifications: true,
      pushNotifications: false,
      dndStart: "22:00",
      dndEnd: "07:00",
    },
  };
},

  mounted() {
    this.fetchSettings();
    localStorage.setItem("privacyMode", this.settings.privacyMode);
  },
  methods: {
    async fetchSettings() {
      try {
        const res = await API.get("/settings/");
        this.settings = res.data;
       
      } catch (err) {
        console.error("Error loading settings:", err);
      }
    },

    async saveSettings() {
      try {
        await API.post("/settings/", this.settings);
        localStorage.setItem("privacyMode", this.settings.privacyMode);
        alert("✅ Settings saved successfully!");
      } catch (err) {
        console.error("Error saving settings:", err);
        alert("❌ Failed to save settings.");
      }
    },

    

    resetData() {
      if (confirm("Are you sure you want to clear all data?")) {
        this.settings = {
         
      profileVisibility: "public",
      privacyMode: false,
      emailNotifications: true,
      pushNotifications: false,
      dndStart: "22:00",
      dndEnd: "07:00",
        };
        this.saveSettings();
      }
    },
  },
};
</script>

<style scoped>
.settings-page {
  padding: 2rem;
  max-width: 800px;
  margin: 2rem auto;
  border-radius: 16px;
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.2);
  transition: all 0.4s ease;
}

.settings-title {
  text-align: center;
  margin-bottom: 2rem;
  font-size: 2rem;
  color: var(--accent-color, #00c3ff);
  letter-spacing: 0.5px;
}

.settings-container {
  display: flex;
  flex-direction: column;
  gap: 1.8rem;
}

.settings-section {
  background: rgba(255, 255, 255, 0.07);
  border-radius: 12px;
  padding: 1.5rem 2rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  transition: background 0.3s ease;
}

.settings-section:hover {
  background: rgba(255, 255, 255, 0.12);
}

.settings-section h2 {
  margin-bottom: 1rem;
  font-weight: 600;
  font-size: 1.2rem;
  color: var(--accent-color);
}
.setting-desc {
  font-size: 0.9rem;
  color: gray;
  margin-top: -2px;
}

.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.setting-item label {
  font-weight: 500;
  min-width: 150px;
  text-align: left;
}

.setting-item select,
.setting-item input[type="color"],
.setting-item input[type="time"] {
  padding: 0.4rem 0.6rem;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.1);
  color: var(--text-color);
  transition: all 0.3s ease;
}

.setting-item select:focus,
.setting-item input:focus {
  border-color: var(--accent-color);
  outline: none;
}

.time-range input {
  width: 120px;
}

.danger-btn {
  background-color: #e63946;
  color: #fff;
  padding: 0.5rem 1.2rem;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-weight: 500;
  transition: background 0.3s ease;
}

.danger-btn:hover {
  background-color: #d62828;
}

.save-btn {
  background-color: var(--accent-color, #00c3ff);
  color: #fff;
  padding: 0.7rem 1.5rem;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  align-self: center;
  transition: all 0.3s ease;
  border: none;
}

.save-btn:hover {
  opacity: 0.9;
}
</style>
