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
        <div class="col-12 col-md-4 auth-hero text-white p-4 p-md-5 d-flex flex-column justify-content-center text-center text-md-start">
          <span class="badge bg-white bg-opacity-25 text-white align-self-center align-self-md-start mb-3 px-3 py-1 rounded-pill">Student Onboarding</span>
          <h3 class="fw-bold mb-2">Placement Portal</h3>
          <p class="small text-white-50 mb-0">Create your student profile to explore eligible campus drives, upload your resume, and track application stages.</p>
        </div>

        <!-- Right  -->
        <div class="col-12 col-md-8 p-4 p-md-5 d-flex flex-column justify-content-center">
          <h4 class="fw-bold mb-1">Student Registration</h4>
          <p class="text-muted small mb-4">Complete your academic profile to get started.</p>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="register">
            <div class="row g-3">
              <div class="col-12 col-sm-6">
                <label for="name" class="form-label small fw-semibold text-secondary">Full Name</label>
                <input type="text" class="form-control" id="name" v-model="student.name" placeholder="Enter full name" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="email" class="form-label small fw-semibold text-secondary">Email</label>
                <input type="email" class="form-control" id="email" v-model="student.email" placeholder="student@college.edu" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
                <input type="password" class="form-control" id="password" v-model="student.password" placeholder="Create password" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="phone" class="form-label small fw-semibold text-secondary">Phone</label>
                <input type="tel" class="form-control" id="phone" v-model="student.phone" placeholder="Enter phone number" required>
              </div>

              <div class="col-12 col-sm-4">
                <label for="age" class="form-label small fw-semibold text-secondary">Age</label>
                <input type="number" class="form-control" id="age" v-model="student.age" placeholder="Age" required>
              </div>

              <div class="col-12 col-sm-4">
                <label for="cgpa" class="form-label small fw-semibold text-secondary">CGPA</label>
                <input type="number" step="0.01" class="form-control" id="cgpa" v-model="student.cgpa" placeholder="e.g. 8.50" required>
              </div>

              <div class="col-12 col-sm-4">
                <label for="branch" class="form-label small fw-semibold text-secondary">Branch</label>
                <input type="text" class="form-control" id="branch" v-model="student.branch" placeholder="e.g. CSE" required>
              </div>
            </div>

            <button type="submit" class="btn btn-success w-100 fw-semibold py-2 mt-4 mb-3">Create Student Account</button>
          </form>

          <div class="text-center border-top pt-3">
            <router-link to="/login" class="small text-decoration-none fw-medium">Already have an account? Sign in</router-link>
          </div>
        </div>

      </div>
    </div>
  </div>
</template>

<style scoped>
.max-w-xl { max-width: 920px; }
</style>

<script>
import { registerStudent } from "../services/api";
export default {
    name: "StudentRegister",
    data() {
        return {
            student: {
                name: "",
                email: "",
                password: "",
                age: "",
                cgpa: "",
                phone: "",
                branch: "",
                resume: null
            },
            message: "",
            success: false
        }
    },
    methods: {

        async register() {

            const response = await registerStudent(this.student);

            this.message = response.message;
            this.success = response.success;

            if (response.success) {

                this.student = {
                    name: "",
                    email: "",
                    password: "",
                    age: "",
                    cgpa: "",
                    phone: "",
                    branch: "",
                    resume: null
                }

            }

        }
    }
}
</script>


