<template>
  <div class="signup-container d-flex flex-column justify-content-center align-items-center">
    <h2 class="signup-title">Sign Up</h2>
    <form class="signup-form" @submit.prevent="signup">
      <input
        v-model="email"
        type="email"
        placeholder="Email ID"
        class="form-input"
        required
      />
      <input
        v-model="full_name"
        type="text"
        placeholder="Full Name"
        class="form-input"
        required
      />
      <select v-model="role" class="form-input" required>
        <option value="" disabled hidden>Choose Role</option>
        <option value="student">Student</option>
        <option value="working-professional">Working Professional</option>
      </select>
      <input
        v-model="dob"
        type="date"
        placeholder="DOB"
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
      <button type="submit" class="btn btn-primary signup-btn">Sign up</button>
    </form>
    <p class="signup-message">{{ message }}</p>
  </div>
</template>

<script>
import API from '../api/api';

export default {
  data() {
    return {
      email: '',
      full_name: '',
      role: '',
      dob: '',
      password: '',
      message: ''
    };
  },
  methods: {
    async signup() {
      try {
        const res = await API.post('/users/register', {
          email: this.email,
          full_name: this.full_name,
          role: this.role,
          dob: this.dob,
          password: this.password
        });
        console.log(res);
        this.message = "Signup successful!";
        
        this.$router.push('/');
      } catch (err) {
        console.error("Signup error:", err);
        if (err.response) {
          this.message = err.response.data.detail || "Error signing up";
        } else if (err.request) {
          this.message = "No response from server. Check if backend is running.";
        } else {
          this.message = "Request setup error: " + err.message;
        }
      }
    }
  }
};
</script>

<style scoped>
.signup-container {
  min-height: 80vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 2rem;
  background: linear-gradient(to bottom right, #e3f2fd, #ffffff);
  text-align: center;
}

.signup-title {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 2rem;
}

.signup-form {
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

.signup-btn {
  padding: 0.75rem 2rem;
  font-size: 1.2rem;
  border-radius: 0.5rem;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.signup-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.signup-message {
  margin-top: 1rem;
  font-size: 1rem;
  color: #d32f2f;
}

@media (max-width: 576px) {
  .signup-title {
    font-size: 2rem;
  }
  .form-input {
    font-size: 1rem;
  }
  .signup-btn {
    font-size: 1rem;
  }
}
</style>
