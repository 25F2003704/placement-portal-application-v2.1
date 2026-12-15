<template>
  <AuthLayout
    badge="Student Onboarding"
    hero-title="Placement Portal"
    hero-description="Create your student profile to explore eligible campus drives, upload your resume, and track application stages."
    max-width="920px"
    hero-col-class="col-12 col-md-4"
    form-col-class="col-12 col-md-8"
  >
    <h4 class="fw-bold mb-1">
      <TypingText text="Student Registration" :speed="28" :delay="120" />
    </h4>
    <p class="text-muted small mb-4">Complete your academic profile to get started.</p>

    <FormBanner :message="message" :success="success" />

    <form @submit.prevent="register">
      <div class="row g-3">
        <div class="col-12 col-sm-6">
          <label for="name" class="form-label small fw-semibold text-secondary">Full Name</label>
          <input type="text" class="form-control" id="name" v-model="student.name" placeholder="Enter full name" required />
        </div>

        <div class="col-12 col-sm-6">
          <label for="email" class="form-label small fw-semibold text-secondary">Email</label>
          <input
            type="email"
            class="form-control"
            :class="{ 'is-invalid': errors.email }"
            id="email"
            v-model="student.email"
            placeholder="student@college.edu"
            required
          />
          <div v-if="errors.email" class="invalid-feedback d-block">{{ errors.email }}</div>
        </div>

        <div class="col-12 col-sm-6">
          <label for="password" class="form-label small fw-semibold text-secondary">Password</label>
          <div class="input-group">
            <input
              :type="showPassword ? 'text' : 'password'"
              class="form-control"
              id="password"
              v-model="student.password"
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
          <PasswordStrengthMeter :password="student.password" />
        </div>

        <div class="col-12 col-sm-6">
          <label for="phone" class="form-label small fw-semibold text-secondary">Phone</label>
          <input
            type="tel"
            class="form-control"
            :class="{ 'is-invalid': errors.phone }"
            id="phone"
            v-model="student.phone"
            placeholder="Enter phone number"
            required
          />
          <div v-if="errors.phone" class="invalid-feedback d-block">{{ errors.phone }}</div>
        </div>

        <div class="col-12 col-sm-4">
          <label for="age" class="form-label small fw-semibold text-secondary">Age</label>
          <input
            type="number"
            min="15"
            max="60"
            class="form-control"
            :class="{ 'is-invalid': errors.age }"
            id="age"
            v-model="student.age"
            placeholder="Age"
            required
          />
          <div v-if="errors.age" class="invalid-feedback d-block">{{ errors.age }}</div>
        </div>

        <div class="col-12 col-sm-4">
          <label for="cgpa" class="form-label small fw-semibold text-secondary">CGPA</label>
          <input
            type="number"
            step="0.01"
            min="0"
            max="10"
            class="form-control"
            :class="{ 'is-invalid': errors.cgpa }"
            id="cgpa"
            v-model="student.cgpa"
            placeholder="e.g. 8.50"
            required
          />
          <div v-if="errors.cgpa" class="invalid-feedback d-block">{{ errors.cgpa }}</div>
        </div>

        <div class="col-12 col-sm-4">
          <label for="branch" class="form-label small fw-semibold text-secondary">Branch</label>
          <input type="text" class="form-control" id="branch" v-model="student.branch" placeholder="e.g. CSE" required />
        </div>
      </div>

      <button type="submit" class="btn btn-primary w-100 fw-semibold py-2 mt-4 mb-3" :disabled="isSubmitting">
        <UserPlus :size="16" />
        <span>{{ isSubmitting ? "Creating Account..." : "Create Student Account" }}</span>
      </button>
    </form>

    <div class="text-center border-top pt-3">
      <router-link to="/" class="small text-decoration-none fw-semibold text-coral">
        Already have an account? Sign in
      </router-link>
    </div>
  </AuthLayout>
</template>

<script>
import { Eye, EyeOff, UserPlus } from "lucide-vue-next";
import AuthLayout from "../components/ui/AuthLayout.vue";
import TypingText from "../components/ui/TypingText.vue";
import PasswordStrengthMeter from "../components/ui/PasswordStrengthMeter.vue";
import FormBanner from "../components/ui/FormBanner.vue";
import { registerStudent } from "../services/api";
import { validateEmail, validateCgpa, validateAge, validatePhone } from "../utils/validation";

export default {
  name: "StudentRegister",
  components: {
    AuthLayout,
    TypingText,
    PasswordStrengthMeter,
    FormBanner,
    Eye,
    EyeOff,
    UserPlus,
  },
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
        resume: null,
      },
      showPassword: false,
      isSubmitting: false,
      message: "",
      success: false,
    };
  },
  computed: {
    errors() {
      return {
        email: validateEmail(this.student.email),
        phone: validatePhone(this.student.phone),
        age: validateAge(this.student.age),
        cgpa: validateCgpa(this.student.cgpa),
      };
    },
  },
  methods: {
    async register() {
      const firstErr = Object.values(this.errors).find(Boolean);
      if (firstErr) {
        this.success = false;
        this.message = firstErr;
        return;
      }
      this.isSubmitting = true;
      try {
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
            resume: null,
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
