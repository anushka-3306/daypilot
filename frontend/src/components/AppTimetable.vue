<template>
  <div class="timetable-container">
    <div class="timetable-header d-flex justify-content-between align-items-center">
      <h2 class="timetable-title">Timetable</h2>
      <button class="btn btn-outline-danger logout-btn" @click="logout">Logout</button>
    </div>

    <!-- Add / Edit Form -->
    <form class="timetable-form" @submit.prevent="editingId ? updateTask() : addTask()">
      <div class="form-row">
        <input v-model="day" placeholder="Day (Mon/Tue/...)" class="form-input" required/>
        <input v-model="subject" placeholder="Subject/Task" class="form-input" required/>
      </div>
      <div class="form-row">
        <input v-model="start_time" type="time" placeholder="Start Time" class="form-input" required/>
        <input v-model="end_time" type="time" placeholder="End Time" class="form-input" required/>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn btn-primary timetable-btn">
          {{ editingId ? "Update Task" : "Add Task" }}
        </button>
        <button v-if="editingId" type="button" class="btn btn-secondary timetable-btn" @click="cancelEdit">
          Cancel
        </button>
      </div>
    </form>

    <!-- Task List -->
    <ul class="task-list">
      <li v-for="task in tasks" :key="task.id" class="task-item">
        <span>{{ task.day }} - {{ task.subject }} ({{ task.start_time }} - {{ task.end_time }})</span>
        <div class="task-actions">
          <button class="btn btn-outline-primary btn-sm" @click="editTask(task)">Edit</button>
          <button class="btn btn-outline-danger btn-sm" @click="deleteTask(task.id)">Delete</button>
        </div>
      </li>
    </ul>
  </div>
</template>

<script>
import API from '../api/api';

export default {
  data() {
    return {
      day: '',
      subject: '',
      start_time: '',
      end_time: '',
      tasks: [],
      editingId: null
    }
  },
  mounted() {
    this.getTasks();
  },
  methods: {
    async getTasks() {
      const res = await API.get('/timetable/');
      this.tasks = res.data;
    },
    async addTask() {
      await API.post('/timetable/add-task', {
        day: this.day,
        subject: this.subject,
        start_time: this.start_time,
        end_time: this.end_time
      });
      this.resetForm();
      this.getTasks();
    },
    editTask(task) {
      this.day = task.day;
      this.subject = task.subject;
      this.start_time = task.start_time;
      this.end_time = task.end_time;
      this.editingId = task.id;
    },
    cancelEdit() {
      this.resetForm();
    },
    async updateTask() {
      await API.put(`/timetable/edit-task/${this.editingId}`, {
        day: this.day,
        subject: this.subject,
        start_time: this.start_time,
        end_time: this.end_time
      });
      this.resetForm();
      this.getTasks();
    },
    async deleteTask(id) {
      await API.delete(`/timetable/${id}`);
      this.getTasks();
    },
    resetForm() {
      this.day = '';
      this.subject = '';
      this.start_time = '';
      this.end_time = '';
      this.editingId = null;
    },
    logout() {
      localStorage.removeItem("token");
      this.$router.push("/login");
    }
  }
}
</script>

<style scoped>
.timetable-container {
  max-width: 800px;
  margin: 2rem auto;
  padding: 2rem;
  background: linear-gradient(to bottom right, #e3f2fd, #ffffff);
  border-radius: 1rem;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

.timetable-header {
  margin-bottom: 2rem;
}

.timetable-title {
  font-size: 2rem;
  font-weight: 700;
}

.logout-btn {
  transition: transform 0.2s;
}

.logout-btn:hover {
  transform: scale(1.05);
}

.timetable-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 2rem;
}

.form-row {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

@media (min-width: 576px) {
  .form-row {
    flex-direction: row;
    gap: 1rem;
  }
}

.form-input {
  flex: 1;
  padding: 0.75rem 1rem;
  border-radius: 0.5rem;
  border: 1.5px solid #ccc;
  font-size: 1rem;
  transition: border 0.3s, box-shadow 0.3s;
}

.form-input:focus {
  outline: none;
  border-color: #1976d2;
  box-shadow: 0 0 5px rgba(25, 118, 210, 0.5);
}

.form-actions {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.timetable-btn {
  flex: 1;
  min-width: 120px;
  padding: 0.75rem 1.5rem;
  border-radius: 0.5rem;
  transition: transform 0.3s, box-shadow 0.3s;
}

.timetable-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

.task-list {
  list-style: none;
  padding: 0;
}

.task-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f1f9ff;
  padding: 0.75rem 1rem;
  margin-bottom: 0.5rem;
  border-radius: 0.5rem;
  font-size: 1rem;
}

.task-actions button {
  margin-left: 0.5rem;
}

@media (max-width: 576px) {
  .task-item {
    flex-direction: column;
    align-items: flex-start;
  }
  .task-actions {
    margin-top: 0.5rem;
  }
}
</style>
