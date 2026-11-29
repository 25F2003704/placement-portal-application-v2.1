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
          <h5 class="fw-bold mb-3">Student Registration</h5>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="register">
            <div class="row g-2">
              <div class="col-12 col-sm-6 mb-2">
                <label for="name" class="form-label small fw-semibold">Full Name</label>
                <input type="text" class="form-control form-control-sm" id="name" v-model="student.name" placeholder="Enter full name" required>
              </div>

              <div class="col-12 col-sm-6 mb-2">
                <label for="email" class="form-label small fw-semibold">Email</label>
                <input type="email" class="form-control form-control-sm" id="email" v-model="student.email" placeholder="Enter email" required>
              </div>
            </div>

            <div class="row g-2">
              <div class="col-12 col-sm-6 mb-2">
                <label for="password" class="form-label small fw-semibold">Password</label>
                <input type="password" class="form-control form-control-sm" id="password" v-model="student.password" placeholder="Enter password" required>
              </div>

              <div class="col-12 col-sm-6 mb-2">
                <label for="phone" class="form-label small fw-semibold">Phone</label>
                <input type="tel" class="form-control form-control-sm" id="phone" v-model="student.phone" placeholder="Enter phone number" required>
              </div>
            </div>

            <div class="row g-2">
              <div class="col-12 col-sm-4 mb-2">
                <label for="age" class="form-label small fw-semibold">Age</label>
                <input type="number" class="form-control form-control-sm" id="age" v-model="student.age" placeholder="Age" required>
              </div>

              <div class="col-12 col-sm-4 mb-2">
                <label for="cgpa" class="form-label small fw-semibold">CGPA</label>
                <input type="number" step="0.01" class="form-control form-control-sm" id="cgpa" v-model="student.cgpa" placeholder="CGPA" required>
              </div>

              <div class="col-12 col-sm-4 mb-2">
                <label for="branch" class="form-label small fw-semibold">Branch</label>
                <input type="text" class="form-control form-control-sm" id="branch" v-model="student.branch" placeholder="Branch" required>
              </div>
            </div>

            <button type="submit" class="btn btn-success btn-sm w-100 fw-semibold my-2">Register</button>
          </form>

          <div class="text-center border-top pt-2">
            <router-link to="/login" class="small text-decoration-none">Already have an account? Login</router-link>
          </div>
        </div>

      </div>
    </div>
  </div>
</template>

<style scoped>
.max-w-xl { max-width: 850px; }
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


