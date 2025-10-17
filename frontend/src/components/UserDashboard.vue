<template>
  <div class="dashboard">
    <h2>🌟 Smart Dashboard</h2>

    <div class="widgets">
      <!-- 🌦️ Weather Widget -->
      <div class="widget weather">
        <h3>🌦️ Weather</h3>
        <div class="input-group">
          <input v-model="city" placeholder="Enter city" />
          <button @click="fetchWeather">Get</button>
        </div>
        <div v-if="weather" class="weather-info">
          <p class="city">{{ weather.name }}: <strong>{{ weather.main.temp }}°C</strong></p>
          <p class="desc">{{ weather.weather[0].description }}</p>
        </div>
      </div>

      <!-- 📰 News Widget -->
      <div class="widget news">
        <h3>📰 Tech News</h3>
        <ul>
          <li v-for="n in news" :key="n.title">
            <a :href="n.url" target="_blank">{{ n.title }}</a>
          </li>
        </ul>
        <p v-if="news.length === 0" class="empty-msg">No news available.</p>
      </div>

      <!-- 📆 Google Calendar Widget -->
      <div class="widget google-calendar">
        <h3>📆 Google Calendar</h3>

        <div v-if="!connected" class="not-connected">
          <p>You have not connected Google Calendar.</p>
          <button @click="connectGoogle">Connect Google Calendar</button>
        </div>

        <div v-else>
          <h4>Upcoming Google Events</h4>
          <ul v-if="googleEvents.length > 0">
            <li v-for="event in googleEvents" :key="event.id">
              <strong>{{ event.summary || "No title" }}</strong><br />
              <small>{{ event.start?.dateTime || event.start?.date }}</small>
            </li>
          </ul>
          <p v-else class="empty-msg">No upcoming events 🎉</p>
          <button @click="fetchGoogleEvents" class="refresh-btn">Refresh Events</button>
        </div>
      </div>
    </div>

    <AppTimetable />
  </div>
</template>

<script>
import API from "../api/api";
import AppTimetable from "./AppTimetable.vue";

export default {
  components: { AppTimetable },
  data() {
    return {
      city: "Mumbai",
      weather: null,
      news: [],
      googleEvents: [],
      connected: false,
    };
  },
  mounted() {
    this.fetchWeather();
    this.fetchNews();
    this.checkGoogleConnection();

    window.addEventListener("message", (event) => {
      if (event.data === "google_connected") {
        this.connected = true;
        this.fetchGoogleEvents();
      }
    });
  },
  methods: {
    async fetchWeather() {
      try {
        const res = await API.get(`/weather/${this.city}`);
        this.weather = res.data;
      } catch (err) {
        console.error("Weather fetch error:", err);
      }
    },

    async fetchNews() {
      try {
        const res = await API.get("/news/");
        this.news = res.data;
      } catch (err) {
        console.error("News fetch error:", err);
      }
    },

    connectGoogle() {
      const token = localStorage.getItem("token");
      if (!token) {
        alert("You must log in first!");
        return;
      }

      const width = 500;
      const height = 600;
      const left = (screen.width - width) / 2;
      const top = (screen.height - height) / 2;

      const popup = window.open(
        `http://localhost:8000/calendar/google_login?token=${token}`,
        "GoogleAuth",
        `width=${width},height=${height},top=${top},left=${left}`
      );

      const timer = setInterval(() => {
        if (popup.closed) {
          clearInterval(timer);
          this.checkGoogleConnection();
        }
      }, 500);
    },

    async fetchGoogleEvents() {
      try {
        const res = await API.get("/calendar/events");
        this.googleEvents = res.data;
        this.connected = true;
      } catch (err) {
        console.error("Google events fetch error:", err);
        if (err.response && err.response.status === 401) {
          this.connected = false;
          this.googleEvents = [];
        }
      }
    },

    async checkGoogleConnection() {
      try {
        await this.fetchGoogleEvents();
      } catch {
        this.connected = false;
      }
    },
  },
};
</script>

<style scoped>
.dashboard {
  padding: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
}

h2 {
  font-size: 2rem;
  margin-bottom: 20px;
  color: #333;
  text-align: center;
}

.widgets {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  width: 100%;
}

.widget {
  background: #ffffff;
  border-radius: 15px;
  padding: 20px;
  box-shadow: 0 6px 12px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.widget:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
}

.widget h3 {
  margin-bottom: 15px;
  color: #444;
  font-size: 1.3rem;
}

.input-group {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}

.input-group input {
  flex: 1;
  padding: 8px 10px;
  border-radius: 6px;
  border: 1px solid #ccc;
  font-size: 0.95rem;
}

.input-group button {
  background: #007bff;
  color: white;
  border: none;
  border-radius: 6px;
  padding: 8px 15px;
  cursor: pointer;
  font-weight: 600;
}

.input-group button:hover {
  background: #0056b3;
}

.weather-info {
  margin-top: 10px;
}

.weather-info .city {
  font-size: 1.1rem;
  font-weight: 600;
}

.weather-info .desc {
  font-size: 0.95rem;
  color: #666;
}

.news ul,
.google-calendar ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.news li,
.google-calendar li {
  background: #f5f5f5;
  padding: 8px 12px;
  border-radius: 8px;
  margin-bottom: 6px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  transition: background 0.2s ease;
}

.news li a {
  text-decoration: none;
  color: #007bff;
  font-weight: 500;
}

.news li:hover,
.google-calendar li:hover {
  background: #e0f0ff;
}

.google-calendar h4 {
  margin-bottom: 10px;
}

.empty-msg {
  text-align: center;
  font-style: italic;
  color: #888;
  margin-top: 10px;
}

.refresh-btn {
  margin-top: 10px;
  background: #28a745;
  color: white;
  border: none;
  padding: 6px 12px;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
}

.refresh-btn:hover {
  background: #218838;
}

/* Responsive */
@media (max-width: 768px) {
  .widgets {
    grid-template-columns: 1fr;
  }
}
</style>
