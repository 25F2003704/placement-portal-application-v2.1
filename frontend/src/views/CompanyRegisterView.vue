<template>
  <div class="min-vh-100 d-flex flex-column bg-light">
    <!-- Navbar -->
    <nav class="navbar navbar-dark bg-dark px-3 py-2 shadow-sm">
      <router-link to="/" class="navbar-brand fw-bold mb-0 h1 fs-6">Placement Portal v2</router-link>
      <router-link to="/login" class="btn btn-outline-light btn-sm">Sign In</router-link>
    </nav>

    <!--  Container -->
    <div class="flex-grow-1 d-flex align-items-center justify-content-center p-2 p-md-4">
      <div class="row g-0 rounded shadow border bg-white overflow-hidden w-100 max-w-xl my-auto">
        
        <!-- Left -->
        <div class="col-12 col-md-5 bg-primary text-white p-4 d-flex flex-column justify-content-center align-items-center text-center">
          <h3 class="fw-bold mb-0">Placement Portal v2</h3>
        </div>

        <!-- Right  -->
        <div class="col-12 col-md-7 p-4 d-flex flex-column justify-content-center">
          <h5 class="fw-bold mb-3">Register Your Company</h5>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="register">
            <div class="row g-2">
              <div class="col-12 col-sm-6 mb-2">
                <label for="name" class="form-label small fw-semibold">Company Name</label>
                <input type="text" class="form-control form-control-sm" id="name" v-model="company.name" placeholder="Enter company name" required>
              </div>

              <div class="col-12 col-sm-6 mb-2">
                <label for="email" class="form-label small fw-semibold">Email</label>
                <input type="email" class="form-control form-control-sm" id="email" v-model="company.email" placeholder="Enter email" required>
              </div>
            </div>

            <div class="mb-2">
              <label for="password" class="form-label small fw-semibold">Password</label>
              <input type="password" class="form-control form-control-sm" id="password" v-model="company.password" placeholder="Enter password" required>
            </div>

            <div class="row g-2">
              <div class="col-12 col-sm-6 mb-2">
                <label for="industry" class="form-label small fw-semibold">Industry</label>
                <input type="text" class="form-control form-control-sm" id="industry" v-model="company.industry" placeholder="Enter industry" required>
              </div>

              <div class="col-12 col-sm-6 mb-2">
                <label for="hr_name" class="form-label small fw-semibold">HR Name</label>
                <input type="text" class="form-control form-control-sm" id="hr_name" v-model="company.hr_name" placeholder="Enter HR name" required>
              </div>
            </div>

            <div class="mb-3">
              <label for="website" class="form-label small fw-semibold">Website</label>
              <input type="text" class="form-control form-control-sm" id="website" v-model="company.website" placeholder="Enter website URL">
            </div>

            <button type="submit" class="btn btn-primary btn-sm w-100 fw-semibold mb-3">Register</button>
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
import { registerCompany } from "../services/api"

export default {
    name: "CompanyRegister",

    data() {
        return {
            company: {
                name: "",
                email: "",
                password: "",
                industry: "",
                hr_name: "",
                website: ""
            },

            message: "",
            success: false
        }
    },

    methods: {

        async register() {

            const response = await registerCompany(this.company);

            this.message = response.message;
            this.success = response.success;

            if (response.success) {

                this.company = {
                    name: "",
                    email: "",
                    password: "",
                    industry: "",
                    hr_name: "",
                    website: ""
                }

            }

        }

    }
}
</script>


