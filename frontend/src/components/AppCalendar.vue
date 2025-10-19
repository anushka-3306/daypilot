<template>
    <div class="widget google-calendar">
        <h3>Google Calendar</h3>
        <div v-if="!connected" class="not-connected">
          <p>You have not connected Google Calendar.</p>
          <button @click="connectGoogle">Connect Google Calendar</button>
        </div>
        <div v-else>
          <h4>Upcoming Google Events</h4>
          <ul v-if="googleEvents.length > 0">
            <li v-for="event in googleEvents" :key="event.id">
              <strong>{{ event.summary || 'No title' }}</strong><br />
              <small>{{ event.start?.dateTime || event.start?.date }}</small>
            </li>
          </ul>
          <p v-else class="empty-msg">No upcoming events 🎉</p>
          <button @click="fetchGoogleEvents" class="refresh-btn">Refresh Events</button>
        </div>
      </div>
</template>

<script>
import API from '@/api/api';
export default{
    data(){
        return{
            googleEvents: [],
      connected: false,
        }
    },
    
    methods:{
         connectGoogle() {
      const token = localStorage.getItem("token");
      if (!token) {
        alert("You must log in first!");
        return;
      }

      const popup = window.open(
        `http://localhost:8000/calendar/google_login?token=${token}`,
        "GoogleAuth",
        "width=500,height=600"
      );

      const timer = setInterval(() => {
        if (popup.closed) {
          clearInterval(timer);
          this.checkGoogleConnection();
        }
      }, 500);
    },

    async fetchGoogleEvents() {
      try {
        const res = await API.get("/calendar/events");
        this.googleEvents = res.data;
        this.connected = true;
      } catch (err) {
        if (err.response && err.response.status === 401) {
          this.connected = false;
          this.googleEvents = [];
        }
      }
    },

    async checkGoogleConnection() {
      try {
        await this.fetchGoogleEvents();
      } catch {
        this.connected = false;
      }
    },

    },
    mounted(){
        this.checkGoogleConnection();
  },
    
}
</script>