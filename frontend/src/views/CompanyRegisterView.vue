<template>
  <div class="min-vh-100 d-flex flex-column">
    <!-- Navbar -->
    <nav class="navbar portal-navbar navbar-dark px-3 px-md-4 py-2">
      <router-link to="/" class="navbar-brand fw-bold mb-0">Placement Portal <span class="badge bg-primary bg-opacity-25 text-info ms-1 fw-semibold">v2.1</span></router-link>
      <router-link to="/login" class="btn btn-outline-light btn-sm px-3">Sign In</router-link>
    </nav>

    <!--  Container -->
    <div class="flex-grow-1 d-flex align-items-center justify-content-center p-3 p-md-4">
      <div class="row g-0 auth-card bg-white w-100 max-w-xl my-auto">
        
        <!-- Left -->
        <div class="col-12 col-md-4 auth-hero text-white p-4 p-md-5 d-flex flex-column justify-content-center text-center text-md-start">
          <span class="badge bg-white bg-opacity-25 text-white align-self-center align-self-md-start mb-3 px-3 py-1 rounded-pill">Recruiter Partner</span>
          <h3 class="fw-bold mb-2">Placement Portal</h3>
          <p class="small text-white-50 mb-0">Register your organization to publish placement drives, review candidate resumes, and schedule interviews.</p>
        </div>

        <!-- Right  -->
        <div class="col-12 col-md-8 p-4 p-md-5 d-flex flex-column justify-content-center">
          <h4 class="fw-bold mb-1">Register Your Company</h4>
          <p class="text-muted small mb-4">Accounts are activated after administrator approval.</p>

          <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">{{ message }}</div>

          <form @submit.prevent="register">
            <div class="row g-3">
              <div class="col-12 col-sm-6">
                <label for="name" class="form-label small fw-semibold text-secondary">Company Name</label>
                <input type="text" class="form-control" id="name" v-model="company.name" placeholder="Enter company name" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="email" class="form-label small fw-semibold text-secondary">Email</label>
                <input type="email" class="form-control" id="email" v-model="company.email" placeholder="hr@company.com" required>
              </div>

              <div class="col-12">
                <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
                <input type="password" class="form-control" id="password" v-model="company.password" placeholder="Create password" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="industry" class="form-label small fw-semibold text-secondary">Industry</label>
                <input type="text" class="form-control" id="industry" v-model="company.industry" placeholder="e.g. Software / FinTech" required>
              </div>

              <div class="col-12 col-sm-6">
                <label for="hr_name" class="form-label small fw-semibold text-secondary">HR Contact Name</label>
                <input type="text" class="form-control" id="hr_name" v-model="company.hr_name" placeholder="Enter HR name" required>
              </div>

              <div class="col-12">
                <label for="website" class="form-label small fw-semibold text-secondary">Website</label>
                <input type="text" class="form-control" id="website" v-model="company.website" placeholder="https://company.com">
              </div>
            </div>

            <button type="submit" class="btn btn-primary w-100 fw-semibold py-2 mt-4 mb-3">Register Company</button>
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


