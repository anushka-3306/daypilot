<template>
  <div class="widget weather">
    <h3>🌦️ Weather</h3>

    <!-- Input for city -->
    <div class="input-group">
      <input v-model="city" placeholder="Enter city" />
      <button @click="fetchWeather">Get</button>
    </div>

    <!-- Weather Info -->
    <div v-if="weather" class="weather-info">
      <p class="city">
        {{ weather.name }}: 
        <strong>{{ weather.main.temp }}°C</strong>
      </p>
      <p class="desc">{{ weather.weather[0].description }}</p>
      <p class="advice" v-if="advice">{{ advice }}</p>
    </div>

    <!-- Loading / Error -->
    <p v-else class="empty-msg">Fetching weather...</p>
  </div>
</template>

<script>
import API from '@/api/api';

export default {
  data() {
    return {
      weather: null,
      city: "Mumbai",
      advice: "",
    };
  },
  methods: {
    async fetchWeather() {
      try {
        const res = await API.get(`/weather/${this.city}`);
        this.weather = res.data;
        this.generateAdvice();
      } catch (err) {
        console.error("Weather fetch error:", err);
        this.weather = null;
        this.advice = "Unable to fetch weather. Try again.";
      }
    },

    // Generate personalized advice based on temperature
    generateAdvice() {
      if (!this.weather) return;
      const temp = this.weather.main.temp;
      const desc = this.weather.weather[0].main.toLowerCase();

      if (temp >= 35) {
        this.advice = "🔥 It's really hot! Wear light clothes, stay hydrated, and use sunscreen.";
      } else if (temp >= 25) {
        this.advice = "☀️ Warm weather. Light clothes are perfect, maybe sunglasses too.";
      } else if (temp >= 15) {
        this.advice = "🌤️ Mild weather. A light jacket or sweater is recommended.";
      } else if (temp >= 5) {
        this.advice = "🧥 Cool weather. Wear warm clothes and maybe a scarf.";
      } else {
        this.advice = "❄️ Freezing! Bundle up, wear gloves, and keep warm!";
      }

      // Add additional advice for rain
      if (desc.includes("rain")) {
        this.advice += " 🌧️ Don't forget an umbrella!";
      } else if (desc.includes("snow")) {
        this.advice += " ❄️ Be careful, roads may be slippery.";
      }
    },
  },
  mounted() {
    this.fetchWeather();
  },
};
</script>

<style scoped>
/* 🌦️ Weather Widget */
.weather {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 25px;
  max-width: 500px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.dark .weather {
  background: rgba(30, 30, 30, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.weather h3 {
  font-size: 1.5rem;
  margin-bottom: 20px;
  font-weight: 600;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.input-group {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
}

.input-group input {
  flex: 1;
  padding: 10px 14px;
  border-radius: 12px;
  border: 1.5px solid #ccc;
  font-size: 1rem;
  transition: border 0.3s, box-shadow 0.3s;
}

.input-group input:focus {
  outline: none;
  border-color: #6366f1;
  box-shadow: 0 0 5px rgba(99, 102, 241, 0.5);
}

.input-group button {
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: #fff;
  border: none;
  padding: 10px 16px;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.25s ease;
}

.input-group button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(99, 102, 241, 0.3);
}

.weather-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.city {
  font-size: 1.2rem;
  font-weight: 600;
}

.desc {
  font-style: italic;
  color: #555;
}

.advice {
  margin-top: 12px;
  padding: 10px;
  border-radius: 12px;
  background: linear-gradient(135deg, #fcd34d, #fbbf24);
  font-weight: 500;
  color: #111;
}

.dark .desc {
  color: #ccc;
}

.dark .advice {
  background: linear-gradient(135deg, #f59e0b, #d97706);
  color: #fff;
}

.empty-msg {
  text-align: center;
  font-style: italic;
  color: #888;
}
</style>
