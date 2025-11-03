<template>
  <div :class="['dashboard', { dark: isDarkMode }]">
    <!-- Subtle animated background -->
    <div class="cosmic-background">
      <div class="star star-1"></div>
      <div class="star star-2"></div>
      <div class="star star-3"></div>
      <div class="star star-4"></div>
      <div class="star star-5"></div>
      <div class="glow-orb orb-1"></div>
      <div class="glow-orb orb-2"></div>
    </div>

    <!-- 🔹 Navbar -->
    <nav class="navbar">
      <div class="navbar-brand">
        <div class="logo">
          <a href="/dashboard"><span><img src="../assets/daypilot logo circle.png" alt="DayPilot Logo"></span></a>
        </div>
        <h2>DayPilot</h2>
        <button class="sidebar-toggle" @click="toggleSidebar">
          <span class="toggle-icon">☰</span>
        </button>
      </div>
      <div class="nav-actions">
        <span class="greeting">{{ greetingMessage }}</span>
        <button class="btn btn-theme" @click="toggleTheme">
          {{ isDarkMode ? '☀️' : '🌙' }}
        </button>
        <button class="btn btn-logout" @click="logout">
          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
            <polyline points="16 17 21 12 16 7"></polyline>
            <line x1="21" y1="12" x2="9" y2="12"></line>
          </svg>
          Logout
        </button>
      </div>
    </nav>

    <!-- 🔹 Sidebar -->
    <aside :class="['sidebar', { 'sidebar-open': isSidebarOpen }]">
      <div class="sidebar-header">
        <h3>Menu</h3>
        <button class="sidebar-close" @click="closeSidebar">×</button>
      </div>
      <nav class="sidebar-nav">
        <router-link to="/dashboard" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
              <polyline points="9 22 9 12 15 12 15 22"></polyline>
            </svg>
          </span>
          <span class="nav-text">Home</span>
        </router-link>
        <router-link to="/dashboard/timetable" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="16" y1="2" x2="16" y2="6"></line>
              <line x1="8" y1="2" x2="8" y2="6"></line>
              <line x1="3" y1="10" x2="21" y2="10"></line>
            </svg>
          </span>
          <span class="nav-text">Timetable</span>
        </router-link>
        <router-link to="/dashboard/weather" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"></path>
            </svg>
          </span>
          <span class="nav-text">Weather</span>
        </router-link>
        <router-link to="/dashboard/news" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"></path>
              <path d="M18 14h-8"></path>
              <path d="M15 18h-5"></path>
              <path d="M10 6h8v4h-8V6Z"></path>
            </svg>
          </span>
          <span class="nav-text">News</span>
        </router-link>
        <router-link to="/dashboard/calendar" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="16" y1="2" x2="16" y2="6"></line>
              <line x1="8" y1="2" x2="8" y2="6"></line>
              <line x1="3" y1="10" x2="21" y2="10"></line>
            </svg>
          </span>
          <span class="nav-text">Calendar</span>
        </router-link>
        <router-link to="/dashboard/chatbot" class="nav-link nav-link-special" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 8V4H8"></path>
              <rect width="16" height="12" x="4" y="8" rx="2"></rect>
              <path d="M2 14h2"></path>
              <path d="M20 14h2"></path>
              <path d="M15 13v2"></path>
              <path d="M9 13v2"></path>
            </svg>
          </span>
          <span class="nav-text">AI Assistant</span>
          <span class="ai-badge">AI</span>
        </router-link>
        <router-link to="/dashboard/notes" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
              <polyline points="14 2 14 8 20 8"></polyline>
            </svg>
          </span>
          <span class="nav-text">Notes</span>
        </router-link>
        <router-link to="/dashboard/habits" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="12" y1="20" x2="12" y2="10"></line>
              <line x1="18" y1="20" x2="18" y2="4"></line>
              <line x1="6" y1="20" x2="6" y2="16"></line>
            </svg>
          </span>
          <span class="nav-text">Analytics</span>
        </router-link>
        <router-link to="/dashboard/quick-links" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
           <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path>
            <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path>
          </svg>
          </span>
          <span class="nav-text">Quick Links</span>
        </router-link>
        <router-link to="/dashboard/settings" class="nav-link" @click="closeSidebarOnMobile">
          <span class="nav-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="3"></circle>
              <path d="M12 1v6m0 6v6m5.196-15.804L13.5 6.893m-3 3L7.804 6.196m15.392 5.196h-6m-6 0h-6m15.804 5.196-3.697-3.697m-3 3-3.697 3.697"></path>
            </svg>
          </span>
          <span class="nav-text">Settings</span>
        </router-link>
      </nav>
    </aside>

    <!-- 🔹 Sidebar Overlay -->
    <div v-if="isSidebarOpen" class="sidebar-overlay" @click="closeSidebar"></div>

    <!-- 🔹 Main Content Area -->
    <main :class="['content', { 'content-expanded': !isSidebarOpen }]">
      <div class="content-header">
        <div class="header-text">
          <h1>Mission Control</h1>
          <p>Your command center for productivity</p>
        </div>
        <div class="header-date">
          <div class="date-box">
            <span class="date-day">{{ currentDay }}</span>
            <span class="date-full">{{ currentDate }}</span>
          </div>
        </div>
      </div>
      
      <div class="widgets-grid">
        <div class="widget-wrapper">
          <AppTimetable :isDarkMode="isDarkMode"/>
        </div>
        <div class="widget-wrapper">
          <HabitTracker :isDarkMode="isDarkMode"/>
        </div>
      </div>
    </main>
  </div>

  
</template>

<script>
import AppTimetable from "./AppTimetable.vue";
import HabitTracker from "./HabitTracker.vue";

export default {
  components: { AppTimetable, HabitTracker},
  
  data() {
  return {
    isDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    isSidebarOpen: window.innerWidth > 768,
    isMobile: window.innerWidth <= 768,
    currentDay: '',
    currentDate: '',
  };
},
computed: {
  userName() {
    const user = JSON.parse(localStorage.getItem("user"));
    return user ? user.full_name : "Guest";
  },
  greetingMessage() {
    const hrs = new Date().getHours();
    const name = this.userName; // ✅ use computed property here
    if (hrs < 12) return `Good Morning ${name}!`;
    if (hrs < 18) return `Good Afternoon ${name}!`;
    return `Good Evening ${name}!`;
  }
}
,

  mounted() {
    this.updateDate();
    this.handleResize();
    window.addEventListener('resize', this.handleResize);
    
    
  },

  beforeUnmount() {
    window.removeEventListener('resize', this.handleResize);
  },
  
  methods: {
    updateDate() {
      const now = new Date();
      const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
      const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      
      this.currentDay = days[now.getDay()];
      this.currentDate = `${months[now.getMonth()]} ${now.getDate()}, ${now.getFullYear()}`;
    },

    handleResize() {
      this.isMobile = window.innerWidth <= 768;
      if (!this.isMobile) {
        this.isSidebarOpen = true;
      } else {
        this.isSidebarOpen = false;
      }
    },

    toggleSidebar() {
      this.isSidebarOpen = !this.isSidebarOpen;
    },

    closeSidebar() {
      if (this.isMobile) {
        this.isSidebarOpen = false;
      }
    },

    closeSidebarOnMobile() {
      if (this.isMobile) {
        this.isSidebarOpen = false;
      }
    },

    toggleTheme() {
      this.isDarkMode = !this.isDarkMode;
      localStorage.setItem("darkMode", this.isDarkMode);
      
      // Dispatch custom event for same-window components
      window.dispatchEvent(new CustomEvent('darkModeChanged', { 
        detail: this.isDarkMode 
      }));
    },
    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("fullName");
      localStorage.removeItem("chatMessages");
      localStorage.removeItem("chatSessionId");
      localStorage.removeItem("privacyMode");
      localStorage.removeItem("user"); // ✅ remove stored user info too
      this.$router.push("/");
},

  },
};
</script>

<style scoped>
/* === 🌗 Base Layout === */
.dashboard {
  display: flex;
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #e8f1f8 100%);
  color: #1a202c;
  transition: all 0.4s ease;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
  position: relative;
  overflow: hidden;
}

.dark {
  background: linear-gradient(135deg, #0a0e1a 0%, #161d2f 100%);
  color: #e4e6eb;
}

/* === 🌌 Cosmic Background === */
.cosmic-background {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 0;
  overflow: hidden;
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

.star-1 { top: 10%; left: 15%; animation-delay: 0s; }
.star-2 { top: 30%; right: 20%; animation-delay: 0.5s; }
.star-3 { bottom: 20%; left: 25%; animation-delay: 1s; }
.star-4 { top: 60%; right: 15%; animation-delay: 1.5s; }
.star-5 { bottom: 40%; right: 40%; animation-delay: 2s; }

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
  animation-delay: 0s;
}

.orb-2 {
  width: 300px;
  height: 300px;
  background: linear-gradient(135deg, #06b6d4, #3b82f6);
  bottom: -50px;
  left: -50px;
  animation-delay: 10s;
}

.dark .orb-1 {
  background: linear-gradient(135deg, #1e40af, #6366f1);
  opacity: 0.2;
}

.dark .orb-2 {
  background: linear-gradient(135deg, #0e7490, #1e40af);
  opacity: 0.2;
}

@keyframes float-orb {
  0%, 100% { transform: translate(0, 0) scale(1); }
  33% { transform: translate(30px, -30px) scale(1.1); }
  66% { transform: translate(-30px, 30px) scale(0.9); }
}

/* === 🧭 Sidebar === */
.sidebar {
  width: 260px;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
  border-right: 1px solid rgba(59, 130, 246, 0.1);
  display: flex;
  flex-direction: column;
  transition: all 0.3s ease;
  z-index: 1000;
  position: fixed;
  left: 0;
  top: 0;
  bottom: 0;
  transform: translateX(-100%);
  box-shadow: 4px 0 20px rgba(59, 130, 246, 0.05);
}

.dark .sidebar {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.sidebar-open {
  transform: translateX(0);
}

.sidebar-header {
  padding: 24px 20px;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.dark .sidebar-header {
  border-color: rgba(59, 130, 246, 0.2);
}

.sidebar-header h3 {
  margin: 0;
  font-weight: 600;
  color: #3b82f6;
  font-size: 0.875rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.dark .sidebar-header h3 {
  color: #60a5fa;
}

.sidebar-close {
  background: none;
  border: none;
  font-size: 1.5rem;
  color: #6b7280;
  cursor: pointer;
  padding: 4px;
  border-radius: 6px;
  transition: all 0.2s ease;
  line-height: 1;
}

.sidebar-close:hover {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
  transform: rotate(90deg);
}

.dark .sidebar-close:hover {
  background: rgba(59, 130, 246, 0.2);
  color: #60a5fa;
}

.sidebar-nav {
  padding: 16px 12px;
  display: flex;
  flex-direction: column;
  gap: 4px;
  flex: 1;
  overflow-y: auto;
}

.sidebar-nav::-webkit-scrollbar {
  width: 4px;
}

.sidebar-nav::-webkit-scrollbar-track {
  background: transparent;
}

.sidebar-nav::-webkit-scrollbar-thumb {
  background: rgba(59, 130, 246, 0.3);
  border-radius: 2px;
}

.sidebar-nav::-webkit-scrollbar-thumb:hover {
  background: rgba(59, 130, 246, 0.5);
}

.nav-link {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 10px;
  color: #4b5563;
  font-weight: 500;
  font-size: 0.875rem;
  text-decoration: none;
  transition: all 0.3s ease;
  position: relative;
}

.dark .nav-link {
  color: #9ca3af;
}

.nav-link::before {
  content: '';
  position: absolute;
  left: 0;
  top: 50%;
  transform: translateY(-50%);
  width: 3px;
  height: 0;
  background: linear-gradient(180deg, #3b82f6, #8b5cf6);
  border-radius: 0 2px 2px 0;
  transition: height 0.3s ease;
}

.nav-link:hover {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
  transform: translateX(4px);
}

.dark .nav-link:hover {
  background: rgba(59, 130, 246, 0.15);
  color: #60a5fa;
}

.nav-link:hover::before {
  height: 60%;
}

.nav-link.router-link-active {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.1));
  color: #3b82f6;
  font-weight: 600;
}

.dark .nav-link.router-link-active {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(139, 92, 246, 0.15));
  color: #60a5fa;
}

.nav-link.router-link-active::before {
  height: 70%;
}

.nav-link-special {
  position: relative;
  overflow: visible;
}

.ai-badge {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
  font-size: 0.625rem;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
  letter-spacing: 0.05em;
  animation: pulse-badge 2s ease-in-out infinite;
}

@keyframes pulse-badge {
  0%, 100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.7); }
  50% { box-shadow: 0 0 0 4px rgba(59, 130, 246, 0); }
}

.nav-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 20px;
  height: 20px;
  transition: transform 0.3s ease;
}

.nav-link:hover .nav-icon {
  transform: scale(1.1);
}

.nav-text {
  font-weight: 500;
}

.sidebar-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.4);
  backdrop-filter: blur(2px);
  z-index: 999;
  display: none;
}

/* === 🧩 Navbar === */
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
  z-index: 100;
  transition: all 0.3s ease;
  box-shadow: 0 2px 20px rgba(59, 130, 246, 0.05);
}

.dark .navbar {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.navbar-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  transition: transform 0.3s ease;
}

.logo:hover {
  transform: rotate(360deg);
}

.logo img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  filter: drop-shadow(0 0 8px rgba(59, 130, 246, 0.3));
}

.navbar h2 {
  font-weight: 600;
  color: #1a202c;
  margin: 0;
  font-size: 1.25rem;
  letter-spacing: -0.02em;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.dark .navbar h2 {
  background: linear-gradient(135deg, #60a5fa, #a78bfa);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.sidebar-toggle {
  display: none;
  background: none;
  border: none;
  font-size: 1.25rem;
  color: #6b7280;
  cursor: pointer;
  padding: 8px;
  border-radius: 6px;
  transition: all 0.2s ease;
}

.sidebar-toggle:hover {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
}

.dark .sidebar-toggle:hover {
  background: rgba(59, 130, 246, 0.2);
  color: #60a5fa;
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.greeting {
  font-weight: 500;
  color: #6b7280;
  font-size: 0.875rem;
}

.dark .greeting {
  color: #9ca3af;
}

.btn {
  padding: 8px 16px;
  border-radius: 8px;
  font-weight: 500;
  border: none;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 0.875rem;
  display: flex;
  align-items: center;
  gap: 6px;
}

.btn-theme {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.dark .btn-theme {
  background: rgba(59, 130, 246, 0.2);
  color: #60a5fa;
  border-color: rgba(59, 130, 246, 0.3);
}

.btn-theme:hover {
  background: rgba(59, 130, 246, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.dark .btn-theme:hover {
  background: rgba(59, 130, 246, 0.3);
}

.btn-logout {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
  border: 1px solid rgba(239, 68, 68, 0.2);
}

.dark .btn-logout {
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
  border-color: rgba(239, 68, 68, 0.3);
}

.btn-logout:hover {
  background: rgba(239, 68, 68, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.dark .btn-logout:hover {
  background: rgba(239, 68, 68, 0.25);
}

/* === 📦 Main Content === */
.content {
  margin-top: 64px;
  margin-left: 0;
  padding: 32px 24px;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 24px;
  transition: all 0.3s ease;
  position: relative;
  z-index: 1;
}

.content-expanded {
  margin-left: 0;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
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

.header-text h1 {
  font-size: 1.875rem;
  font-weight: 700;
  color: #1a202c;
  margin: 0 0 4px 0;
  letter-spacing: -0.02em;
  background: linear-gradient(135deg, #1a202c 0%, #3b82f6 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.dark .header-text h1 {
  background: linear-gradient(135deg, #e4e6eb 0%, #60a5fa 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.header-text p {
  color: #6b7280;
  font-size: 0.875rem;
  margin: 0;
}

.dark .header-text p {
  color: #9ca3af;
}

.header-date {
  display: flex;
  align-items: center;
  animation: fadeIn 0.8s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.date-box {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(10px);
  padding: 12px 16px;
  border-radius: 12px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.1);
  transition: all 0.3s ease;
}

.date-box:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(59, 130, 246, 0.2);
  border-color: rgba(59, 130, 246, 0.3);
}

.dark .date-box {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.15);
}

.dark .date-box:hover {
  box-shadow: 0 6px 16px rgba(59, 130, 246, 0.25);
  border-color: rgba(59, 130, 246, 0.4);
}

.date-day {
  font-size: 0.875rem;
  font-weight: 600;
  color: #3b82f6;
}

.dark .date-day {
  color: #60a5fa;
}

.date-full {
  font-size: 0.75rem;
  color: #6b7280;
  margin-top: 2px;
}

.dark .date-full {
  color: #9ca3af;
}

.widgets-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
  gap: 24px;
  animation: slideUp 0.8s ease;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.widget-wrapper {
  display: flex;
  justify-content: center;
  align-items: flex-start;
  min-height: 400px;
  animation: scaleIn 0.6s ease;
  animation-fill-mode: backwards;
}

.widget-wrapper:nth-child(1) {
  animation-delay: 0.1s;
}

.widget-wrapper:nth-child(2) {
  animation-delay: 0.2s;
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

/* === 📱 Responsive Design === */

@media (min-width: 1200px) {
  .sidebar {
    transform: translateX(0);
  }
  
  .content {
    margin-left: 260px;
  }
  
  .navbar {
    left: 260px;
  }
}

@media (min-width: 769px) and (max-width: 1199px) {
  .sidebar {
    transform: translateX(0);
    width: 240px;
  }
  
  .content {
    margin-left: 240px;
  }
  
  .widgets-grid {
    grid-template-columns: 1fr;
  }
  
  .navbar {
    left: 240px;
  }
  
  .sidebar-toggle {
    display: none;
  }
}

@media (max-width: 768px) {
  .sidebar {
    width: 260px;
    transform: translateX(-100%);
  }
  
  .sidebar-open {
    transform: translateX(0);
  }
  
  .sidebar-overlay {
    display: block;
  }
  
  .content {
    margin-left: 0;
    padding: 24px 16px;
  }
  
  .widgets-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
  
  .navbar {
    left: 0;
    padding: 0 16px;
  }
  
  .sidebar-toggle {
    display: block;
  }
  
  .header-text h1 {
    font-size: 1.5rem;
  }
  
  .date-box {
    padding: 8px 12px;
  }
}

@media (max-width: 480px) {
  .navbar {
    height: 56px;
  }
  
  .content {
    margin-top: 56px;
    padding: 20px 12px;
  }
  
  .greeting {
    display: none;
  }
  
  .btn {
    padding: 6px 12px;
    font-size: 0.8rem;
  }
  
  .btn-logout span {
    display: none;
  }
  
  .header-text h1 {
    font-size: 1.375rem;
  }
  
  .header-text p {
    font-size: 0.8rem;
  }
  
  .content-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  
  .date-box {
    align-self: flex-start;
  }
}
</style>