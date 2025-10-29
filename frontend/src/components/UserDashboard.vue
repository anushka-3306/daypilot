<template>
  <div :class="['dashboard', { dark: isDarkMode }]">
    <!-- 🔹 Navbar -->
    <nav class="navbar">
      <h2>DayPilot Smart Dashboard</h2>
      <div class="nav-actions">
        <span class="greeting">{{ greetingMessage }}</span>
        <button class="btn btn-outline-secondary" @click="toggleTheme">
          {{ isDarkMode ? '☀️ Light' : '🌙 Dark' }}
        </button>
        <button class="btn btn-outline-danger" @click="logout">Logout</button>
      </div>
    </nav>

    <!-- 🔹 Sidebar -->
    <aside class="sidebar">
      <router-link to="/dashboard" class="nav-link">🏠 Home</router-link>
      <router-link to="/dashboard/timetable" class="nav-link">⌚ Timetable</router-link>
      <router-link to="/dashboard/weather" class="nav-link">🌦️ Weather</router-link>
      <router-link to="/dashboard/news" class="nav-link">📰 News</router-link>
      <router-link to="/dashboard/calendar" class="nav-link">📆 Calendar</router-link>
      <router-link to="/dashboard/chatbot" class="nav-link">🤖 AI ChatBot</router-link>
      <router-link to="/dashboard/notes" class="nav-link">📝 Notes</router-link>
      <router-link to="/dashboard/reminders" class="nav-link">⏰ Reminders</router-link>
      <router-link to="/dashboard/settings" class="nav-link">⚙️ Settings</router-link>
    </aside>

    <!-- 🔹 Main Content Area -->
    <main class="content">
  <!-- Center the timetable card -->
  <div class="widget-wrapper">
    <AppTimetable :isDarkMode="isDarkMode"/>
  </div>
</main>
  </div>
</template>


<script>

import AppTimetable from "./AppTimetable.vue";
export default {
  components:{AppTimetable},
  
  data() {
    return {
      
      
      
      
      
      isDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    };
  },
  computed: {
    greetingMessage() {
      const hrs = new Date().getHours();
      if (hrs < 12) return "Good Morning!";
      if (hrs < 18) return "Good Afternoon!";
      return "Good Evening!";
    },
  },
  
    
    
  methods: {
   

   

   

   
    

    toggleTheme() {
      this.isDarkMode = !this.isDarkMode;
      localStorage.setItem("darkMode", this.isDarkMode);
    },

    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("privacyMode");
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
  background: linear-gradient(135deg, #f3f4f6, #e8ecf1);
  color: #2c2c2c;
  transition: all 0.4s ease;
  font-family: 'Inter', sans-serif;
}

.dark {
  background: linear-gradient(135deg, #0d0d0d, #1c1c1c);
  color: #f5f5f5;
}

/* === 🧭 Sidebar === */
.sidebar {
  width: 230px;
  background: rgba(255, 255, 255, 0.75);
  backdrop-filter: blur(12px);
  border-right: 1px solid rgba(255, 255, 255, 0.25);
  padding: 30px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  transition: all 0.3s ease;
}

.dark .sidebar {
  background: rgba(30, 30, 30, 0.8);
  border-color: rgba(255, 255, 255, 0.1);
}

.sidebar .nav-link {
  display: block;
  padding: 12px 15px;
  border-radius: 12px;
  color: inherit;
  font-weight: 500;
  text-decoration: none;
  transition: all 0.25s ease-in-out;
}

.sidebar .nav-link:hover {
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: #fff;
  transform: translateX(4px);
  box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
}

.router-link-active {
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: white;
  box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
}

/* === 🧩 Navbar === */
.navbar {
  position: fixed;
  top: 0;
  left: 230px;
  right: 0;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 25px;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(0, 0, 0, 0.05);
  z-index: 50;
  transition: all 0.3s ease;
}

.dark .navbar {
  background: rgba(30, 30, 30, 0.85);
  border-color: rgba(255, 255, 255, 0.1);
}

.navbar h2 {
  font-weight: 600;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.nav-actions .btn {
  padding: 6px 12px;
  font-size: 14px;
  border-radius: 10px;
  transition: all 0.25s ease;
}

.nav-actions .btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

/* === 📦 Widgets Grid === */
.widgets {
  margin-top: 90px;
  margin-left: 250px;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 24px;
  padding: 25px;
}

/* === 📱 Responsive === */
@media (max-width: 900px) {
  .sidebar {
    display: none;
  }
  .navbar {
    left: 0;
  }
  .widgets {
    margin-left: 0;
    margin-top: 80px;
  }
}
/* Main Content Area next to sidebar */
/* Content area next to sidebar and below navbar */
.content {
  margin-top: 90px;   /* below navbar */
  margin-left: 250px; /* next to sidebar */
  padding: 25px;
  display: flex;
  justify-content: center; /* center horizontally */
}

/* Optional: limit width of timetable card for better readability */
.widget-wrapper {
  width: 100%;
  max-width: 700px; /* timetable card won't stretch too wide */
}


</style>
