<template>
  <div :class="['analytics-page', { dark: effectiveDarkMode }]">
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
              <line x1="12" y1="20" x2="12" y2="10"></line>
              <line x1="18" y1="20" x2="18" y2="4"></line>
              <line x1="6" y1="20" x2="6" y2="16"></line>
            </svg>
          </div>
          <div>
            <h1>Habit Analytics</h1>
            <p>Track your progress and build better habits</p>
          </div>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>Loading your analytics...</p>
      </div>

      <!-- Analytics Content -->
      <div v-else-if="analytics" class="analytics-content">
        <!-- Summary Stats -->
        <div class="stats-overview">
          <div class="stat-card">
            <div class="stat-icon fire">
              <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"></path>
              </svg>
            </div>
            <div class="stat-info">
              <span class="stat-label">Today's Progress</span>
              <span class="stat-value">{{ analytics.completed_today }}/{{ analytics.total_habits }}</span>
              <span class="stat-desc">{{ todayPercentage }}% complete</span>
            </div>
          </div>

          <div class="stat-card">
            <div class="stat-icon trophy">
              <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"></path>
                <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"></path>
                <path d="M4 22h16"></path>
                <path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"></path>
                <path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"></path>
                <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"></path>
              </svg>
            </div>
            <div class="stat-info">
              <span class="stat-label">Best Streak</span>
              <span class="stat-value">{{ bestStreak }} days</span>
              <span class="stat-desc">{{ longestHabitName }}</span>
            </div>
          </div>

          <div class="stat-card">
            <div class="stat-icon calendar">
              <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                <line x1="16" y1="2" x2="16" y2="6"></line>
                <line x1="8" y1="2" x2="8" y2="6"></line>
                <line x1="3" y1="10" x2="21" y2="10"></line>
              </svg>
            </div>
            <div class="stat-info">
              <span class="stat-label">Weekly Rate</span>
              <span class="stat-value">{{ analytics.weekly_completion_rate.toFixed(0) }}%</span>
              <span class="stat-desc">{{ getWeeklyInsight() }}</span>
            </div>
          </div>

          <div class="stat-card">
            <div class="stat-icon target">
              <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"></circle>
                <circle cx="12" cy="12" r="6"></circle>
                <circle cx="12" cy="12" r="2"></circle>
              </svg>
            </div>
            <div class="stat-info">
              <span class="stat-label">Total Habits</span>
              <span class="stat-value">{{ analytics.total_habits }}</span>
              <span class="stat-desc">Active tracking</span>
            </div>
          </div>
        </div>

        <!-- Personalized Insight Card -->
        <div class="insight-card">
          <div class="insight-icon">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 2v20m10-10H2"></path>
            </svg>
          </div>
          <div class="insight-content">
            <h3>{{ insightTitle }}</h3>
            <p>{{ insightMessage }}</p>
          </div>
        </div>

        <!-- Charts Grid -->
        <div class="charts-grid">
          <!-- Completion Overview (Donut) -->
          <div class="chart-card large">
            <div class="chart-header">
              <h3>Daily Completion</h3>
              <p>Today's habit completion status</p>
            </div>
            <div class="chart-container">
              <canvas ref="summaryChart"></canvas>
              <div class="chart-center-text">
                <span class="center-value">{{ todayPercentage }}%</span>
                <span class="center-label">Complete</span>
              </div>
            </div>
            <div class="chart-footer">
              <div class="legend-item">
                <span class="legend-dot completed"></span>
                <span>Completed: {{ analytics.completed_today }}</span>
              </div>
              <div class="legend-item">
                <span class="legend-dot remaining"></span>
                <span>Remaining: {{ analytics.total_habits - analytics.completed_today }}</span>
              </div>
            </div>
          </div>

          <!-- Weekly Progress (Bar) -->
          <div class="chart-card">
            <div class="chart-header">
              <h3>Weekly Progress</h3>
              <p>Your consistency this week</p>
            </div>
            <div class="chart-container">
              <canvas ref="weeklyChart"></canvas>
            </div>
            <div class="chart-insight">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
              </svg>
              <span>{{ getWeeklyTrend() }}</span>
            </div>
          </div>

          <!-- Habit Streaks (Horizontal Bar) -->
          <div class="chart-card wide">
            <div class="chart-header">
              <h3>Current Streaks</h3>
              <p>Consecutive days of completion</p>
            </div>
            <div class="chart-container streaks">
              <canvas ref="streakChart"></canvas>
            </div>
            <div class="chart-insight">
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"></path>
              </svg>
              <span>Keep the momentum going! {{ bestStreak }} day streak is impressive.</span>
            </div>
          </div>
        </div>

        <!-- Motivational Tips -->
        <div class="tips-section">
          <h3>
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"></circle>
              <path d="m9 12 2 2 4-4"></path>
            </svg>
            Tips for Success
          </h3>
          <div class="tips-grid">
            <div class="tip-card">
              <div class="tip-number">01</div>
              <p>Start small - consistency beats intensity every time</p>
            </div>
            <div class="tip-card">
              <div class="tip-number">02</div>
              <p>Track your habits at the same time each day</p>
            </div>
            <div class="tip-card">
              <div class="tip-number">03</div>
              <p>Celebrate small wins to build momentum</p>
            </div>
            <div class="tip-card">
              <div class="tip-number">04</div>
              <p>Don't break the chain - aim for streaks</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import API from "@/api/api";
import {
  Chart,
  ArcElement,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
  Title,
  BarController,
  DoughnutController
} from "chart.js";

Chart.register(
  ArcElement,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
  Title,
  BarController,
  DoughnutController
);

export default {
  props: ['isDarkMode'],
  data() {
    return {
      analytics: null,
      loading: true,
      charts: {},
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    };
  },

  computed: {
    effectiveDarkMode() {
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    },

    todayPercentage() {
      if (!this.analytics || this.analytics.total_habits === 0) return 0;
      return Math.round((this.analytics.completed_today / this.analytics.total_habits) * 100);
    },

    bestStreak() {
      if (!this.analytics || !this.analytics.streaks) return 0;
      const streaks = Object.values(this.analytics.streaks);
      return streaks.length > 0 ? Math.max(...streaks) : 0;
    },

    longestHabitName() {
      if (!this.analytics || !this.analytics.streaks) return 'N/A';
      const streaks = this.analytics.streaks;
      const maxStreak = Math.max(...Object.values(streaks));
      const habitName = Object.keys(streaks).find(key => streaks[key] === maxStreak);
      return habitName || 'N/A';
    },

    insightTitle() {
      const rate = this.analytics?.weekly_completion_rate || 0;
      if (rate >= 80) return "🌟 Outstanding Performance!";
      if (rate >= 60) return "💪 Great Progress!";
      if (rate >= 40) return "📈 Keep Building Momentum!";
      return "🚀 Ready to Level Up?";
    },

    insightMessage() {
      const rate = this.analytics?.weekly_completion_rate || 0;
      const completed = this.analytics?.completed_today || 0;
      const total = this.analytics?.total_habits || 0;

      if (rate >= 80) {
        return `You're crushing it! With ${rate.toFixed(0)}% completion this week, you're building incredible consistency. Keep up this amazing momentum!`;
      } else if (rate >= 60) {
        return `You've completed ${completed} out of ${total} habits today. You're on the right track - just a little more effort to reach excellence!`;
      } else if (rate >= 40) {
        return `${rate.toFixed(0)}% weekly completion shows you're making progress. Small consistent actions lead to big results. You've got this!`;
      } else {
        return `Every journey starts with a single step. Focus on completing just one more habit today. Progress, not perfection!`;
      }
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
      this.updateChartColors();
    }
  },

  methods: {
    async fetchAnalytics() {
      try {
        const res = await API.get("/habits/analytics");
        this.analytics = res.data;
      } catch (err) {
        console.error("Error fetching analytics:", err);
      } finally {
        this.loading = false;
      }
    },

    getWeeklyInsight() {
      const rate = this.analytics?.weekly_completion_rate || 0;
      if (rate >= 80) return "Excellent!";
      if (rate >= 60) return "Good progress";
      if (rate >= 40) return "Keep going";
      return "Room to improve";
    },

    getWeeklyTrend() {
      const rate = this.analytics?.weekly_completion_rate || 0;
      if (rate >= 75) return "Outstanding consistency this week!";
      if (rate >= 50) return "Solid progress - you're building momentum!";
      if (rate >= 25) return "You're on your way - keep pushing forward!";
      return "Small steps lead to big changes!";
    },

    getChartColors() {
      return this.effectiveDarkMode ? {
        primary: '#60a5fa',
        success: '#34d399',
        warning: '#fbbf24',
        grid: 'rgba(156, 163, 175, 0.1)',
        text: '#9ca3af'
      } : {
        primary: '#3b82f6',
        success: '#10b981',
        warning: '#f59e0b',
        grid: 'rgba(229, 231, 235, 0.5)',
        text: '#6b7280'
      };
    },

    renderCharts() {
      if (!this.analytics) return;

      const colors = this.getChartColors();
      const ctxSummary = this.$refs.summaryChart;
      const ctxWeekly = this.$refs.weeklyChart;
      const ctxStreak = this.$refs.streakChart;

      // Donut Chart - Daily Completion
      this.charts.summary = new Chart(ctxSummary, {
        type: "doughnut",
        data: {
          labels: ["Completed", "Remaining"],
          datasets: [{
            data: [
              this.analytics.completed_today,
              Math.max(this.analytics.total_habits - this.analytics.completed_today, 0),
            ],
            backgroundColor: [colors.success, colors.grid],
            borderWidth: 0,
            borderRadius: 8,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: true,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: this.effectiveDarkMode ? 'rgba(26, 31, 46, 0.95)' : 'rgba(255, 255, 255, 0.95)',
              titleColor: this.effectiveDarkMode ? '#e4e6eb' : '#1a202c',
              bodyColor: this.effectiveDarkMode ? '#9ca3af' : '#6b7280',
              borderColor: colors.primary,
              borderWidth: 1,
              padding: 12,
              displayColors: true,
            }
          },
          cutout: "75%",
        },
      });

      // Bar Chart - Weekly Progress
      this.charts.weekly = new Chart(ctxWeekly, {
        type: "bar",
        data: {
          labels: ["Week Progress"],
          datasets: [{
            label: "Completion Rate (%)",
            data: [this.analytics.weekly_completion_rate],
            backgroundColor: colors.primary,
            borderRadius: 12,
            barThickness: 60,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: true,
          scales: {
            y: {
              beginAtZero: true,
              max: 100,
              ticks: {
                stepSize: 25,
                color: colors.text,
                callback: (value) => value + '%'
              },
              grid: {
                color: colors.grid,
                drawBorder: false,
              }
            },
            x: {
              ticks: { color: colors.text },
              grid: { display: false }
            }
          },
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: this.effectiveDarkMode ? 'rgba(26, 31, 46, 0.95)' : 'rgba(255, 255, 255, 0.95)',
              titleColor: this.effectiveDarkMode ? '#e4e6eb' : '#1a202c',
              bodyColor: this.effectiveDarkMode ? '#9ca3af' : '#6b7280',
              borderColor: colors.primary,
              borderWidth: 1,
              padding: 12,
              callbacks: {
                label: (context) => `Completion: ${context.parsed.y.toFixed(1)}%`
              }
            }
          },
        },
      });

      // Horizontal Bar Chart - Streaks
      const streakLabels = Object.keys(this.analytics.streaks);
      const streakValues = Object.values(this.analytics.streaks);

      this.charts.streaks = new Chart(ctxStreak, {
        type: "bar",
        data: {
          labels: streakLabels,
          datasets: [{
            label: "Days",
            data: streakValues,
            backgroundColor: colors.warning,
            borderRadius: 8,
            barThickness: 24,
          }],
        },
        options: {
          indexAxis: "y",
          responsive: true,
          maintainAspectRatio: true,
          scales: {
            x: {
              beginAtZero: true,
              ticks: {
                stepSize: 1,
                color: colors.text
              },
              grid: {
                color: colors.grid,
                drawBorder: false,
              }
            },
            y: {
              ticks: { color: colors.text },
              grid: { display: false }
            }
          },
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: this.effectiveDarkMode ? 'rgba(26, 31, 46, 0.95)' : 'rgba(255, 255, 255, 0.95)',
              titleColor: this.effectiveDarkMode ? '#e4e6eb' : '#1a202c',
              bodyColor: this.effectiveDarkMode ? '#9ca3af' : '#6b7280',
              borderColor: colors.warning,
              borderWidth: 1,
              padding: 12,
              callbacks: {
                label: (context) => `Streak: ${context.parsed.x} day${context.parsed.x !== 1 ? 's' : ''}`
              }
            }
          },
        },
      });
    },

    updateChartColors() {
      Object.values(this.charts).forEach(chart => {
        if (chart) chart.destroy();
      });
      this.$nextTick(() => {
        this.renderCharts();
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

  async mounted() {
    await this.fetchAnalytics();
    if (this.analytics) {
      this.$nextTick(() => {
        this.renderCharts();
      });
    }

    window.addEventListener('storage', this.handleStorageChange);
    window.addEventListener('darkModeChanged', this.handleDarkModeChange);
    
    const storedDarkMode = localStorage.getItem("darkMode");
    if (storedDarkMode !== null) {
      this.localDarkMode = JSON.parse(storedDarkMode);
    }
  },

  beforeUnmount() {
    Object.values(this.charts).forEach(chart => {
      if (chart) chart.destroy();
    });
    window.removeEventListener('storage', this.handleStorageChange);
    window.removeEventListener('darkModeChanged', this.handleDarkModeChange);
  },
};
</script>

<style scoped>
.analytics-page {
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
  max-width: 1400px;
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

/* Analytics Content */
.analytics-content {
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

/* Stats Overview */
.stats-overview {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-bottom: 24px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 20px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.15);
}

.dark .stat-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.stat-icon {
  width: 64px;
  height: 64px;
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-icon.fire {
  background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(220, 38, 38, 0.05));
  color: #ef4444;
}

.stat-icon.trophy {
  background: linear-gradient(135deg, rgba(251, 191, 36, 0.1), rgba(245, 158, 11, 0.05));
  color: #f59e0b;
}

.stat-icon.calendar {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(37, 99, 235, 0.05));
  color: #3b82f6;
}

.stat-icon.target {
  background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(5, 150, 105, 0.05));
  color: #10b981;
}

.stat-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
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
  font-size: 1.875rem;
  font-weight: 700;
  color: #1a202c;
  line-height: 1;
}

.dark .stat-value {
  color: #e4e6eb;
}

.stat-desc {
  font-size: 0.875rem;
  color: #6b7280;
}

.dark .stat-desc {
  color: #9ca3af;
}

/* Insight Card */
.insight-card {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.05));
  backdrop-filter: blur(10px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  padding: 24px;
  margin-bottom: 24px;
  display: flex;
  gap: 20px;
  animation: slideIn 0.6s ease;
}

.dark .insight-card {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.1));
  border-color: rgba(59, 130, 246, 0.3);
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.insight-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background: rgba(59, 130, 246, 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #3b82f6;
  flex-shrink: 0;
}

.dark .insight-icon {
  background: rgba(59, 130, 246, 0.2);
  color: #60a5fa;
}

.insight-content h3 {
  font-size: 1.25rem;
  font-weight: 700;
  margin: 0 0 8px 0;
  color: #1a202c;
}

.dark .insight-content h3 {
  color: #e4e6eb;
}

.insight-content p {
  font-size: 0.9375rem;
  color: #4b5563;
  margin: 0;
  line-height: 1.6;
}

.dark .insight-content p {
  color: #9ca3af;
}

/* Charts Grid */
.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 24px;
  margin-bottom: 24px;
}

.chart-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 24px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  transition: all 0.3s ease;
}

.chart-card:hover {
  box-shadow: 0 8px 32px rgba(59, 130, 246, 0.15);
}

.dark .chart-card {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.chart-card.large {
  grid-column: span 1;
}

.chart-card.wide {
  grid-column: span 2;
}

.chart-header {
  margin-bottom: 20px;
}

.chart-header h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0 0 4px 0;
  color: #1a202c;
}

.dark .chart-header h3 {
  color: #e4e6eb;
}

.chart-header p {
  font-size: 0.875rem;
  color: #6b7280;
  margin: 0;
}

.dark .chart-header p {
  color: #9ca3af;
}

.chart-container {
  position: relative;
  height: 250px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.chart-container.streaks {
  height: auto;
  min-height: 200px;
}

.chart-center-text {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
  pointer-events: none;
}

.center-value {
  display: block;
  font-size: 2.5rem;
  font-weight: 700;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1;
}

.center-label {
  display: block;
  font-size: 0.875rem;
  color: #6b7280;
  margin-top: 8px;
}

.dark .center-label {
  color: #9ca3af;
}

.chart-footer {
  display: flex;
  justify-content: center;
  gap: 24px;
  margin-top: 20px;
  padding-top: 16px;
  border-top: 1px solid rgba(59, 130, 246, 0.1);
}

.dark .chart-footer {
  border-color: rgba(59, 130, 246, 0.2);
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.875rem;
  color: #6b7280;
}

.dark .legend-item {
  color: #9ca3af;
}

.legend-dot {
  width: 12px;
  height: 12px;
  border-radius: 50%;
}

.legend-dot.completed {
  background: #10b981;
}

.legend-dot.remaining {
  background: #e5e7eb;
}

.dark .legend-dot.remaining {
  background: rgba(156, 163, 175, 0.2);
}

.chart-insight {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-top: 16px;
  padding: 12px 16px;
  background: rgba(59, 130, 246, 0.05);
  border-radius: 12px;
  font-size: 0.875rem;
  color: #4b5563;
}

.dark .chart-insight {
  background: rgba(59, 130, 246, 0.1);
  color: #9ca3af;
}

.chart-insight svg {
  color: #3b82f6;
  flex-shrink: 0;
}

.dark .chart-insight svg {
  color: #60a5fa;
}

/* Tips Section */
.tips-section {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  padding: 24px;
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
}

.dark .tips-section {
  background: rgba(26, 31, 46, 0.9);
  border-color: rgba(59, 130, 246, 0.2);
}

.tips-section h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0 0 20px 0;
  color: #1a202c;
  display: flex;
  align-items: center;
  gap: 8px;
}

.dark .tips-section h3 {
  color: #e4e6eb;
}

.tips-section h3 svg {
  color: #10b981;
}

.tips-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 16px;
}

.tip-card {
  background: rgba(59, 130, 246, 0.05);
  border-radius: 12px;
  padding: 16px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  transition: all 0.3s ease;
}

.tip-card:hover {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.2);
  transform: translateY(-2px);
}

.dark .tip-card {
  background: rgba(59, 130, 246, 0.1);
  border-color: rgba(59, 130, 246, 0.2);
}

.dark .tip-card:hover {
  background: rgba(59, 130, 246, 0.15);
}

.tip-number {
  font-size: 1.5rem;
  font-weight: 700;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 8px;
}

.tip-card p {
  font-size: 0.875rem;
  color: #4b5563;
  margin: 0;
  line-height: 1.5;
}

.dark .tip-card p {
  color: #9ca3af;
}

/* Responsive */
@media (max-width: 1200px) {
  .chart-card.wide {
    grid-column: span 1;
  }
}

@media (max-width: 768px) {
  .analytics-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .stats-overview {
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
  }

  .stat-card {
    flex-direction: column;
    text-align: center;
    padding: 20px;
  }

  .stat-icon {
    width: 56px;
    height: 56px;
  }

  .stat-info {
    align-items: center;
  }

  .charts-grid {
    grid-template-columns: 1fr;
  }

  .chart-card.large,
  .chart-card.wide {
    grid-column: span 1;
  }

  .insight-card {
    flex-direction: column;
    gap: 16px;
  }

  .tips-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 480px) {
  .stats-overview {
    grid-template-columns: 1fr;
  }

  .stat-value {
    font-size: 1.5rem;
  }

  .chart-container {
    height: 200px;
  }

  .center-value {
    font-size: 2rem;
  }

  .chart-footer {
    flex-direction: column;
    gap: 12px;
    align-items: flex-start;
  }
}
</style>