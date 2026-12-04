<template>
  <AuthLayout
    badge="Campus Recruitment"
    hero-title="Placement Portal"
    hero-description="Streamlined drive management, candidate screening, and application tracking for students, companies, and placement teams."
    max-width="880px"
    hero-col-class="col-12 col-md-5"
    form-col-class="col-12 col-md-7"
  >
    <h4 class="fw-bold mb-1">
      <TypingText text="Welcome back" :speed="30" :delay="120" />
    </h4>
    <p class="text-muted small mb-4">Sign in to access your portal dashboard.</p>

    <div v-if="message" class="alert py-2 small" :class="success ? 'alert-success' : 'alert-danger'">
      {{ message }}
    </div>

    <form @submit.prevent="login">
      <div class="mb-3">
        <label for="email" class="form-label small fw-semibold text-secondary">Email Address</label>
        <input
          type="email"
          id="email"
          class="form-control"
          v-model="email"
          placeholder="you@example.com"
          required
        />
      </div>

      <div class="mb-3">
        <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
        <div class="input-group">
          <input
            :type="showPassword ? 'text' : 'password'"
            id="password"
            class="form-control"
            v-model="password"
            placeholder="Enter your password"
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

      <div class="mb-3">
        <OrganicButton
          type="submit"
          :label="isSubmitting ? 'Signing In...' : 'Sign In'"
          size="md"
          variant-color="primary"
          :full-width="true"
          :disabled="isSubmitting"
        >
          <template #icon>
            <LogIn :size="16" />
          </template>
        </OrganicButton>
      </div>
    </form>

    <div class="position-relative text-center my-3">
      <hr class="m-0" />
      <span class="position-absolute top-50 start-50 translate-middle bg-white px-2 small text-muted">New here?</span>
    </div>

    <div class="row g-2">
      <div class="col-12 col-sm-6">
        <OrganicButton
          to="/student-register"
          label="Student Register"
          size="sm"
          variant-color="secondary"
          :full-width="true"
        >
          <template #icon>
            <UserPlus :size="14" />
          </template>
        </OrganicButton>
      </div>
      <div class="col-12 col-sm-6">
        <OrganicButton
          to="/company-register"
          label="Company Register"
          size="sm"
          variant-color="slate"
          :full-width="true"
        >
          <template #icon>
            <Building2 :size="14" />
          </template>
        </OrganicButton>
      </div>
    </div>
  </AuthLayout>
</template>

<script>
import { Eye, EyeOff, LogIn, UserPlus, Building2 } from "lucide-vue-next";
import AuthLayout from "../components/ui/AuthLayout.vue";
import OrganicButton from "../components/ui/OrganicButton.vue";
import TypingText from "../components/ui/TypingText.vue";
import { login as loginUser } from "../services/api";
import { useFiberTransition } from "../composables/useFiberTransition";

const { triggerFiberTransition } = useFiberTransition();

export default {
  name: "LoginView",
  components: {
    AuthLayout,
    OrganicButton,
    TypingText,
    Eye,
    EyeOff,
    LogIn,
    UserPlus,
    Building2,
  },
  data() {
    return {
      email: "",
      password: "",
      showPassword: false,
      isSubmitting: false,
      message: "",
      success: false,
    };
  },
  methods: {
    async login() {
      this.isSubmitting = true;
      try {
        const response = await loginUser({
          email: this.email,
          password: this.password,
        });

        this.message = response.message;
        this.success = response.success;

        if (response.success) {
          localStorage.setItem("token", response.token);
          localStorage.setItem("role", response.role);
          localStorage.setItem("user_id", response.user_id);

          const targetPath =
            response.role === "student"
              ? "/student-dashboard"
              : response.role === "company"
              ? "/company-dashboard"
              : response.role === "admin"
              ? "/admin-dashboard"
              : null;

          if (targetPath) {
            await triggerFiberTransition(() => this.$router.push(targetPath));
          }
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
