<template>
  <div :class="['timetable-widget', { dark: isDarkMode }]">
    <div class="widget-header">
      <div class="header-left">
        <div class="header-icon">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
            <line x1="16" y1="2" x2="16" y2="6"></line>
            <line x1="8" y1="2" x2="8" y2="6"></line>
            <line x1="3" y1="10" x2="21" y2="10"></line>
          </svg>
        </div>
        <div>
          <h3>Today's Schedule</h3>
          <p class="date-display">{{ todayDate }}</p>
        </div>
      </div>
      <div class="current-time">{{ currentTime }}</div>
    </div>

    <div class="schedule-container">
      <div v-if="tasks.length" class="task-list">
        <div 
          v-for="(task, index) in tasks" 
          :key="index" 
          :class="['task-item', getTaskStatus(task)]"
        >
          <div class="task-status-indicator"></div>
          <div class="task-details">
            <div class="task-time">
              {{ formatTime(task.start_time) }} - {{ formatTime(task.end_time) }}
            </div>
            <div class="task-subject">{{ task.subject }}</div>
            <div v-if="task.reason" class="task-reason">{{ task.reason }}</div>
          </div>
        </div>
      </div>

      <div v-else class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 2v20m10-10H2"/>
        </svg>
        <h4>No tasks scheduled</h4>
        <p>Your day is clear. Time to add some tasks!</p>
      </div>
    </div>
  </div>
</template>

<script>
import API from "../api/api";

export default {
  props: {
    isDarkMode: Boolean
  },
  data() {
    return {
      tasks: [],
      today: null,
      todayDate: '',
      currentTime: ''
    };
  },
  mounted() {
    const now = new Date();
    const daysOfWeek = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    
    this.today = daysOfWeek[now.getDay()];
    this.todayDate = `${daysOfWeek[now.getDay()]}, ${months[now.getMonth()]} ${now.getDate()}`;
    
    this.updateCurrentTime();
    setInterval(this.updateCurrentTime, 60000);
    
    this.getTasks();
  },
  methods: {
    async getTasks() {
      try {
        const res = await API.get(`/adjustments/combined-today`);
        this.tasks = res.data.tasks.map(task => task);
      } catch (err) {
        console.error("Error fetching schedule:", err);
      }
    },

    formatTime(timeString) {
      if (!timeString) return '';
      const [hours, minutes] = timeString.split(':');
      const hour = parseInt(hours);
      const ampm = hour >= 12 ? 'PM' : 'AM';
      const formattedHour = hour % 12 || 12;
      return `${formattedHour}:${minutes} ${ampm}`;
    },

    updateCurrentTime() {
      const now = new Date();
      const hours = now.getHours();
      const minutes = now.getMinutes().toString().padStart(2, '0');
      const ampm = hours >= 12 ? 'PM' : 'AM';
      const formattedHour = hours % 12 || 12;
      this.currentTime = `${formattedHour}:${minutes} ${ampm}`;
    },

    getTaskStatus(task) {
      const now = new Date();
      const [startHour, startMinute] = task.start_time.split(':');
      const [endHour, endMinute] = task.end_time.split(':');
      
      const taskStart = new Date();
      taskStart.setHours(parseInt(startHour), parseInt(startMinute), 0);
      
      const taskEnd = new Date();
      taskEnd.setHours(parseInt(endHour), parseInt(endMinute), 0);
      
      if (now < taskStart) return 'upcoming';
      if (now >= taskStart && now <= taskEnd) return 'current';
      return 'completed';
    }
  }
};
</script>

<style scoped>
.timetable-widget {
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  overflow: hidden;
  width: 100%;
  max-width: 600px;
  transition: all 0.3s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.timetable-widget:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.dark .timetable-widget {
  background: #1a1f2e;
  border-color: #2d3748;
}

.widget-header {
  padding: 20px 24px;
  border-bottom: 1px solid #e5e7eb;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.dark .widget-header {
  border-color: #2d3748;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background: #f3f4f6;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #1a202c;
}

.dark .header-icon {
  background: #2d3748;
  color: #e4e6eb;
}

.widget-header h3 {
  font-size: 1.125rem;
  font-weight: 600;
  margin: 0;
  color: #1a202c;
  letter-spacing: -0.01em;
}

.dark .widget-header h3 {
  color: #e4e6eb;
}

.date-display {
  color: #6b7280;
  font-size: 0.8125rem;
  margin: 2px 0 0 0;
}

.dark .date-display {
  color: #9ca3af;
}

.current-time {
  background: #f9fafb;
  color: #1a202c;
  padding: 6px 12px;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.875rem;
  border: 1px solid #e5e7eb;
  font-variant-numeric: tabular-nums;
}

.dark .current-time {
  background: #2d3748;
  color: #e4e6eb;
  border-color: #374151;
}

.schedule-container {
  padding: 20px 24px;
  max-height: 500px;
  overflow-y: auto;
}

.task-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.task-item {
  background: #f9fafb;
  border-radius: 12px;
  padding: 16px;
  display: flex;
  gap: 12px;
  transition: all 0.2s ease;
  border: 1px solid #e5e7eb;
  position: relative;
}

.dark .task-item {
  background: #1f2937;
  border-color: #374151;
}

.task-item:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.06);
}

.task-status-indicator {
  width: 4px;
  border-radius: 2px;
  background: #d1d5db;
  flex-shrink: 0;
}

.task-item.current .task-status-indicator {
  background: #10b981;
  box-shadow: 0 0 8px rgba(16, 185, 129, 0.4);
}

.task-item.upcoming .task-status-indicator {
  background: #f59e0b;
}

.task-item.completed .task-status-indicator {
  background: #9ca3af;
}

.task-details {
  flex: 1;
}

.task-time {
  font-size: 0.75rem;
  font-weight: 600;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 6px;
  font-variant-numeric: tabular-nums;
}

.dark .task-time {
  color: #9ca3af;
}

.task-item.current .task-time {
  color: #10b981;
}

.task-item.upcoming .task-time {
  color: #f59e0b;
}

.task-subject {
  font-weight: 600;
  color: #1a202c;
  font-size: 0.9375rem;
  margin-bottom: 4px;
  letter-spacing: -0.01em;
}

.dark .task-subject {
  color: #e4e6eb;
}

.task-item.completed .task-subject {
  color: #9ca3af;
  text-decoration: line-through;
}

.task-reason {
  color: #6b7280;
  font-size: 0.8125rem;
  line-height: 1.4;
}

.dark .task-reason {
  color: #9ca3af;
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .empty-state {
  color: #9ca3af;
}

.empty-state svg {
  opacity: 0.3;
  margin-bottom: 16px;
}

.empty-state h4 {
  font-size: 1.125rem;
  margin-bottom: 8px;
  font-weight: 600;
  color: #1a202c;
}

.dark .empty-state h4 {
  color: #e4e6eb;
}

.empty-state p {
  font-size: 0.875rem;
  margin: 0;
}

.schedule-container::-webkit-scrollbar {
  width: 6px;
}

.schedule-container::-webkit-scrollbar-track {
  background: transparent;
}

.schedule-container::-webkit-scrollbar-thumb {
  background: #d1d5db;
  border-radius: 3px;
}

.schedule-container::-webkit-scrollbar-thumb:hover {
  background: #9ca3af;
}

@media (max-width: 768px) {
  .timetable-widget {
    max-width: 100%;
  }

  .widget-header {
    padding: 16px 20px;
  }

  .schedule-container {
    padding: 16px 20px;
    max-height: 400px;
  }
}

@media (max-width: 480px) {
  .widget-header {
    padding: 14px 16px;
    flex-wrap: wrap;
    gap: 12px;
  }

  .header-left {
    flex: 1;
  }

  .schedule-container {
    padding: 14px 16px;
  }

  .task-item {
    padding: 12px;
  }
}
</style>