<template>
  <div class="min-vh-100 d-flex flex-column bg-light">
    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark px-3 py-2 shadow-sm">
      <router-link to="/" class="navbar-brand fw-bold mb-0 h1 fs-6">Placement Portal v2</router-link>
      <router-link to="/login" class="btn btn-outline-light btn-sm">Sign In</router-link>
    </nav>

    <!-- Container -->
    <div class="flex-grow-1 d-flex align-items-center justify-content-center p-2 p-md-4">
      <div class="row g-0 rounded shadow border bg-white overflow-hidden w-100 max-w-xl my-auto">
        
        <!-- Left  -->
        <div class="col-12 col-md-5 bg-primary text-white p-4 d-flex flex-column justify-content-center align-items-center text-center">
          <h3 class="fw-bold mb-0">Placement Portal v2</h3>
        </div>

        <!-- Right  -->
        <div class="col-12 col-md-7 p-4 d-flex flex-column justify-content-center">
          <h5 class="fw-bold mb-3">Login</h5>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="login">
            <div class="mb-2">
              <label for="email" class="form-label small fw-semibold">Email</label>
              <input type="email" id="email" class="form-control form-control-sm" v-model="email" placeholder="Enter Email" required>
            </div>

            <div class="mb-3">
              <label for="password" class="form-label small fw-semibold">Password</label>
              <input type="password" id="password" class="form-control form-control-sm" v-model="password" placeholder="Enter Password" required>
            </div>

            <button type="submit" class="btn btn-primary btn-sm w-100 fw-semibold mb-3">Login</button>
          </form>

          <div class="position-relative text-center mb-3">
            <hr class="m-0">
            <span class="position-absolute top-50 start-50 translate-middle bg-white px-2 small text-muted">Register</span>
          </div>

          <div class="d-flex flex-column gap-2">
            <router-link to="/student-register" class="btn btn-outline-success btn-sm w-100">Student Register</router-link>
            <router-link to="/company-register" class="btn btn-outline-info btn-sm w-100">Company Register</router-link>
          </div>
        </div>
        

      </div>
    </div>
  </div>
</template>

<style scoped>
.max-w-xl { max-width: 800px; }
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




