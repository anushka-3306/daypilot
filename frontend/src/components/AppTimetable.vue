<template>
  <div class="widget-card timetable-widget">
    <div class="timetable-header">
      <h3>Today's Schedule - {{ today }}</h3>
    </div>

    <ul v-if="tasks.length" class="task-list">
      <li v-for="task in tasks" :key="task.id" class="task-item">
        <div class="task-info">
          <span class="task-subject">{{ task.subject }}</span>
          <span class="task-time">({{ task.start_time }} - {{ task.end_time }})</span>
        </div>
      </li>
    </ul>
    <p v-else class="empty-msg">No tasks scheduled for today 🎉</p>
  </div>
</template>

<script>
import API from "../api/api";

export default {
  data() {
    return {
      tasks: [],
      today: null
    };
  },
  mounted() {
    const now = new Date();
    const dayIndex = now.getDay();
    const daysOfWeek = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    this.today = daysOfWeek[dayIndex];
    this.getTasks();
  },
  methods: {
    async getTasks() {
      try {
        const res = await API.get(`/timetable/${this.today}`);
        this.tasks = res.data;
      } catch (err) {
        console.error("Error fetching timetable:", err);
      }
    }
  }
};
</script>

<style scoped>
.timetable-widget {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
}

.dark .timetable-widget {
  background: rgba(30, 30, 30, 0.85);
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.timetable-header h3 {
  font-size: 1.4rem;
  font-weight: 600;
  margin-bottom: 15px;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.task-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.task-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f1f9ff;
  padding: 12px 16px;
  margin-bottom: 10px;
  border-radius: 12px;
  font-size: 1rem;
  transition: transform 0.2s, box-shadow 0.2s;
  cursor: default;
}

.task-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.12);
}

.task-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.task-subject {
  font-weight: 600;
}

.task-time {
  font-size: 0.9rem;
  color: #555;
}

.dark .task-item {
  background: rgba(255, 255, 255, 0.05);
  color: #eee;
}

.empty-msg {
  text-align: center;
  padding: 15px 0;
  font-style: italic;
  color: #888;
}

@media (max-width: 576px) {
  .task-item {
    flex-direction: column;
    align-items: flex-start;
    padding: 10px 12px;
  }
}
</style>
