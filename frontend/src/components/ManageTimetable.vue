<template>
  <div :class="['timetable-page', { dark: effectiveDarkMode }]">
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
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="16" y1="2" x2="16" y2="6"></line>
              <line x1="8" y1="2" x2="8" y2="6"></line>
              <line x1="3" y1="10" x2="21" y2="10"></line>
            </svg>
          </div>
          <div>
            <h1>Weekly Timetable</h1>
            <p>Organize your week, one task at a time</p>
          </div>
        </div>
      </div>

      <!-- Timetable Card -->
      <div class="timetable-card">
        <div class="table-container">
          <table class="timetable-table">
            <thead>
              <tr>
                <th class="day-column">Day</th>
                <th class="subject-column">Subject / Task</th>
                <th class="time-column">Start Time</th>
                <th class="time-column">End Time</th>
                <th class="action-column">Actions</th>
              </tr>
            </thead>

            <tbody>
              <template v-for="day in days" :key="day">
                <tr v-for="(row, index) in getTasksByDay(day)" :key="row.id" class="task-row">
                  <!-- Day Column (Merged) -->
                  <td
                    v-if="index === 0"
                    :rowspan="getTasksByDay(day).length + 1"
                    class="day-cell"
                  >
                    <div class="day-label">{{ day }}</div>
                  </td>

                  <!-- Subject -->
                  <td class="subject-cell">
                    <input
                      v-if="editId === row.id"
                      type="text"
                      v-model="subject"
                      class="edit-input"
                      placeholder="Subject/Task"
                    />
                    <span v-else class="subject-text">{{ row.subject }}</span>
                  </td>

                  <!-- Start Time -->
                  <td class="time-cell">
                    <input
                      v-if="editId === row.id"
                      type="time"
                      v-model="start_time"
                      class="edit-input time-input"
                    />
                    <span v-else class="time-badge">{{ formatTime(row.start_time) }}</span>
                  </td>

                  <!-- End Time -->
                  <td class="time-cell">
                    <input
                      v-if="editId === row.id"
                      type="time"
                      v-model="end_time"
                      class="edit-input time-input"
                    />
                    <span v-else class="time-badge">{{ formatTime(row.end_time) }}</span>
                  </td>

                  <!-- Actions -->
                  <td class="action-cell">
                    <div class="action-buttons">
                      <template v-if="editId !== row.id">
                        <button @click="editTask(row)" class="btn btn-edit" title="Edit">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"></path>
                          </svg>
                        </button>
                        <button @click="deleteTask(row.id)" class="btn btn-delete" title="Delete">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="3 6 5 6 21 6"></polyline>
                            <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                          </svg>
                        </button>
                      </template>
                      <template v-else>
                        <button @click="updateTask(row.id)" class="btn btn-save" title="Save">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="20 6 9 17 4 12"></polyline>
                          </svg>
                        </button>
                        <button @click="cancelEdit" class="btn btn-cancel" title="Cancel">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <line x1="18" y1="6" x2="6" y2="18"></line>
                            <line x1="6" y1="6" x2="18" y2="18"></line>
                          </svg>
                        </button>
                      </template>
                    </div>
                  </td>
                </tr>

                <!-- Add Task Row -->
                <tr class="add-task-row">
                  <td colspan="4" class="add-task-cell">
                    <button class="btn-add-task" @click="toggleAddForm(day)">
                      <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="12" y1="5" x2="12" y2="19"></line>
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                      </svg>
                      Add Task for {{ day }}
                    </button>
                  </td>
                </tr>

                <!-- Inline Add Form -->
                <tr v-if="showAddForm && selectedDay === day" class="add-form-row">
                  <td colspan="5" class="add-form-cell">
                    <form @submit.prevent="addTask" class="add-form">
                      <div class="form-group">
                        <input
                          v-model="subject"
                          placeholder="Subject/Task"
                          class="form-input"
                          required
                        />
                      </div>
                      <div class="form-group">
                        <input
                          v-model="start_time"
                          type="time"
                          class="form-input time-input"
                          required
                        />
                      </div>
                      <div class="form-group">
                        <input
                          v-model="end_time"
                          type="time"
                          class="form-input time-input"
                          required
                        />
                      </div>
                      <div class="form-actions">
                        <button type="submit" class="btn btn-save">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="20 6 9 17 4 12"></polyline>
                          </svg>
                          Save
                        </button>
                        <button @click="closeAddForm" type="button" class="btn btn-cancel">
                          <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                            <line x1="18" y1="6" x2="6" y2="18"></line>
                            <line x1="6" y1="6" x2="18" y2="18"></line>
                          </svg>
                          Cancel
                        </button>
                      </div>
                    </form>
                  </td>
                </tr>
              </template>
            </tbody>
          </table>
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
      days: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
      timetable: [],
      subject: '',
      start_time: '',
      end_time: '',
      editId: null,
      selectedDay: '',
      showAddForm: false,
      localDarkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
    };
  },

  computed: {
    effectiveDarkMode() {
      // Use prop if provided, otherwise use localStorage
      return this.isDarkMode !== undefined ? this.isDarkMode : this.localDarkMode;
    }
  },

  watch: {
    isDarkMode(newVal) {
      this.localDarkMode = newVal;
    }
  },

  methods: {
    async getTimetable() {
      try {
        const res = await API.get('/timetable/get-timetable');
        this.timetable = res.data;
      } catch (err) {
        console.error('Failed to fetch timetable:', err);
      }
    },

    getTasksByDay(day) {
      // Filter tasks by day and sort by start_time
      return this.timetable
        .filter((row) => row.day === day)
        .sort((a, b) => {
          // Convert time strings to comparable format (HH:MM)
          const timeA = a.start_time;
          const timeB = b.start_time;
          return timeA.localeCompare(timeB);
        });
    },

    formatTime(timeString) {
      if (!timeString) return '';
      const [hours, minutes] = timeString.split(':');
      const hour = parseInt(hours);
      const ampm = hour >= 12 ? 'PM' : 'AM';
      const formattedHour = hour % 12 || 12;
      return `${formattedHour}:${minutes} ${ampm}`;
    },

    async addTask() {
      try {
        await API.post('/timetable/add-task', {
          day: this.selectedDay,
          subject: this.subject,
          start_time: this.start_time,
          end_time: this.end_time,
        });
        this.closeAddForm();
        this.getTimetable();
      } catch (err) {
        console.error('Failed to add task:', err);
      }
    },

    toggleAddForm(day) {
      if (this.selectedDay === day && this.showAddForm) {
        this.closeAddForm();
      } else {
        this.selectedDay = day;
        this.showAddForm = true;
        this.subject = '';
        this.start_time = '';
        this.end_time = '';
      }
    },

    closeAddForm() {
      this.showAddForm = false;
      this.selectedDay = '';
      this.subject = '';
      this.start_time = '';
      this.end_time = '';
    },

    editTask(row) {
      this.editId = row.id;
      this.subject = row.subject;
      this.selectedDay = row.day;
      this.start_time = row.start_time;
      this.end_time = row.end_time;
    },

    async updateTask(id) {
      try {
        await API.put(`/timetable/edit-task/${id}`, {
          subject: this.subject,
          day: this.selectedDay,
          start_time: this.start_time,
          end_time: this.end_time,
        });
        this.resetEdit();
        this.getTimetable();
      } catch (err) {
        console.error('Failed to update task:', err);
      }
    },

    async deleteTask(id) {
      if (!confirm('Delete this task?')) return;
      try {
        await API.delete(`/timetable/${id}`);
        this.getTimetable();
      } catch (err) {
        console.error('Failed to delete task:', err);
      }
    },

    cancelEdit() {
      this.resetEdit();
    },

    resetEdit() {
      this.editId = null;
      this.subject = '';
      this.start_time = '';
      this.end_time = '';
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
    this.getTimetable();
    
    // Listen for localStorage changes (dark mode toggle)
    window.addEventListener('storage', this.handleStorageChange);
    
    // Also listen for custom event from same window
    window.addEventListener('darkModeChanged', this.handleDarkModeChange);
    
    // Check localStorage on mount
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
.timetable-page {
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
  max-width: 1200px;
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

/* Timetable Card */
.timetable-card {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  border: 1px solid rgba(59, 130, 246, 0.1);
  box-shadow: 0 4px 20px rgba(59, 130, 246, 0.08);
  overflow: hidden;
  animation: scaleIn 0.6s ease;
}

.dark .timetable-card {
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

.table-container {
  overflow-x: auto;
}

/* Table Styles */
.timetable-table {
  width: 100%;
  border-collapse: collapse;
}

.timetable-table thead {
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  color: white;
}

.timetable-table th {
  padding: 16px 20px;
  font-weight: 600;
  font-size: 0.875rem;
  text-align: left;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border: none;
}

.day-column {
  width: 15%;
}

.subject-column {
  width: 30%;
}

.time-column {
  width: 18%;
}

.action-column {
  width: 19%;
  text-align: center;
}

/* Table Body */
.task-row {
  border-bottom: 1px solid rgba(59, 130, 246, 0.1);
  transition: all 0.2s ease;
}

.dark .task-row {
  border-color: rgba(59, 130, 246, 0.15);
}

.task-row:hover {
  background: rgba(59, 130, 246, 0.03);
}

.dark .task-row:hover {
  background: rgba(59, 130, 246, 0.05);
}

.timetable-table td {
  padding: 16px 20px;
}

/* Day Cell */
.day-cell {
  background: rgba(59, 130, 246, 0.05);
  border-right: 3px solid #3b82f6;
  vertical-align: middle;
}

.dark .day-cell {
  background: rgba(59, 130, 246, 0.1);
  border-color: #60a5fa;
}

.day-label {
  font-weight: 600;
  color: #3b82f6;
  font-size: 0.9375rem;
  writing-mode: horizontal-tb;
  text-align: center;
}

.dark .day-label {
  color: #60a5fa;
}

/* Subject Cell */
.subject-text {
  font-weight: 500;
  color: #1a202c;
  font-size: 0.9375rem;
}

.dark .subject-text {
  color: #e4e6eb;
}

/* Time Cell */
.time-badge {
  display: inline-block;
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
  padding: 6px 12px;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.8125rem;
  font-family: 'Courier New', monospace;
}

.dark .time-badge {
  background: rgba(59, 130, 246, 0.15);
  color: #60a5fa;
}

/* Edit Inputs */
.edit-input {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid rgba(59, 130, 246, 0.3);
  border-radius: 8px;
  font-size: 0.875rem;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  transition: all 0.2s ease;
}

.edit-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.dark .edit-input {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.time-input {
  max-width: 150px;
}

/* Action Buttons */
.action-buttons {
  display: flex;
  gap: 8px;
  justify-content: center;
  flex-wrap: wrap;
}

.btn {
  padding: 8px 12px;
  border: none;
  border-radius: 8px;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 6px;
}

.btn-edit {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
}

.btn-edit:hover {
  background: rgba(59, 130, 246, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.btn-delete {
  background: rgba(239, 68, 68, 0.1);
  color: #dc2626;
}

.btn-delete:hover {
  background: rgba(239, 68, 68, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.btn-save {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.btn-save:hover {
  background: rgba(16, 185, 129, 0.2);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
}

.btn-cancel {
  background: rgba(107, 114, 128, 0.1);
  color: #6b7280;
}

.btn-cancel:hover {
  background: rgba(107, 114, 128, 0.2);
  transform: translateY(-2px);
}

/* Add Task Row */
.add-task-row {
  background: rgba(59, 130, 246, 0.02);
}

.dark .add-task-row {
  background: rgba(59, 130, 246, 0.03);
}

.add-task-cell {
  padding: 12px 20px !important;
  text-align: center;
}

.btn-add-task {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(139, 92, 246, 0.05));
  border: 1px dashed rgba(59, 130, 246, 0.3);
  color: #3b82f6;
  padding: 10px 20px;
  border-radius: 10px;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.btn-add-task:hover {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.1));
  border-color: rgba(59, 130, 246, 0.5);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
}

.dark .btn-add-task {
  background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(139, 92, 246, 0.1));
  border-color: rgba(59, 130, 246, 0.4);
  color: #60a5fa;
}

/* Add Form */
.add-form-row {
  animation: slideDown 0.3s ease;
}

.add-form-cell {
  padding: 20px !important;
  background: rgba(59, 130, 246, 0.03);
}

.dark .add-form-cell {
  background: rgba(59, 130, 246, 0.05);
}

.add-form {
  display: flex;
  gap: 12px;
  align-items: flex-end;
  flex-wrap: wrap;
  justify-content: center;
}

.form-group {
  flex: 1;
  min-width: 150px;
}

.form-input {
  width: 100%;
  padding: 10px 14px;
  border: 1px solid rgba(59, 130, 246, 0.2);
  border-radius: 10px;
  font-size: 0.875rem;
  background: rgba(255, 255, 255, 0.8);
  color: #1a202c;
  transition: all 0.2s ease;
}

.form-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.dark .form-input {
  background: rgba(26, 31, 46, 0.8);
  border-color: rgba(59, 130, 246, 0.3);
  color: #e4e6eb;
}

.form-actions {
  display: flex;
  gap: 8px;
}

/* Responsive */
@media (max-width: 768px) {
  .timetable-page {
    padding: 20px 16px;
  }

  .page-header h1 {
    font-size: 1.5rem;
  }

  .header-icon {
    width: 50px;
    height: 50px;
  }

  .timetable-table th,
  .timetable-table td {
    padding: 12px 16px;
    font-size: 0.8125rem;
  }

  .add-form {
    flex-direction: column;
    align-items: stretch;
  }

  .form-group {
    width: 100%;
  }

  .form-actions {
    width: 100%;
    justify-content: stretch;
  }

  .form-actions .btn {
    flex: 1;
  }
}
</style>
