<template>
  <div class="widget-card timetable-widget">
    <div class="timetable-header">
      <h3>Today's Schedule - {{ today }}</h3>
    </div>

    <ul v-if="tasks.length" class="task-list">
      <li v-for="(task, index) in tasks" :key="index" class="task-item">
        <span v-if="task.reason">
          {{ task.subject }} ({{ task.start_time }} - {{ task.end_time }}) - {{ task.reason }}
        </span>
        <span v-else>
          {{ task.subject }} ({{ task.start_time }} - {{ task.end_time }})
        </span>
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
    const daysOfWeek = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    this.today = daysOfWeek[now.getDay()];
    this.getTasks();
  },
  methods: {
    async getTasks() {
      try {
        const res = await API.get(`/adjustments/combined-today`);
        this.tasks = res.data.tasks;
      } catch (err) {
        console.error("Error fetching schedule:", err);
      }
    }
  }
};
</script>

<style scoped>
.timetable-widget {
  background: rgba(255,255,255,0.85);
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.08);
  border: 1px solid rgba(255,255,255,0.3);
}

.timetable-header h3 {
  font-size: 1.4rem;
  font-weight: 600;
  margin-bottom: 15px;
  background: linear-gradient(135deg, #6366f1, #d946ef);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.task-list { list-style: none; padding: 0; margin: 0; }
.task-item { padding: 10px 15px; margin-bottom: 8px; border-radius: 12px; background: #f1f9ff; }
.empty-msg { text-align: center; color: #888; font-style: italic; padding: 10px 0; }

.task-item span { font-weight: 600; }
</style>
