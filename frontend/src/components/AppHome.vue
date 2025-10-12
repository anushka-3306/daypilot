<template>
  <div class="home-container d-flex flex-column justify-content-center align-items-center text-center">
    <h1 class="home-title">Welcome to DayPilot</h1>
    <p class="home-subtitle">Plan your day smartly, we got your back!</p>
    <div class="home-buttons d-flex flex-column flex-md-row gap-3 mt-4">
      <router-link to="/login">
        <button class="btn btn-primary home-btn">Login</button>
      </router-link>
      <router-link to="/signup">
        <button class="btn btn-outline-primary home-btn">Register</button>
      </router-link>
    </div>
  </div>
</template>

<script>
// No logic needed yet
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  padding: 2rem;
  padding-bottom: 60px;
  background: linear-gradient(to bottom right, #e3f2fd, #ffffff);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.home-title {
  font-size: 3rem;
  font-weight: 700;
  margin-top: 3rem;
}

.home-subtitle {
  font-size: 1.5rem;
  font-style: italic;
  margin-top: 1rem;
  color: #555;
}

.home-buttons {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  width: 100%;
  max-width: 400px;
  margin-top: 2rem;
}

@media (min-width: 768px) {
  .home-buttons {
    flex-direction: row;
    justify-content: center;
  }
}

.home-btn {
  font-size: 1.3rem;
  padding: 0.75rem 2.5rem;
  border-radius: 0.5rem;
  transition: transform 0.3s ease-in-out, box-shadow 0.3s ease-in-out;
  flex: 1;
}

.home-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.btn-outline-primary {
  border-width: 2px;
}
</style>
