<template>
  <div :class="['weather-page', { dark: effectiveDarkMode }, weatherClass]">
    <!-- Cosmic Background -->
    <div class="cosmic-background">
      <div class="star star-1"></div>
      <div class="star star-2"></div>
      <div class="star star-3"></div>
      <div class="glow-orb orb-1"></div>
    </div>

    <!-- Animated Weather Background -->
    <div class="weather-animation">
      <div v-if="weatherType === 'sunny'" class="sun-rays">
        <div class="ray ray-1"></div>
        <div class="ray ray-2"></div>
        <div class="ray ray-3"></div>
        <div class="ray ray-4"></div>
      </div>
      <div v-if="weatherType === 'rainy'" class="rain-container">
        <div class="raindrop" v-for="i in 20" :key="i" :style="rainStyle(i)"></div>
      </div>
      <div v-if="weatherType === 'cloudy'" class="clouds">
        <div class="cloud cloud-1"></div>
        <div class="cloud cloud-2"></div>
        <div class="cloud cloud-3"></div>
      </div>
      <div v-if="weatherType === 'snowy'" class="snow-container">
        <div class="snowflake" v-for="i in 30" :key="i" :style="snowStyle(i)">❄</div>
      </div>
    </div>

    <div class="container">
      <!-- Page Header -->
      <div class="page-header">
        <div class="header-content">
          <div class="header-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"></path>
            </svg>
          </div>
          <div>
            <h1>Weather Forecast</h1>
            <p>Get real-time weather updates and personalized advice</p>
          </div>
        </div>
      </div>

      <!-- Search Card -->
      <div class="search-card">
        <div class="search-container">
          <input 
            v-model="city" 
            placeholder="Enter city name..." 
            @keyup.enter="fetchWeather"
            class="search-input"
          />
          <button @click="fetchWeather" class="search-btn">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="11" cy="11" r="8"></circle>
              <path d="m21 21-4.35-4.35"></path>
            </svg>
            Search
          </button>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>Fetching weather data...</p>
      </div>

      <!-- Error State -->
      <div v-else-if="error" class="error-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="12" cy="12" r="10"></circle>
          <line x1="12" y1="8" x2="12" y2="12"></line>
          <line x1="12" y1="16" x2="12.01" y2="16"></line>
        </svg>
        <h3>Unable to fetch weather</h3>
        <p>{{ error }}</p>
      </div>

      <!-- Weather Display -->
      <div v-else-if="weather" class="weather-content">
        <!-- Main Weather Card -->
        <div class="main-weather-card">
          <div class="location-info">
            <div class="location-icon">📍</div>
            <div>
              <h2>{{ weather.name }}, {{ weather.sys.country }}</h2>
              <p class="current-time">{{ currentTime }}</p>
            </div>
          </div>

          <div class="weather-display">
            <div class="weather-icon-large">
              {{ getWeatherEmoji(weather.weather[0].main) }}
            </div>
            <div class="temperature-main">
              <span class="temp-value">{{ Math.round(weather.main.temp) }}</span>
              <span class="temp-unit">°C</span>
            </div>
            <div class="weather-description">{{ weather.weather[0].description }}</div>
          </div>

          <div class="weather-stats">
            <div class="stat-item">
              <div class="stat-icon">💨</div>
              <div class="stat-info">
                <span class="stat-label">Wind</span>
                <span class="stat-value">{{ weather.wind.speed }} m/s</span>
              </div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">💧</div>
              <div class="stat-info">
                <span class="stat-label">Humidity</span>
                <span class="stat-value">{{ weather.main.humidity }}%</span>
              </div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">🌡️</div>
              <div class="stat-info">
                <span class="stat-label">Feels Like</span>
                <span class="stat-value">{{ Math.round(weather.main.feels_like) }}°C</span>
              </div>
            </div>
            <div class="stat-item">
              <div class="stat-icon">👁️</div>
              <div class="stat-info">
                <span class="stat-label">Visibility</span>
                <span class="stat-value">{{ (weather.visibility / 1000).toFixed(1) }} km</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Advice Cards Grid -->
        <div class="advice-grid">
          <!-- Going Out Advice -->
          <div class="advice-card clothing-advice">
            <div class="advice-header">
              <div class="advice-icon">👔</div>
              <h3>What to Wear</h3>
            </div>
            <div class="advice-content">
              <p>{{ clothingAdvice }}</p>
            </div>
          </div>

          <!-- Items to Carry -->
          <div class="advice-card items-advice">
            <div class="advice-header">
              <div class="advice-icon">🎒</div>
              <h3>Items to Carry</h3>
            </div>
            <div class="advice-content">
              <ul>
                <li v-for="(item, index) in itemsToCarry" :key="index">{{ item }}</li>
              </ul>
            </div>
          </div>

          <!-- Skin Care -->
          <div class="advice-card skincare-advice">
            <div class="advice-header">
              <div class="advice-icon">💆</div>
              <h3>Skin Care Tips</h3>
            </div>
            <div class="advice-content">
              <p>{{ skinCareAdvice }}</p>
            </div>
          </div>

          <!-- Activity Suggestion -->
          <div class="advice-card activity-advice">
            <div class="advice-header">
              <div class="advice-icon">🎯</div>
              <h3>Activity Suggestion</h3>
            </div>
            <div class="advice-content">
              <p>{{ activityAdvice }}</p>
            </div>
          </div>
        </div>

        <!-- Additional Info Card -->
        <div class="additional-info-card">
          <div class="info-row">
            <div class="info-item">
              <span class="info-label">Sunrise</span>
              <span class="info-value">🌅 {{ formatTime(weather.sys.sunrise) }}</span>
            </div>
            <div class="info-item">
              <span class="info-label">Sunset</span>
              <span class="info-value">🌇 {{ formatTime(weather.sys.sunset) }}</span>
            </div>
          </div>
          <div class="info-row">
            <div class="info-item">
              <span class="info-label">Pressure</span>
              <span class="info-value">{{ weather.main.pressure }} hPa</span>
            </div>
            <div class="info-item">
              <span class="info-label">Min / Max</span>
              <span class="info-value">{{ Math.round(weather.main.temp_min) }}° / {{ Math.round(weather.main.temp_max) }}°</span>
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
      weather: null,
      city: "Mumbai",
      loading: false,
      error: null,
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
      currentTime: '',
    };
  },

  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    },

    weatherClass() {
      if (!this.weather) return '';
      const main = this.weather.weather[0].main.toLowerCase();
      return `weather-${main}`;
    },

    weatherType() {
      if (!this.weather) return '';
      const main = this.weather.weather[0].main.toLowerCase();
      if (main.includes('clear')) return 'sunny';
      if (main.includes('rain') || main.includes('drizzle')) return 'rainy';
      if (main.includes('cloud')) return 'cloudy';
      if (main.includes('snow')) return 'snowy';
      return 'cloudy';
    },

    clothingAdvice() {
      if (!this.weather) return '';
      const temp = this.weather.main.temp;
      
      if (temp >= 35) {
        return "It's scorching hot! Wear light, breathable cotton clothes in light colors. Loose-fitting clothes help with air circulation.";
      } else if (temp >= 28) {
        return "Hot weather ahead. Cotton or linen clothes are perfect. Opt for shorts, t-shirts, and comfortable sandals.";
      } else if (temp >= 20) {
        return "Pleasant weather! Light jeans with a t-shirt or casual shirt works great. A light jacket for evening.";
      } else if (temp >= 15) {
        return "Mild and cool. Wear a light sweater or jacket. Long pants and closed shoes recommended.";
      } else if (temp >= 5) {
        return "Cold weather! Layer up with a warm jacket, sweater, scarf, and gloves. Thermal wear is a good idea.";
      } else {
        return "Freezing temperatures! Heavy winter coat, thermal layers, warm boots, gloves, and a beanie are essential.";
      }
    },

    itemsToCarry() {
      if (!this.weather) return [];
      const items = [];
      const temp = this.weather.main.temp;
      const desc = this.weather.weather[0].main.toLowerCase();

      // Temperature-based items
      if (temp >= 30) {
        items.push("💧 Water bottle (stay hydrated)");
        items.push("🕶️ Sunglasses");
        items.push("🧢 Cap or hat");
      } else if (temp < 15) {
        items.push("🧤 Gloves");
        items.push("🧣 Scarf");
      }

      // Weather-based items
      if (desc.includes('rain')) {
        items.push("☔ Umbrella");
        items.push("🥾 Waterproof shoes");
      }
      
      if (desc.includes('snow')) {
        items.push("🥾 Snow boots");
        items.push("🧤 Waterproof gloves");
      }

      // Always useful items
      items.push("🎒 Small backpack");
      items.push("📱 Fully charged phone");

      return items;
    },

    skinCareAdvice() {
      if (!this.weather) return '';
      const temp = this.weather.main.temp;
      const humidity = this.weather.main.humidity;
      const desc = this.weather.weather[0].main.toLowerCase();

      let advice = '';

      if (temp >= 30) {
        advice = "Apply SPF 50+ sunscreen every 2 hours. Use a light, oil-free moisturizer. ";
      } else if (temp >= 20) {
        advice = "Apply SPF 30+ sunscreen. Use a hydrating moisturizer. ";
      } else if (temp < 15) {
        advice = "Use a rich moisturizer to prevent dry skin. Apply lip balm frequently. ";
      }

      if (humidity < 40) {
        advice += "Low humidity - use extra moisturizer and drink plenty of water.";
      } else if (humidity > 70) {
        advice += "High humidity - use lightweight, non-comedogenic products.";
      }

      if (desc.includes('clear') && temp > 25) {
        advice += " Avoid direct sun exposure between 11 AM - 3 PM.";
      }

      return advice;
    },

    activityAdvice() {
      if (!this.weather) return '';
      const temp = this.weather.main.temp;
      const desc = this.weather.weather[0].main.toLowerCase();

      if (desc.includes('rain')) {
        return "Great day for indoor activities! Visit a museum, catch a movie, or enjoy a cozy café.";
      } else if (desc.includes('snow')) {
        return "Perfect for winter sports! Try skiing, snowboarding, or build a snowman!";
      } else if (temp >= 35) {
        return "Stay indoors during peak heat. Early morning or evening walks are better.";
      } else if (temp >= 25 && desc.includes('clear')) {
        return "Ideal for outdoor activities! Go for a hike, picnic, or visit the beach.";
      } else if (temp >= 15 && temp < 25) {
        return "Perfect weather for exploring! Walking tours, outdoor sports, or cycling recommended.";
      } else if (temp < 15) {
        return "Bundle up and enjoy winter activities! Ice skating, hot chocolate runs, or cozy indoor games.";
      }
      
      return "Moderate weather - great for any outdoor or indoor activities!";
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    }
  },

  methods: {
    async fetchWeather() {
      if (!this.city.trim()) {
        this.error = "Please enter a city name";
        return;
      }

      this.loading = true;
      this.error = null;

      try {
        const res = await API.get(`/weather/${this.city}`);
        this.weather = res.data;
        this.updateTime();
      } catch (err) {
        console.error("Weather fetch error:", err);
        this.error = "City not found. Please check the spelling and try again.";
        this.weather = null;
      } finally {
        this.loading = false;
      }
    },

    getWeatherEmoji(condition) {
      const emojis = {
        'Clear': '☀️',
        'Clouds': '☁️',
        'Rain': '🌧️',
        'Drizzle': '🌦️',
        'Thunderstorm': '⛈️',
        'Snow': '❄️',
        'Mist': '🌫️',
        'Fog': '🌫️',
        'Haze': '🌫️',
      };
      return emojis[condition] || '🌤️';
    },

    formatTime(timestamp) {
      const date = new Date(timestamp * 1000);
      return date.toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit',
        hour12: true 
      });
    },

    updateTime() {
      const now = new Date();
      this.currentTime = now.toLocaleString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    },

    rainStyle(index) {
      console.log(index)
      return {
        left: `${Math.random() * 100}%`,
        animationDelay: `${Math.random() * 2}s`,
        animationDuration: `${0.5 + Math.random() * 0.5}s`
      };
    },

    snowStyle(index) {
      console.log(index)
      return {
        left: `${Math.random() * 100}%`,
        animationDelay: `${Math.random() * 5}s`,
        animationDuration: `${5 + Math.random() * 5}s`,
        fontSize: `${10 + Math.random() * 10}px`
      };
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
    this.fetchWeather();
    this.updateTime();
    setInterval(this.updateTime, 60000);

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
}
</script>

<style scoped>
.weather-page {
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

/* Dynamic weather backgrounds */
.weather-page.weather-clear {
  background: linear-gradient(135deg, #fef3c7 0%, #fde68a 50%, #fcd34d 100%);
}

.dark.weather-clear {
  background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
}

.weather-page.weather-rain {
  background: linear-gradient(135deg, #cbd5e1 0%, #94a3b8 100%);
}

.dark.weather-rain {
  background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
}

.weather-page.weather-clouds {
  background: linear-gradient(135deg, #e2e8f0 0%, #cbd5e1 100%);
}

.weather-page.weather-snow {
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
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

/* Weather Animations */
.weather-animation {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  pointer-events: none;
  z-index: 1;
  overflow: hidden;
}

/* Sun Rays */
.sun-rays {
  position: absolute;
  top: 10%;
  right: 10%;
  width: 200px;
  height: 200px;
}

.ray {
  position: absolute;
  width: 4px;
  height: 100px;
  background: linear-gradient(180deg, #fbbf24, transparent);
  top: 50%;
  left: 50%;
  transform-origin: 0 0;
  animation: rotate-ray 4s linear infinite;
  opacity: 0.6;
}

.ray-1 { transform: rotate(0deg); }
.ray-2 { transform: rotate(90deg); }
.ray-3 { transform: rotate(180deg); }
.ray-4 { transform: rotate(270deg); }

@keyframes rotate-ray {
  to { transform: rotate(360deg); }
}

/* Rain */
.rain-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.raindrop {
  position: absolute;
  width: 2px;
  height: 20px;
  background: linear-gradient(180deg, #60a5fa, transparent);
  animation: fall linear infinite;
}

@keyframes fall {
  to {
    transform: translateY(100vh);
  }
}

/* Clouds */
.clouds {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.cloud {
  position: absolute;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 100px;
  animation: float-cloud 20s linear infinite;
}

.cloud::before,
.cloud::after {
  content: '';
  position: absolute;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 100px;
}

.cloud-1 {
  width: 100px;
  height: 40px;
  top: 20%;
  left: -100px;
}

.cloud-1::before {
  width: 50px;
  height: 50px;
  top: -25px;
  left: 10px;
}

.cloud-1::after {
  width: 60px;
  height: 30px;
  top: -15px;
  right: 10px;
}

.cloud-2 {
  width: 80px;
  height: 35px;
  top: 40%;
  left: -80px;
  animation-delay: 5s;
  animation-duration: 25s;
}

.cloud-3 {
  width: 120px;
  height: 45px;
  top: 60%;
  left: -120px;
  animation-delay: 10s;
  animation-duration: 30s;
}

@keyframes float-cloud {
  to {
    transform: translateX(calc(100vw + 200px));
  }
}

/* Snow */
.snow-container {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.snowflake {
  position: absolute;
  top: -10%;
  color: #e0f2fe;
  animation: fall-snow linear infinite;
  opacity: 0.8;
}

@keyframes fall-snow {
  to {
    transform: translateY(110vh) rotate(360deg);
  }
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

/* Search Card */
.search-card {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 24px;
  margin-bottom: 32px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  animation: scaleIn 0.6s ease;
}

.dark .search-card {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.2);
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

.search-container {
  display: flex;
  gap: 12px;
  max-width: 600px;
  margin: 0 auto;
}

.search-input {
  flex: 1;
  padding: 14px 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 12px;
  font-size: 1rem;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  transition: all 0.3s ease;
}

.search-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.dark .search-input {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.search-btn {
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
}

.search-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(59, 130, 246, 0.4);
}

/* Loading & Error States */
.loading-state,
.error-state {
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .loading-state,
.dark .error-state {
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

.error-state svg {
  opacity: 0.3;
  margin-bottom: 16px;
  color: #dc2626;
}

.error-state h3 {
  font-size: 1.25rem;
  margin-bottom: 8px;
  color: #1a202c;
}

.dark .error-state h3 {
  color: #e4e6eb;
}

/* Weather Content */
.weather-content {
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

/* Main Weather Card */
.main-weather-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 32px;
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.12);
}

.dark .main-weather-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.location-info {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 32px;
}

.location-icon {
  font-size: 2rem;
}

.location-info h2 {
  font-size: 1.75rem;
  font-weight: 700;
  margin: 0;
  color: #1a202c;
}

.dark .location-info h2 {
  color: #e4e6eb;
}

.current-time {
  color: #6b7280;
  font-size: 0.875rem;
  margin: 4px 0 0 0;
}

.dark .current-time {
  color: #9ca3af;
}

.weather-display {
  text-align: center;
  padding: 32px 0;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .weather-display {
  border-color: rgba(59, 130, 246, 0.2);
}

.weather-icon-large {
  font-size: 8rem;
  margin-bottom: 16px;
  animation: bounce 2s ease-in-out infinite;
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.temperature-main {
  display: flex;
  align-items: flex-start;
  justify-content: center;
  gap: 8px;
  margin-bottom: 12px;
}

.temp-value {
  font-size: 5rem;
  font-weight: 700;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1;
}

.temp-unit {
  font-size: 2rem;
  color: #6b7280;
  margin-top: 12px;
}

.dark .temp-unit {
  color: #9ca3af;
}

.weather-description {
  font-size: 1.25rem;
  color: #6b7280;
  text-transform: capitalize;
  font-weight: 500;
}

.dark .weather-description {
  color: #9ca3af;
}

.weather-stats {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 20px;
  margin-top: 32px;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px;
  background: rgba(59, 130, 246, 0.05);
  border-radius: 12px;
  transition: all 0.3s ease;
}

.stat-item:hover {
  background: rgba(59, 130, 246, 0.1);
  transform: translateY(-2px);
}

.dark .stat-item {
  background: rgba(59, 130, 246, 0.1);
}

.dark .stat-item:hover {
  background: rgba(59, 130, 246, 0.15);
}

.stat-icon {
  font-size: 2rem;
}

.stat-info {
  display: flex;
  flex-direction: column;
}

.stat-label {
  font-size: 0.75rem;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-weight: 600;
}

.dark .stat-label {
  color: #9ca3af;
}

.stat-value {
  font-size: 1.125rem;
  font-weight: 700;
  color: #1a202c;
}

.dark .stat-value {
  color: #e4e6eb;
}

/* Advice Grid */
.advice-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
}

.advice-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  transition: all 0.3s ease;
}

.advice-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.15);
}

.dark .advice-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.advice-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.advice-icon {
  font-size: 2rem;
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(59, 130, 246, 0.1);
  border-radius: 12px;
}

.dark .advice-icon {
  background: rgba(59, 130, 246, 0.2);
}

.advice-header h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0;
  color: #1a202c;
}

.dark .advice-header h3 {
  color: #e4e6eb;
}

.advice-content {
  color: #4b5563;
  line-height: 1.6;
  font-size: 0.9375rem;
}

.dark .advice-content {
  color: #9ca3af;
}

.advice-content ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.advice-content li {
  padding: 8px 0;
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.advice-content li:last-child {
  border-bottom: none;
}

.dark .advice-content li {
  border-color: rgba(59, 130, 246, 0.2);
}

/* Colored advice cards */
.clothing-advice {
  border-left: 4px solid #3b82f6;
}

.items-advice {
  border-left: 4px solid #8b5cf6;
}

.skincare-advice {
  border-left: 4px solid #ec4899;
}

.activity-advice {
  border-left: 4px solid #10b981;
}

/* Additional Info Card */
.additional-info-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 24px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
}

.dark .additional-info-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.3);
}

.info-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  padding: 16px 0;
}

.info-row:not(:last-child) {
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .info-row:not(:last-child) {
  border-color: rgba(59, 130, 246, 0.2);
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.info-label {
  font-size: 0.75rem;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-weight: 600;
}

.dark .info-label {
  color: #9ca3af;
}

.info-value {
  font-size: 1rem;
  font-weight: 600;
  color: #1a202c;
}

.dark .info-value {
  color: #e4e6eb;
}

/* Responsive */
@media (max-width: 768px) {
  .weather-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .search-container {
    flex-direction: column;
  }

  .main-weather-card {
    padding: 24px 20px;
  }

  .weather-icon-large {
    font-size: 6rem;
  }

  .temp-value {
    font-size: 4rem;
  }

  .temp-unit {
    font-size: 1.5rem;
  }

  .weather-stats {
    grid-template-columns: repeat(2, 1fr);
  }

  .advice-grid {
    grid-template-columns: 1fr;
  }

  .info-row {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .location-info h2 {
    font-size: 1.25rem;
  }

  .weather-icon-large {
    font-size: 5rem;
  }

  .temp-value {
    font-size: 3rem;
  }

  .weather-stats {
    grid-template-columns: 1fr;
  }
}
</style>