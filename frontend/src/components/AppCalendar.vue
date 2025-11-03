<template>
  <div :class="['calendar-page', { dark: effectiveDarkMode }]">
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
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="16" y1="2" x2="16" y2="6"></line>
              <line x1="8" y1="2" x2="8" y2="6"></line>
              <line x1="3" y1="10" x2="21" y2="10"></line>
            </svg>
          </div>
          <div>
            <h1>Google Calendar</h1>
            <p>Sync and manage your events seamlessly</p>
          </div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>Loading your calendar...</p>
      </div>

      <!-- Not Connected State -->
      <div v-else-if="!connected" class="connection-card">
        <div class="connection-content">
          <div class="connection-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="16" y1="2" x2="16" y2="6"></line>
              <line x1="8" y1="2" x2="8" y2="6"></line>
              <line x1="3" y1="10" x2="21" y2="10"></line>
              <path d="M8 14h.01"></path>
              <path d="M12 14h.01"></path>
              <path d="M16 14h.01"></path>
              <path d="M8 18h.01"></path>
              <path d="M12 18h.01"></path>
            </svg>
          </div>
          <h2>Connect Your Google Calendar</h2>
          <p>Sync your Google Calendar to view and manage all your events in one place. Never miss an important meeting or deadline!</p>
          
          <div class="benefits-grid">
            <div class="benefit-item">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
              <span>Real-time sync</span>
            </div>
            <div class="benefit-item">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
              <span>View all events</span>
            </div>
            <div class="benefit-item">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
              <span>Secure connection</span>
            </div>
            <div class="benefit-item">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
              <span>Smart reminders</span>
            </div>
          </div>

          <button @click="connectGoogle" class="connect-btn">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
              <polyline points="15 3 21 3 21 9"></polyline>
              <line x1="10" y1="14" x2="21" y2="3"></line>
            </svg>
            Connect with Google
          </button>
        </div>
      </div>

      <!-- Connected State -->
      <div v-else class="calendar-content">
        <!-- Stats Overview -->
        <div class="stats-bar">
          <div class="stat-item">
            <div class="stat-icon today">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                <line x1="16" y1="2" x2="16" y2="6"></line>
                <line x1="8" y1="2" x2="8" y2="6"></line>
                <line x1="3" y1="10" x2="21" y2="10"></line>
              </svg>
            </div>
            <div>
              <span class="stat-label">Today's Events</span>
              <span class="stat-value">{{ todayEvents }}</span>
            </div>
          </div>

          <div class="stat-item">
            <div class="stat-icon upcoming">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <polyline points="12 6 12 12 16 14"></polyline>
              </svg>
            </div>
            <div>
              <span class="stat-label">Upcoming</span>
              <span class="stat-value">{{ googleEvents.length }}</span>
            </div>
          </div>

          <div class="stat-item">
            <div class="stat-icon connected">
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                <polyline points="15 3 21 3 21 9"></polyline>
                <line x1="10" y1="14" x2="21" y2="3"></line>
              </svg>
            </div>
            <div>
              <span class="stat-label">Status</span>
              <span class="stat-value connected-text">Connected</span>
            </div>
          </div>

          <button @click="fetchGoogleEvents" class="refresh-btn" :disabled="refreshing">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" :class="{ spinning: refreshing }">
              <polyline points="23 4 23 10 17 10"></polyline>
              <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path>
            </svg>
            {{ refreshing ? 'Refreshing...' : 'Refresh' }}
          </button>
        </div>

        <!-- Events Timeline -->
        <div class="timeline-section">
          <div class="section-header">
            <h3>Upcoming Events</h3>
            <p>{{ getCurrentDate() }}</p>
          </div>

          <div v-if="googleEvents.length === 0" class="empty-events">
            <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
              <circle cx="12" cy="10" r="3"></circle>
            </svg>
            <h4>No Upcoming Events</h4>
            <p>You're all clear! Enjoy your free time or create new events in Google Calendar.</p>
          </div>

          <div v-else class="events-timeline">
            <div
              v-for="(event, index) in sortedEvents"
              :key="event.id"
              class="event-card"
              :class="getEventClass(event)"
            >
              <div class="event-time">
                <div class="time-indicator">
                  <div class="time-dot"></div>
                  <div class="time-line" v-if="index < sortedEvents.length - 1"></div>
                </div>
                <div class="time-info">
                  <span class="event-date">{{ formatEventDate(event) }}</span>
                  <span class="event-time-range">{{ formatEventTime(event) }}</span>
                </div>
              </div>

              <div class="event-content">
                <div class="event-header">
                  <h4>{{ event.summary || 'Untitled Event' }}</h4>
                  <span v-if="isToday(event)" class="today-badge">Today</span>
                  <span v-else-if="isTomorrow(event)" class="tomorrow-badge">Tomorrow</span>
                </div>

                <div v-if="event.description" class="event-description">
                  {{ event.description }}
                </div>

                <div v-if="event.location" class="event-location">
                  <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
                    <circle cx="12" cy="10" r="3"></circle>
                  </svg>
                  {{ event.location }}
                </div>

                <div v-if="event.attendees && event.attendees.length > 0" class="event-attendees">
                  <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                    <circle cx="9" cy="7" r="4"></circle>
                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                    <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                  </svg>
                  {{ event.attendees.length }} attendee{{ event.attendees.length > 1 ? 's' : '' }}
                </div>

                <div class="event-footer">
                  <a v-if="event.htmlLink" :href="event.htmlLink" target="_blank" class="view-btn">
                    <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                      <polyline points="15 3 21 3 21 9"></polyline>
                      <line x1="10" y1="14" x2="21" y2="3"></line>
                    </svg>
                    View in Google Calendar
                  </a>
                  <span class="event-countdown">{{ getCountdown(event) }}</span>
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
import API from '@/api/api';

export default {
  props: ['isDarkMode'],
  data() {
    return {
      googleEvents: [],
      connected: false,
      loading: true,
      refreshing: false,
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    };
  },

  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    },

    sortedEvents() {
      return [...this.googleEvents].sort((a, b) => {
        const dateA = new Date(a.start?.dateTime || a.start?.date);
        const dateB = new Date(b.start?.dateTime || b.start?.date);
        return dateA - dateB;
      });
    },

    todayEvents() {
      return this.googleEvents.filter(event => this.isToday(event)).length;
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    }
  },

  methods: {
    connectGoogle() {
      const token = localStorage.getItem("token");
      if (!token) {
        alert("You must log in first!");
        return;
      }

      const popup = window.open(
        `http://localhost:8000/calendar/google_login?token=${token}`,
        "GoogleAuth",
        "width=500,height=600"
      );

      const timer = setInterval(() => {
        if (popup.closed) {
          clearInterval(timer);
          this.checkGoogleConnection();
        }
      }, 500);
    },

    async fetchGoogleEvents() {
      this.refreshing = true;
      try {
        const res = await API.get("/calendar/events");
        this.googleEvents = res.data;
        this.connected = true;
      } catch (err) {
        if (err.response && err.response.status === 401) {
          this.connected = false;
          this.googleEvents = [];
        }
      } finally {
        this.refreshing = false;
      }
    },

    async checkGoogleConnection() {
      try {
        await this.fetchGoogleEvents();
      } catch {
        this.connected = false;
      } finally {
        this.loading = false;
      }
    },

    formatEventDate(event) {
      const date = new Date(event.start?.dateTime || event.start?.date);
      const today = new Date();
      const tomorrow = new Date(today);
      tomorrow.setDate(tomorrow.getDate() + 1);

      if (this.isSameDay(date, today)) {
        return 'Today';
      } else if (this.isSameDay(date, tomorrow)) {
        return 'Tomorrow';
      } else {
        return date.toLocaleDateString('en-US', {
          weekday: 'long',
          month: 'short',
          day: 'numeric'
        });
      }
    },

    formatEventTime(event) {
      if (event.start?.date) {
        return 'All day';
      }

      const start = new Date(event.start?.dateTime);
      const end = new Date(event.end?.dateTime);

      const formatTime = (date) => {
        return date.toLocaleTimeString('en-US', {
          hour: 'numeric',
          minute: '2-digit',
          hour12: true
        });
      };

      return `${formatTime(start)} - ${formatTime(end)}`;
    },

    isToday(event) {
      const eventDate = new Date(event.start?.dateTime || event.start?.date);
      const today = new Date();
      return this.isSameDay(eventDate, today);
    },

    isTomorrow(event) {
      const eventDate = new Date(event.start?.dateTime || event.start?.date);
      const tomorrow = new Date();
      tomorrow.setDate(tomorrow.getDate() + 1);
      return this.isSameDay(eventDate, tomorrow);
    },

    isSameDay(date1, date2) {
      return date1.getDate() === date2.getDate() &&
             date1.getMonth() === date2.getMonth() &&
             date1.getFullYear() === date2.getFullYear();
    },

    getEventClass(event) {
      if (this.isToday(event)) return 'today-event';
      if (this.isTomorrow(event)) return 'tomorrow-event';
      return '';
    },

    getCountdown(event) {
      const eventDate = new Date(event.start?.dateTime || event.start?.date);
      const now = new Date();
      const diff = eventDate - now;

      if (diff < 0) return 'Started';

      const days = Math.floor(diff / (1000 * 60 * 60 * 24));
      const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
      const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));

      if (days > 0) return `In ${days} day${days > 1 ? 's' : ''}`;
      if (hours > 0) return `In ${hours} hour${hours > 1 ? 's' : ''}`;
      if (minutes > 0) return `In ${minutes} minute${minutes > 1 ? 's' : ''}`;
      return 'Starting soon';
    },

    getCurrentDate() {
      return new Date().toLocaleDateString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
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
    this.checkGoogleConnection();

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
.calendar-page {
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

/* Container */
.container {
  max-width: 1200px;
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

/* Loading State */
.loading-state {
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .loading-state {
  color: #9ca3af;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid rgba(59, 130, 246, 0.2);
  border-top-color: #3b82f6;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin: 0 auto 16px;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* Connection Card */
.connection-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 60px 40px;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
  animation: scaleIn 0.6s ease;
}

.dark .connection-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.connection-content {
  max-width: 600px;
  margin: 0 auto;
  text-align: center;
}

.connection-icon {
  color: #3b82f6;
  margin-bottom: 24px;
}

.dark .connection-icon {
  color: #60a5fa;
}

.connection-content h2 {
  font-size: 2rem;
  font-weight: 700;
  margin: 0 0 16px 0;
  color: #1a202c;
}

.dark .connection-content h2 {
  color: #e4e6eb;
}

.connection-content > p {
  font-size: 1rem;
  color: #6b7280;
  margin: 0 0 32px 0;
  line-height: 1.6;
}

.dark .connection-content > p {
  color: #9ca3af;
}

.benefits-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
  margin-bottom: 32px;
}

.benefit-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  background: rgba(59, 130, 246, 0.05);
  border-radius: 12px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  font-size: 0.875rem;
  color: #4b5563;
  font-weight: 500;
}

.dark .benefit-item {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.2);
  color: #9ca3af;
}

.benefit-item svg {
  color: #10b981;
  flex-shrink: 0;
}

.connect-btn {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  border: none;
  padding: 16px 40px;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 10px;
}

.connect-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 32px rgba(59, 130, 246, 0.4);
}

/* Calendar Content */
.calendar-content {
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

/* Stats Bar */
.stats-bar {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 32px;
}

.stat-item {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  transition: all 0.3s ease;
}

.stat-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.15);
}

.dark .stat-item {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-icon.today {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(37, 99, 235, 0.05));
  color: #3b82f6;
}

.stat-icon.upcoming {
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(124, 58, 237, 0.05));
  color: #8b5cf6;
}

.stat-icon.connected {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(5, 150, 105, 0.05));
  color: #10b981;
}

.stat-label {
  display: block;
  font-size: 0.75rem;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-weight: 600;
  margin-bottom: 4px;
}

.dark .stat-label {
  color: #9ca3af;
}

.stat-value {
  display: block;
  font-size: 1.5rem;
  font-weight: 700;
  color: #1a202c;
  line-height: 1;
}

.dark .stat-value {
  color: #e4e6eb;
}

.connected-text {
  color: #10b981;
  font-size: 1rem;
}

.refresh-btn {
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.2);
  color: #3b82f6;
  padding: 12px 20px;
  border-radius: 12px;
  font-weight: 600;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
}

.refresh-btn:hover:not(:disabled) {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
}

.refresh-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.dark .refresh-btn {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.spinning {
  animation: spin 1s linear infinite;
}

/* Timeline Section */
.timeline-section {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 32px;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
}

.dark .timeline-section {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.section-header {
  margin-bottom: 32px;
  padding-bottom: 20px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .section-header {
  border-color: rgba(59, 130, 246, 0.2);
}

.section-header h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin: 0 0 8px 0;
  color: #1a202c;
}

.dark .section-header h3 {
  color: #e4e6eb;
}

.section-header p {
  color: #6b7280;
  margin: 0;
  font-size: 0.9375rem;
}

.dark .section-header p {
  color: #9ca3af;
}

/* Empty Events */
.empty-events {
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .empty-events {
  color: #9ca3af;
}

.empty-events svg {
  opacity: 0.3;
  margin-bottom: 20px;
  color: #3b82f6;
}

.dark .empty-events svg {
  color: #60a5fa;
}

.empty-events h4 {
  font-size: 1.25rem;
  font-weight: 600;
  margin: 0 0 12px 0;
  color: #1a202c;
}

.dark .empty-events h4 {
  color: #e4e6eb;
}

.empty-events p {
  margin: 0;
  font-size: 0.9375rem;
}

/* Events Timeline */
.events-timeline {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.event-card {
  display: flex;
  gap: 24px;
  padding: 24px;
  background: rgba(59, 130, 246, 0.02);
  border-radius: 16px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  transition: all 0.3s ease;
}

.event-card:hover {
  background: rgba(59, 130, 246, 0.05);
  border-color: rgba(59, 130, 246, 0.2);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.1);
}

.dark .event-card {
  background: rgba(59, 130, 246, 0.05);
  border-color: rgba(59, 130, 246, 0.15);
}

.dark .event-card:hover {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.25);
}

.event-card.today-event {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(37, 99, 235, 0.05));
  border-color: rgba(59, 130, 246, 0.3);
}

.event-card.tomorrow-event {
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(124, 58, 237, 0.05));
  border-color: rgba(139, 92, 246, 0.3);
}

/* Event Time */
.event-time {
  display: flex;
  gap: 16px;
  min-width: 180px;
  flex-shrink: 0;
}

.time-indicator {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}

.time-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #3b82f6;
  border: 3px solid rgba(59, 130, 246, 0.2);
  flex-shrink: 0;
}

.today-event .time-dot {
  background: #3b82f6;
  animation: pulse-dot 2s ease-in-out infinite;
}

.tomorrow-event .time-dot {
  background: #8b5cf6;
}

@keyframes pulse-dot {
  0%, 100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.7); }
  50% { box-shadow: 0 0 0 8px rgba(59, 130, 246, 0); }
}

.time-line {
  flex: 1;
  width: 2px;
  background: linear-gradient(180deg, rgba(59, 130, 246, 0.2), transparent);
  margin-top: 8px;
}

.time-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.event-date {
  font-size: 0.875rem;
  font-weight: 600;
  color: #1a202c;
}

.dark .event-date {
  color: #e4e6eb;
}

.event-time-range {
  font-size: 0.8125rem;
  color: #6b7280;
  font-weight: 500;
}

.dark .event-time-range {
  color: #9ca3af;
}

/* Event Content */
.event-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.event-header {
  display: flex;
  align-items: center;
  gap: 12px;
}

.event-header h4 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0;
  color: #1a202c;
  flex: 1;
}

.dark .event-header h4 {
  color: #e4e6eb;
}

.today-badge,
.tomorrow-badge {
  font-size: 0.6875rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 8px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.today-badge {
  background: rgba(59, 130, 246, 0.15);
  color: #3b82f6;
}

.tomorrow-badge {
  background: rgba(139, 92, 246, 0.15);
  color: #8b5cf6;
}

.event-description {
  font-size: 0.875rem;
  color: #6b7280;
  line-height: 1.5;
}

.dark .event-description {
  color: #9ca3af;
}

.event-location,
.event-attendees {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.8125rem;
  color: #6b7280;
}

.dark .event-location,
.dark .event-attendees {
  color: #9ca3af;
}

.event-location svg,
.event-attendees svg {
  color: #3b82f6;
  flex-shrink: 0;
}

.dark .event-location svg,
.dark .event-attendees svg {
  color: #60a5fa;
}

.event-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 8px;
  padding-top: 12px;
  border-top: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .event-footer {
  border-color: rgba(59, 130, 246, 0.15);
}

.view-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  background: rgba(59, 130, 246, 0.1);
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 10px;
  color: #3b82f6;
  text-decoration: none;
  font-weight: 500;
  font-size: 0.8125rem;
  transition: all 0.3s ease;
}

.view-btn:hover {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  transform: translateX(4px);
}

.dark .view-btn {
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #60a5fa;
}

.event-countdown {
  font-size: 0.8125rem;
  color: #6b7280;
  font-weight: 500;
}

.dark .event-countdown {
  color: #9ca3af;
}

/* Responsive */
@media (max-width: 768px) {
  .calendar-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .connection-card {
    padding: 40px 24px;
  }

  .connection-content h2 {
    font-size: 1.5rem;
  }

  .benefits-grid {
    grid-template-columns: 1fr;
  }

  .stats-bar {
    grid-template-columns: 1fr;
  }

  .timeline-section {
    padding: 24px 20px;
  }

  .event-card {
    flex-direction: column;
    gap: 16px;
  }

  .event-time {
    min-width: auto;
  }

  .event-footer {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }

  .view-btn {
    width: 100%;
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .connection-card {
    padding: 32px 20px;
  }

  .connect-btn {
    width: 100%;
    justify-content: center;
  }

  .event-card {
    padding: 16px;
  }

  .event-header h4 {
    font-size: 1rem;
  }
}
</style>