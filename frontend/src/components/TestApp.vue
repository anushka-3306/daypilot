<template>
  <div>
    <button @click="triggerMorningHabit">🌅 Test Morning Habit Kickoff</button>
    <button @click="triggerFollowup">⏰ Test Follow-up</button>
    <button @click="triggerDailyReport">📧 Test Daily Report</button>
    <button @click="triggerTimetablePush">📌 Test Timetable Push</button> <!-- new button -->
  </div>
</template>

<script>
export default {
  methods: {
    async triggerMorningHabit() {
      await fetch("http://127.0.0.1:8000/test/morning-habit", { method: "POST" });
      alert("🌅 Morning Habit Kickoff triggered!");
    },
    async triggerFollowup() {
      await fetch("http://127.0.0.1:8000/test/habit-followup", { method: "POST" });
      alert("⏰ Habit Follow-up triggered!");
    },
    async triggerDailyReport() {
      await fetch("http://127.0.0.1:8000/test/daily-report", { method: "POST" });
      alert("📧 Daily Report triggered!");
    },
    async triggerTimetablePush() {
      await fetch("http://127.0.0.1:8000/test/timetable-push", { method: "POST" });
      alert("📌 Timetable Push triggered!");
    },
  },
};
</script>
