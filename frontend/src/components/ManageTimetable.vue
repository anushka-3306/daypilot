<template>
  <div :class="[ { dark: isDarkMode },'container my-5']">
    <h3 class="fw-bold text-center mb-4 text-primary">Weekly Timetable</h3>

    <!-- Timetable Table -->
    <div class="card shadow-sm border border-2 mx-auto" style="max-width: 1000px;">
      <table class="table table-bordered align-middle text-center mb-0">
        <thead class="table-gradient">
          <tr>
            <th scope="col" style="width: 15%">Day</th>
            <th scope="col" style="width: 25%">Subject/Task</th>
            <th scope="col" style="width: 15%">Start Time</th>
            <th scope="col" style="width: 15%">End Time</th>
            <th scope="col" style="width: 30%">Action</th>
          </tr>
        </thead>

        <tbody>
          <template v-for="day in days" :key="day">
            <tr v-for="(row, index) in getTasksByDay(day)" :key="row.id" class="align-middle">
              <!-- Merge Day Column -->
              <td
                v-if="index === 0"
                :rowspan="getTasksByDay(day).length + 1"
                class="fw-semibold bg-light"
              >
                {{ day }}
              </td>

              <!-- Subject -->
              <td v-if="editId === row.id">
                <input type="text" v-model="subject" class="form-control form-control-sm" />
              </td>
              <td v-else>{{ row.subject }}</td>

              <!-- Start Time -->
              <td v-if="editId === row.id">
                <input type="time" v-model="start_time" class="form-control form-control-sm" />
              </td>
              <td v-else>{{ row.start_time }}</td>

              <!-- End Time -->
              <td v-if="editId === row.id">
                <input type="time" v-model="end_time" class="form-control form-control-sm" />
              </td>
              <td v-else>{{ row.end_time }}</td>

              <!-- Actions -->
              <td>
                <div class="d-flex justify-content-center gap-2 flex-wrap">
                  <button
                    v-if="editId !== row.id"
                    @click="editTask(row)"
                    class="btn btn-outline-primary btn-sm"
                  >
                    <i class="bi bi-pencil-square"></i> Edit
                  </button>

                  <button
                    v-if="editId === row.id"
                    @click="updateTask(row.id)"
                    class="btn btn-outline-success btn-sm"
                  >
                    <i class="bi bi-check-lg"></i> Save
                  </button>

                  <button
                    v-if="editId === row.id"
                    @click="cancelEdit"
                    class="btn btn-outline-secondary btn-sm"
                  >
                    <i class="bi bi-x-lg"></i> Cancel
                  </button>

                  <button
                    v-if="editId !== row.id"
                    @click="deleteTask(row.id)"
                    class="btn btn-outline-danger btn-sm"
                  >
                    <i class="bi bi-trash"></i> Delete
                  </button>
                </div>
              </td>
            </tr>

            <!-- Add Task Row -->
            <tr>
              <td colspan="4" class="text-center bg-light">
                <button
                  class="btn btn-sm btn-primary rounded-pill"
                  @click="toggleAddForm(day)"
                >
                  <i class="bi bi-plus-circle"></i> Add Task for {{ day }}
                </button>
              </td>
            </tr>

            <!-- Inline Add Form -->
            <tr v-if="showAddForm && selectedDay === day">
              <td colspan="5" class="p-3">
                <form
                  @submit.prevent="addTask"
                  class="d-flex justify-content-center align-items-center flex-wrap gap-3"
                >
                  <input
                    v-model="subject"
                    placeholder="Subject/Task"
                    class="form-control form-control-sm w-auto"
                    required
                  />
                  <input
                    v-model="start_time"
                    type="time"
                    class="form-control form-control-sm w-auto"
                    required
                  />
                  <input
                    v-model="end_time"
                    type="time"
                    class="form-control form-control-sm w-auto"
                    required
                  />
                  <button type="submit" class="btn btn-success btn-sm">
                    <i class="bi bi-check-circle"></i> Add
                  </button>
                  <button
                    @click="closeAddForm"
                    type="button"
                    class="btn btn-secondary btn-sm"
                  >
                    <i class="bi bi-x-circle"></i> Cancel
                  </button>
                </form>
              </td>
            </tr>
          </template>
        </tbody>
      </table>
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
    };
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
      return this.timetable.filter((row) => row.day === day);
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
  },

  mounted() {
    this.getTimetable();
  },
};
</script>

<style scoped>
.table-gradient {
  background: linear-gradient(135deg, #6f42c1, #d63384);
}
.dark {
  background: linear-gradient(135deg, #0d0d0d, #1c1c1c);
  color: black;
}
button:hover {
  transform: scale(1.05);
  transition: all 0.2s ease-in-out;
}
</style>
