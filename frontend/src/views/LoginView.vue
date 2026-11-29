<template>
  <div class="min-vh-100 d-flex flex-column">
    <!-- Navbar -->
    <nav class="navbar portal-navbar navbar-dark px-3 px-md-4 py-2">
      <router-link to="/" class="navbar-brand fw-bold mb-0">Placement Portal <span class="badge bg-primary bg-opacity-25 text-info ms-1 fw-semibold">v2.1</span></router-link>
      <router-link to="/login" class="btn btn-outline-light btn-sm px-3">Sign In</router-link>
    </nav>

    <!-- Container -->
    <div class="flex-grow-1 d-flex align-items-center justify-content-center p-3 p-md-4">
      <div class="row g-0 auth-card bg-white w-100 max-w-xl my-auto">
        
        <!-- Left  -->
        <div class="col-12 col-md-5 auth-hero text-white p-4 p-md-5 d-flex flex-column justify-content-center text-center text-md-start">
          <span class="badge bg-white bg-opacity-25 text-white align-self-center align-self-md-start mb-3 px-3 py-1 rounded-pill">Campus Recruitment</span>
          <h3 class="fw-bold mb-2">Placement Portal</h3>
          <p class="small text-white-50 mb-0">Streamlined drive management, candidate screening, and application tracking for students, companies, and placement teams.</p>
        </div>

        <!-- Right  -->
        <div class="col-12 col-md-7 p-4 p-md-5 d-flex flex-column justify-content-center">
          <h4 class="fw-bold mb-1">Welcome back</h4>
          <p class="text-muted small mb-4">Sign in to access your portal dashboard.</p>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="login">
            <div class="mb-3">
              <label for="email" class="form-label small fw-semibold text-secondary">Email Address</label>
              <input type="email" id="email" class="form-control" v-model="email" placeholder="you@example.com" required>
            </div>

            <div class="mb-3">
              <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
              <input type="password" id="password" class="form-control" v-model="password" placeholder="Enter your password" required>
            </div>

            <button type="submit" class="btn btn-primary w-100 fw-semibold py-2 mb-3">Sign In</button>
          </form>

          <div class="position-relative text-center my-3">
            <hr class="m-0">
            <span class="position-absolute top-50 start-50 translate-middle bg-white px-2 small text-muted">New here?</span>
          </div>

          <div class="row g-2">
            <div class="col-12 col-sm-6">
              <router-link to="/student-register" class="btn btn-outline-success btn-sm w-100 py-2">Student Register</router-link>
            </div>
            <div class="col-12 col-sm-6">
              <router-link to="/company-register" class="btn btn-outline-primary btn-sm w-100 py-2">Company Register</router-link>
            </div>
          </div>
        </div>
        

      </div>
    </div>
  </div>
</template>

<style scoped>
.max-w-xl { max-width: 860px; }
</style>



<script>
import { login as loginUser } from "../services/api";

export default {

    name: "LoginView",

    data() {
        return {
            email: "",
            password: "",

            message: "",
            success: false
        }
    },

    methods: {

        async login() {
            const response = await loginUser({

                email: this.email,
                password: this.password

            });

            this.message = response.message;
            this.success = response.success;

            if (response.success) {

                // Store JWT and user information
                localStorage.setItem("token", response.token);
                localStorage.setItem("role", response.role);
                localStorage.setItem("user_id", response.user_id);

                // Redirect according to role
                if (response.role === "student") {

                    this.$router.push("/student-dashboard");
                }

                else if (response.role === "company") {
                    this.$router.push("/company-dashboard");
                }

                else if (response.role === "admin") {
                    this.$router.push("/admin-dashboard");
                }

            }

        }

    }

}
</script>




