<template>
    <!-- ⏰ Reminders Widget -->
      <div class="widget reminders">
        <h3>Today’s Reminders</h3>
        <ul v-if="reminders.length">
          <li v-for="r in reminders" :key="r.id">{{ r.text }}</li>
        </ul>
        <p v-else class="empty-msg">No reminders for today.</p>
      </div>
</template>

<script>
import API from '@/api/api';
export default{
    data(){
        return{
        reminders: [],
        }
    },
    methods:{
         async fetchReminders() {
      try {
        const res = await API.get("/reminders/today");
        this.reminders = res.data;
      } catch (err) {
        console.error("Reminders fetch error:", err);
      }
    },
    }

}
</script>