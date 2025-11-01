<template>
  <div :class="['habit-tracker', { dark: isDarkMode }]">
    <div class="widget-header">
      <div class="header-left">
        <div class="header-icon">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
          </svg>
        </div>
        <div>
          <h3>Habit Tracker</h3>
          <p class="subtitle">Weekly Progress</p>
        </div>
      </div>
      <button class="btn-add" @click="showAddModal = true">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <line x1="12" y1="5" x2="12" y2="19"></line>
          <line x1="5" y1="12" x2="19" y2="12"></line>
        </svg>
        Add
      </button>
    </div>

    <!-- Stats Summary -->
    <div v-if="habits.length > 0" class="stats-summary">
      <div class="stat-card">
        <div class="stat-label">Today</div>
        <div class="stat-value">{{ todayCompleted }}/{{ habits.length }}</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">This Week</div>
        <div class="stat-value">{{ weeklyPercent.toFixed(0) }}%</div>
      </div>
      <div class="progress-bar-wrapper">
        <div class="progress-bar" :style="{ width: weeklyPercent + '%' }"></div>
      </div>
    </div>

    <!-- Add Habit Modal -->
    <div v-if="showAddModal" class="modal-overlay" @click.self="showAddModal = false">
      <div class="modal-content">
        <div class="modal-header">
          <h3>New Habit</h3>
          <button class="modal-close" @click="showAddModal = false">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>
        <input 
          v-model="newHabit" 
          placeholder="Enter habit name" 
          class="modal-input" 
          @keyup.enter="addHabit"
          autofocus
        />
        <div class="modal-actions">
          <button class="btn-secondary" @click="showAddModal = false">Cancel</button>
          <button class="btn-primary" @click="addHabit">Add Habit</button>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="loading-state">
      <div class="spinner"></div>
      <p>Loading habits...</p>
    </div>

    <!-- Empty State -->
    <div v-else-if="habits.length === 0" class="empty-state">
      <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"></circle>
        <line x1="12" y1="8" x2="12" y2="12"></line>
        <line x1="12" y1="16" x2="12.01" y2="16"></line>
      </svg>
      <h4>No habits yet</h4>
      <p>Start tracking your daily habits</p>
    </div>

    <!-- Habit Table -->
    <div v-else class="habits-container">
      <div class="habits-table">
        <div class="table-header">
          <div class="header-cell habit-col">Habit</div>
          <div v-for="(day, index) in days" :key="index" class="header-cell day-col">
            {{ day }}
          </div>
        </div>
        <div class="table-body">
          <div v-for="habit in habits" :key="habit.id" class="table-row">
            <div class="habit-cell">
              <span class="habit-name">{{ habit.name }}</span>
              <button class="btn-delete" @click="deleteHabit(habit.id)" title="Delete habit">
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="3 6 5 6 21 6"></polyline>
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                  <line x1="10" y1="11" x2="10" y2="17"></line>
                  <line x1="14" y1="11" x2="14" y2="17"></line>
                </svg>
              </button>
            </div>
            <div v-for="(day, i) in days" :key="i" class="day-cell">
              <label class="checkbox-wrapper">
                <input
                  type="checkbox"
                  :checked="isCompleted(habit.id, i)"
                  @change="toggleCompletion(habit.id, i)"
                />
                <span class="checkmark"></span>
              </label>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import API from "@/api/api";

export default {
  name: "HabitTracker",
  props: {
    isDarkMode: Boolean
  },
  setup() {
    const days = ref(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]);
    const habits = ref([]);
    const completions = ref({});
    const showAddModal = ref(false);
    const newHabit = ref("");
    const loading = ref(true);

    const todayIndex = computed(() => {
      const today = new Date().getDay();
      return today === 0 ? 6 : today - 1;
    });

    const todayCompleted = computed(() => {
      return habits.value.filter(
        (h) => completions.value[h.id]?.[todayIndex.value]
      ).length;
    });

    const weeklyPercent = computed(() => {
      let totalChecks = 0;
      let totalPossible = habits.value.length * 7;
      
      habits.value.forEach(habit => {
        if (completions.value[habit.id]) {
          totalChecks += completions.value[habit.id].filter(Boolean).length;
        }
      });
      
      return totalPossible ? (totalChecks / totalPossible) * 100 : 0;
    });

    const fetchHabits = async () => {
      try {
        loading.value = true;
        const res = await API.get("/habits/");
        habits.value = res.data;

        const newCompletions = {};
        habits.value.forEach((habit) => {
          newCompletions[habit.id] = new Array(7).fill(false);
        });

        const completionRes = await API.get("/habits/weekly");
        completionRes.data.forEach((habitData) => {
          const weekData = habitData.week;
          const dayMap = {
            "Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3,
            "Fri": 4, "Sat": 5, "Sun": 6
          };

          newCompletions[habitData.id] = new Array(7).fill(false);
          Object.keys(weekData).forEach(dayName => {
            const index = dayMap[dayName];
            if (index !== undefined) {
              newCompletions[habitData.id][index] = weekData[dayName];
            }
          });
        });

        completions.value = newCompletions;
      } catch (err) {
        console.error("Error loading habits:", err);
      } finally {
        loading.value = false;
      }
    };

    const addHabit = async () => {
      if (!newHabit.value.trim()) return;
      
      try {
        const res = await API.post("/habits/", {
          name: newHabit.value.trim(),
          is_active: true,
        });
        
        habits.value.push(res.data);
        completions.value[res.data.id] = new Array(7).fill(false);
        newHabit.value = "";
        showAddModal.value = false;
      } catch (err) {
        console.error("Error adding habit:", err);
      }
    };

    const deleteHabit = async (habitId) => {
      if (!confirm("Delete this habit?")) return;
      
      try {
        await API.delete(`/habits/${habitId}`);
        habits.value = habits.value.filter((h) => h.id !== habitId);
        const newCompletions = { ...completions.value };
        delete newCompletions[habitId];
        completions.value = newCompletions;
      } catch (err) {
        console.error("Error deleting habit:", err);
      }
    };

    const isCompleted = (habitId, dayIndex) => {
      return completions.value[habitId]?.[dayIndex] || false;
    };

    const toggleCompletion = async (habitId, dayIndex) => {
      const today = new Date();
      const currentWeekday = today.getDay();
      const adjustedWeekday = currentWeekday === 0 ? 6 : currentWeekday - 1;
      const daysFromMonday = adjustedWeekday;
      
      const monday = new Date(today);
      monday.setDate(today.getDate() - daysFromMonday);
      
      const targetDate = new Date(monday);
      targetDate.setDate(monday.getDate() + dayIndex);
      
      const year = targetDate.getFullYear();
      const month = String(targetDate.getMonth() + 1).padStart(2, '0');
      const day = String(targetDate.getDate()).padStart(2, '0');
      const dateStr = `${year}-${month}-${day}`;
      
      try {
        const currentValue = isCompleted(habitId, dayIndex);
        const newValue = !currentValue;
        
        const newCompletions = { ...completions.value };
        if (!newCompletions[habitId]) {
          newCompletions[habitId] = new Array(7).fill(false);
        }
        newCompletions[habitId] = [...newCompletions[habitId]];
        newCompletions[habitId][dayIndex] = newValue;
        completions.value = newCompletions;
        
        await API.post("/habits/mark", {
          habit_id: habitId,
          date: dateStr,
          is_completed: newValue,
        });
      } catch (err) {
        console.error("Error toggling habit:", err);
        const revertCompletions = { ...completions.value };
        revertCompletions[habitId] = [...revertCompletions[habitId]];
        revertCompletions[habitId][dayIndex] = !revertCompletions[habitId][dayIndex];
        completions.value = revertCompletions;
      }
    };

    onMounted(() => {
      fetchHabits();
    });

    return {
      days, habits, completions, showAddModal, newHabit, loading,
      todayIndex, todayCompleted, weeklyPercent,
      fetchHabits, addHabit, deleteHabit, isCompleted, toggleCompletion
    };
  }
};
</script>

<style scoped>
.habit-tracker {
  background: #ffffff;
  border-radius: 16px;
  border: 1px solid #e5e7eb;
  overflow: hidden;
  width: 100%;
  max-width: 600px;
  transition: all 0.3s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.habit-tracker:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.dark .habit-tracker {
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

.subtitle {
  color: #6b7280;
  font-size: 0.8125rem;
  margin: 2px 0 0 0;
}

.dark .subtitle {
  color: #9ca3af;
}

.btn-add {
  background: #1a202c;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 8px;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s ease;
}

.btn-add:hover {
  background: #2d3748;
  transform: translateY(-1px);
}

.dark .btn-add {
  background: #3b82f6;
}

.dark .btn-add:hover {
  background: #2563eb;
}

.stats-summary {
  padding: 20px 24px;
  border-bottom: 1px solid #e5e7eb;
  display: flex;
  gap: 16px;
  align-items: center;
}

.dark .stats-summary {
  border-color: #2d3748;
}

.stat-card {
  flex: 1;
  background: #f9fafb;
  padding: 12px 16px;
  border-radius: 10px;
  border: 1px solid #e5e7eb;
}

.dark .stat-card {
  background: #1f2937;
  border-color: #374151;
}

.stat-label {
  font-size: 0.75rem;
  color: #6b7280;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 4px;
}

.dark .stat-label {
  color: #9ca3af;
}

.stat-value {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1a202c;
  font-variant-numeric: tabular-nums;
}

.dark .stat-value {
  color: #e4e6eb;
}

.progress-bar-wrapper {
  flex: 1;
  height: 6px;
  background: #e5e7eb;
  border-radius: 3px;
  overflow: hidden;
}

.dark .progress-bar-wrapper {
  background: #374151;
}

.progress-bar {
  height: 100%;
  background: linear-gradient(90deg, #10b981, #059669);
  transition: width 0.4s ease;
  border-radius: 3px;
}

.loading-state, .empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #6b7280;
}

.dark .loading-state, .dark .empty-state {
  color: #9ca3af;
}

.spinner {
  width: 32px;
  height: 32px;
  border: 3px solid #e5e7eb;
  border-top-color: #1a202c;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin: 0 auto 16px;
}

.dark .spinner {
  border-color: #374151;
  border-top-color: #3b82f6;
}

@keyframes spin {
  to { transform: rotate(360deg); }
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

.habits-container {
  padding: 20px 24px;
  overflow-x: auto;
}

.habits-table {
  min-width: 100%;
}

.table-header, .table-row {
  display: grid;
  grid-template-columns: 2fr repeat(7, 1fr);
  gap: 8px;
  align-items: center;
}

.table-header {
  padding-bottom: 12px;
  border-bottom: 1px solid #e5e7eb;
  margin-bottom: 8px;
}

.dark .table-header {
  border-color: #2d3748;
}

.header-cell {
  font-size: 0.75rem;
  font-weight: 600;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  text-align: center;
}

.dark .header-cell {
  color: #9ca3af;
}

.header-cell.habit-col {
  text-align: left;
}

.table-row {
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.dark .table-row {
  border-color: #2d3748;
}

.habit-cell {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}

.habit-name {
  font-weight: 500;
  color: #1a202c;
  font-size: 0.875rem;
}

.dark .habit-name {
  color: #e4e6eb;
}

.btn-delete {
  background: none;
  border: none;
  color: #9ca3af;
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  opacity: 0;
}

.table-row:hover .btn-delete {
  opacity: 1;
}

.btn-delete:hover {
  background: #fee2e2;
  color: #dc2626;
}

.dark .btn-delete:hover {
  background: rgba(220, 38, 38, 0.1);
  color: #f87171;
}

.day-cell {
  display: flex;
  justify-content: center;
  align-items: center;
}

.checkbox-wrapper {
  position: relative;
  cursor: pointer;
  width: 20px;
  height: 20px;
  display: block;
}

.checkbox-wrapper input {
  position: absolute;
  opacity: 0;
  cursor: pointer;
  width: 0;
  height: 0;
}

.checkmark {
  position: absolute;
  top: 0;
  left: 0;
  height: 20px;
  width: 20px;
  background: #f3f4f6;
  border: 2px solid #e5e7eb;
  border-radius: 6px;
  transition: all 0.2s ease;
}

.dark .checkmark {
  background: #2d3748;
  border-color: #374151;
}

.checkbox-wrapper:hover .checkmark {
  border-color: #1a202c;
}

.dark .checkbox-wrapper:hover .checkmark {
  border-color: #3b82f6;
}

.checkbox-wrapper input:checked ~ .checkmark {
  background: #10b981;
  border-color: #10b981;
}

.checkmark:after {
  content: "";
  position: absolute;
  display: none;
  left: 5px;
  top: 2px;
  width: 4px;
  height: 8px;
  border: solid white;
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}

.checkbox-wrapper input:checked ~ .checkmark:after {
  display: block;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content {
  background: white;
  padding: 24px;
  border-radius: 16px;
  width: 90%;
  max-width: 400px;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
  animation: slideUp 0.3s ease;
}

.dark .modal-content {
  background: #1a1f2e;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.modal-header h3 {
  margin: 0;
  font-size: 1.25rem;
  font-weight: 600;
  color: #1a202c;
}

.dark .modal-header h3 {
  color: #e4e6eb;
}

.modal-close {
  background: none;
  border: none;
  color: #6b7280;
  cursor: pointer;
  padding: 4px;
  border-radius: 6px;
  transition: all 0.2s ease;
  display: flex;
}

.modal-close:hover {
  background: #f3f4f6;
  color: #1a202c;
}

.dark .modal-close:hover {
  background: #2d3748;
  color: #e4e6eb;
}

.modal-input {
  width: 100%;
  padding: 12px 16px;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  font-size: 0.9375rem;
  margin-bottom: 20px;
  transition: all 0.2s ease;
  background: #fafbfc;
  color: #1a202c;
}

.dark .modal-input {
  background: #2d3748;
  border-color: #374151;
  color: #e4e6eb;
}

.modal-input:focus {
  outline: none;
  border-color: #1a202c;
  background: white;
}

.dark .modal-input:focus {
  border-color: #3b82f6;
  background: #1f2937;
}

.modal-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}

.btn-secondary, .btn-primary {
  padding: 10px 20px;
  border-radius: 8px;
  font-weight: 500;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.2s ease;
  border: none;
}

.btn-secondary {
  background: #f3f4f6;
  color: #1a202c;
}

.btn-secondary:hover {
  background: #e5e7eb;
}

.dark .btn-secondary {
  background: #2d3748;
  color: #e4e6eb;
}

.dark .btn-secondary:hover {
  background: #374151;
}

.btn-primary {
  background: #1a202c;
  color: white;
}

.btn-primary:hover {
  background: #2d3748;
}

.dark .btn-primary {
  background: #3b82f6;
}

.dark .btn-primary:hover {
  background: #2563eb;
}

@media (max-width: 768px) {
  .habit-tracker {
    max-width: 100%;
  }

  .widget-header {
    padding: 16px 20px;
  }

  .stats-summary {
    padding: 16px 20px;
  }

  .habits-container {
    padding: 16px 20px;
  }
}

@media (max-width: 480px) {
  .widget-header {
    padding: 14px 16px;
  }

  .btn-add span {
    display: none;
  }

  .stats-summary {
    padding: 14px 16px;
    flex-wrap: wrap;
  }

  .habits-container {
    padding: 14px 16px;
  }

  .table-header, .table-row {
    font-size: 0.75rem;
  }
}
</style>