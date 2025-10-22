<template>
  <div class="widget news">
    <h3>📰 News</h3>

    <!-- Category Selection -->
    <div class="category-select">
      <label for="category">Select Category:</label>
      <select v-model="category">
        <option value="technology">Technology</option>
        <option value="sports">Sports</option>
        <option value="health">Health</option>
        <option value="business">Business</option>
        <option value="entertainment">Entertainment</option>
      </select>
      <button @click="fetchNews">Fetch News</button>
    </div>

    <!-- Personalized Advice -->
    <p v-if="advice" class="advice">{{ advice }}</p>

    <!-- News Table -->
    <table v-if="news.length" class="news-table">
      <thead>
        <tr>
          <th>Sr No.</th>
          <th>Title</th>
          <th>Source</th>
          <th>Author</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(n, index) in news" :key="n.title">
          <td>{{ index + 1 }}</td>
          <td><a :href="n.url" target="_blank">{{ n.title }}</a></td>
          <td>{{ n.source.name || 'Unknown' }}</td>
           <td>{{ n.author || 'Unknown' }}</td>
        </tr>
      </tbody>
    </table>

    <!-- Empty State -->
    <p v-else class="empty-msg">No news available for this category.</p>
  </div>
</template>

<script>
import API from '@/api/api';

export default {
  data() {
    return {
      news: [],
      category: "technology",
      advice: "",
    };
  },
  methods: {
    async fetchNews() {
      try {
        const res = await API.get(`/news/${this.category}`);
        this.news = res.data;

        // Personalized advice
        this.setAdvice();
      } catch (err) {
        console.error("News fetch error:", err);
        this.news = [];
        this.advice = "";
      }
    },
    setAdvice() {
      switch (this.category) {
        case "technology":
          this.advice = "💡 Stay updated! Explore new gadgets and AI trends.";
          break;
        case "sports":
          this.advice = "⚽ Keep track of your favorite teams and matches!";
          break;
        case "health":
          this.advice = "🩺 Remember to take care of your well-being!";
          break;
        case "business":
          this.advice = "💼 Follow market trends and investment tips.";
          break;
        case "entertainment":
          this.advice = "🎬 Check out new movies, shows, and events.";
          break;
        default:
          this.advice = "";
      }
    }
  },
  mounted() {
    this.fetchNews();
  },
};
</script>

<style scoped>
/* 📰 News Widget */
.news {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 25px;
  max-width: 700px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.dark .news {
  background: rgba(30, 30, 30, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.news h3 {
  font-size: 1.5rem;
  margin-bottom: 20px;
  font-weight: 600;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

/* Category Selection */
.category-select {
  margin-bottom: 15px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}

.category-select label {
  font-weight: 500;
}

.category-select select {
  padding: 8px 12px;
  border-radius: 12px;
  border: 1.5px solid #ccc;
  font-size: 1rem;
}

.category-select select:focus {
  outline: none;
  border-color: #6366f1;
  box-shadow: 0 0 5px rgba(99, 102, 241, 0.5);
}

.category-select button {
  padding: 8px 16px;
  border-radius: 12px;
  border: none;
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: #fff;
  cursor: pointer;
  transition: 0.3s;
}

.category-select button:hover {
  opacity: 0.9;
  transform: translateY(-2px);
}

/* Personalized Advice */
.advice {
  font-style: italic;
  margin-bottom: 15px;
  color: #555;
}

/* News Table */
.news-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 10px;
}

.news-table th,
.news-table td {
  padding: 12px 15px;
  border-bottom: 1px solid rgba(0,0,0,0.1);
  text-align: left;
}

.news-table th {
  background: rgba(99,102,241,0.1);
  font-weight: 600;
}

.news-table a {
  text-decoration: none;
  color: #2c2c2c;
  transition: color 0.25s;
}

.news-table a:hover {
  color: #6366f1;
}

.dark .news-table a {
  color: #eee;
}

/* Empty message */
.empty-msg {
  text-align: center;
  font-style: italic;
  color: #888;
}

/* Scrollbar */
.news-table tbody {
  max-height: 300px;
  display: block;
  overflow-y: auto;
}

.news-table thead,
.news-table tbody tr {
  display: table;
  width: 100%;
  table-layout: fixed;
}
</style>
