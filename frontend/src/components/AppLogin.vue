<template>
  <div class="login-container d-flex flex-column justify-content-center align-items-center">
    <h2 class="login-title">Login</h2>
    <form class="login-form" @submit.prevent="login">
      <input
        v-model="email"
        type="email"
        placeholder="Email ID"
        class="form-input"
        required
      />
      <input
        v-model="password"
        type="password"
        placeholder="Password"
        class="form-input"
        required
      />
      <button type="submit" class="btn btn-primary login-btn">Login</button>
    </form>
    <p class="login-message">{{ message }}</p>
  </div>
</template>

<script>
import API from '../api/api';

export default {
  data() {
    return {
      email: '',
      password: '',
      message: ''
    };
  },
  methods: {
    async login() {
      try {
        const res = await API.post('/users/login', {
          email: this.email,
          password: this.password
        });

        if (res.data.access_token) {
          localStorage.setItem('token', res.data.access_token);
          this.message = "Login successful!";
          this.$router.push('/timetable');
        } else {
          this.message = "Login failed!";
        }
      } catch (err) {
        if (err.response && err.response.status === 400) {
          this.message = "Invalid credentials";
        } else {
          this.message = "User not found or server error";
        }
      }
    }
  }
};
</script>

<style scoped>
.login-container {
  min-height: 80vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 2rem;
  background: linear-gradient(to bottom right, #e3f2fd, #ffffff);
  text-align: center;
}

.login-title {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 2rem;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
  width: 100%;
  max-width: 400px;
}

.form-input {
  padding: 0.75rem 1rem;
  font-size: 1.1rem;
  border-radius: 0.5rem;
  border: 1.5px solid #ccc;
  transition: border 0.3s ease, box-shadow 0.3s ease;
}

.form-input:focus {
  outline: none;
  border-color: #1976d2;
  box-shadow: 0 0 5px rgba(25, 118, 210, 0.5);
}

.login-btn {
  padding: 0.75rem 2rem;
  font-size: 1.2rem;
  border-radius: 0.5rem;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.login-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.login-message {
  margin-top: 1rem;
  font-size: 1rem;
  color: #d32f2f;
}

@media (max-width: 576px) {
  .login-title {
    font-size: 2rem;
  }
  .form-input {
    font-size: 1rem;
  }
  .login-btn {
    font-size: 1rem;
  }
}
</style>
