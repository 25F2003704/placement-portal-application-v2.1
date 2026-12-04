<template>
  <AuthLayout
    badge="Recruiter Partner"
    hero-title="Placement Portal"
    hero-description="Register your organization to publish placement drives, review candidate resumes, and schedule interviews."
    max-width="920px"
    hero-col-class="col-12 col-md-4"
    form-col-class="col-12 col-md-8"
  >
    <h4 class="fw-bold mb-1">
      <TypingText text="Register Your Company" :speed="28" :delay="120" />
    </h4>
    <p class="text-muted small mb-4">Accounts are activated after administrator approval.</p>

    <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">
      {{ message }}
    </div>

    <form @submit.prevent="register">
      <div class="row g-3">
        <div class="col-12 col-sm-6">
          <label for="name" class="form-label small fw-semibold text-secondary">Company Name</label>
          <input type="text" class="form-control" id="name" v-model="company.name" placeholder="Enter company name" required />
        </div>

        <div class="col-12 col-sm-6">
          <label for="email" class="form-label small fw-semibold text-secondary">Email</label>
          <input type="email" class="form-control" id="email" v-model="company.email" placeholder="hr@company.com" required />
        </div>

        <div class="col-12">
          <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
          <div class="input-group">
            <input
              :type="showPassword ? 'text' : 'password'"
              class="form-control"
              id="password"
              v-model="company.password"
              placeholder="Create password"
              required
            />
            <button
              type="button"
              class="btn btn-outline-ink px-3"
              :aria-label="showPassword ? 'Hide password' : 'Show password'"
              @click="showPassword = !showPassword"
            >
              <EyeOff v-if="showPassword" :size="16" />
              <Eye v-else :size="16" />
            </button>
          </div>
        </div>

        <div class="col-12 col-sm-6">
          <label for="industry" class="form-label small fw-semibold text-secondary">Industry</label>
          <input type="text" class="form-control" id="industry" v-model="company.industry" placeholder="e.g. Software / FinTech" required />
        </div>

        <div class="col-12 col-sm-6">
          <label for="hr_name" class="form-label small fw-semibold text-secondary">HR Contact Name</label>
          <input type="text" class="form-control" id="hr_name" v-model="company.hr_name" placeholder="Enter HR name" required />
        </div>

        <div class="col-12">
          <label for="website" class="form-label small fw-semibold text-secondary">Website</label>
          <input type="text" class="form-control" id="website" v-model="company.website" placeholder="https://company.com" />
        </div>
      </div>

      <button type="submit" class="btn btn-primary w-100 fw-semibold py-2 mt-4 mb-3" :disabled="isSubmitting">
        <Building2 :size="16" />
        <span>{{ isSubmitting ? "Submitting..." : "Register Company" }}</span>
      </button>
    </form>

    <div class="text-center border-top pt-3">
      <router-link to="/login" class="small text-decoration-none fw-semibold text-coral">
        Already have an account? Sign in
      </router-link>
    </div>
  </AuthLayout>
</template>

<script>
import { Eye, EyeOff, Building2 } from "lucide-vue-next";
import AuthLayout from "../components/ui/AuthLayout.vue";
import TypingText from "../components/ui/TypingText.vue";
import { registerCompany } from "../services/api";

export default {
  name: "CompanyRegister",
  components: {
    AuthLayout,
    TypingText,
    Eye,
    EyeOff,
    Building2,
  },
  data() {
    return {
      company: {
        name: "",
        email: "",
        password: "",
        industry: "",
        hr_name: "",
        website: "",
      },
      showPassword: false,
      isSubmitting: false,
      message: "",
      success: false,
    };
  },
  methods: {
    async register() {
      this.isSubmitting = true;
      try {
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
            website: "",
          };
        }
      } catch (err) {
        this.success = false;
        this.message = err?.message || "Unable to reach the server. Make sure the backend is running on port 5000.";
      } finally {
        this.isSubmitting = false;
      }
    },
  },
};
</script>
