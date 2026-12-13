<template>
  <div class="hero-page min-vh-100 d-flex flex-column text-white position-relative">
    <div class="hero-fibers-bg">
      <GhostFibers
        glow-color="#C85D32"
        line-color="#EF8354"
        secondary-color="#364156"
        gradient="depth"
        fiber-style="lines"
        hover-effect="focus"
        :mouse-interaction="true"
        :pulse-on-click="true"
        :intro="true"
        :light-mode="false"
        :vignette="0.68"
        :glow="0.72"
        :brightness="0.68"
        :dpr="1.25"
      />
    </div>

    <header class="hero-navbar sticky-top px-3 px-md-4 py-2">
      <div class="container-xl px-0 d-flex align-items-center justify-content-between gap-3">
        <router-link to="/" class="text-decoration-none d-inline-flex align-items-center">
          <SkillBridgeLogo :size="40" :show-tagline="true" :show-version="true" />
        </router-link>

        <nav class="d-none d-md-flex align-items-center gap-4">
          <a href="#workflow" class="hero-nav-link">How It Works</a>
          <a href="#sign-in" class="hero-nav-link" @click="setAuthMode('login')">Sign In</a>
        </nav>

        <div class="d-flex align-items-center gap-2">
          <button
            type="button"
            class="btn btn-sm btn-hero-ghost d-none d-sm-inline-flex"
            @click="setAuthMode('student')"
          >
            Register
          </button>
          <OrganicButton
            label="Sign In"
            size="sm"
            variant-color="primary"
            @click="setAuthMode('login')"
          />
        </div>
      </div>
    </header>

    <!-- FOLD 1: Hero + Morphing Auth Card -->
    <section class="hero-stage min-hero-fold d-flex align-items-center position-relative py-5">
      <div class="container-xl px-3 px-md-4">
        <div class="row align-items-center g-5">
          <div class="col-12 col-lg-6">
            <p class="hero-kicker mb-2">Skillbridge · Skills to Opportunities</p>
            <h1 class="hero-headline fw-bold mb-3">
              Campus placements,
              <span class="d-block text-coral">in one place.</span>
            </h1>
            <p class="hero-subcopy mb-4">
              Students browse eligible drives and track applications. Companies publish roles and schedule interviews. Placement teams oversee approvals.
            </p>

            <div class="d-flex flex-wrap align-items-center gap-3 mb-4">
              <OrganicButton
                label="Student Register"
                size="lg"
                :variant-color="authMode === 'student' ? 'primary' : 'secondary'"
                @click="setAuthMode('student')"
              />
              <OrganicButton
                label="Company Register"
                size="lg"
                :variant-color="authMode === 'company' ? 'primary' : 'slate'"
                @click="setAuthMode('company')"
              />
            </div>

            <a href="#workflow" class="scroll-cue d-inline-flex align-items-center gap-2 text-decoration-none">
              <span class="scroll-mouse">
                <span class="scroll-wheel"></span>
              </span>
              <span>How it works</span>
              <ChevronDown :size="15" />
            </a>
          </div>

          <div id="sign-in" class="col-12 col-lg-6 d-flex justify-content-center justify-content-lg-end">
            <div class="glass-card-stage w-100" :style="{ maxWidth: authMode === 'login' ? '450px' : '520px' }">
              <span class="glass-ring glass-ring-top" aria-hidden="true"></span>
              <span class="glass-ring glass-ring-bottom" aria-hidden="true"></span>
              <span class="glass-ring-wire" aria-hidden="true"></span>

              <div class="floating-login-card text-white p-4 p-md-5 w-100">
              <Transition name="auth-swap" mode="out-in">
                <!-- LOGIN MODE -->
                <div v-if="authMode === 'login'" key="login">
                  <p class="auth-eyebrow mb-2">Portal Access</p>
                  <h2 class="h4 fw-bold mb-1">Sign in</h2>
                  <p class="text-muted small mb-4">Enter your credentials to open your dashboard.</p>

                  <FormBanner :message="message" :success="success" :dark-surface="true" />

                  <form @submit.prevent="handleLogin">
                    <div class="mb-3">
                      <label for="hero-email" class="form-label small fw-semibold text-secondary">Email Address</label>
                      <input
                        type="email"
                        id="hero-email"
                        class="form-control"
                        :class="{ 'is-invalid': loginEmailError }"
                        v-model="email"
                        placeholder="you@example.com"
                        required
                      />
                      <div v-if="loginEmailError" class="invalid-feedback d-block">{{ loginEmailError }}</div>
                    </div>

                    <div class="mb-3">
                      <div class="d-flex justify-content-between align-items-center mb-1">
                        <label for="hero-password" class="form-label small fw-semibold text-secondary mb-0">Password</label>
                        <button
                          type="button"
                          class="btn-switch-link small"
                          @click="setAuthMode('forgot')"
                        >
                          Forgot Password?
                        </button>
                      </div>
                      <div class="input-group">
                        <input
                          :type="showPassword ? 'text' : 'password'"
                          id="hero-password"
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

                  <div class="text-center border-top pt-3 small text-muted">
                    New here?
                    <button type="button" class="btn-switch-link ms-1" @click="setAuthMode('student')">Student</button>
                    ·
                    <button type="button" class="btn-switch-link" @click="setAuthMode('company')">Company</button>
                  </div>
                </div>

                <!-- FORGOT / RESET PASSWORD MODE -->
                <div v-else-if="authMode === 'forgot'" key="forgot">
                  <div class="d-flex align-items-center justify-content-between mb-3">
                    <div>
                      <p class="auth-eyebrow mb-1">Account Recovery</p>
                      <h2 class="h4 fw-bold mb-0">{{ resetStep === 'request' ? 'Reset password' : 'Set new password' }}</h2>
                    </div>
                    <button type="button" class="btn btn-sm btn-outline-ink px-2" @click="setAuthMode('login')">Back</button>
                  </div>

                  <FormBanner v-if="message" :message="message" :type="success ? 'success' : 'error'" class="mb-3" />

                  <form v-if="resetStep === 'request'" @submit.prevent="handleForgotPassword">
                    <div class="mb-3">
                      <label for="forgot-email" class="form-label small fw-semibold text-secondary">Account Email</label>
                      <input
                        id="forgot-email"
                        v-model="forgotEmail"
                        type="email"
                        class="form-control"
                        placeholder="you@example.com"
                        required
                      />
                    </div>
                    <OrganicButton
                      type="submit"
                      :label="isSubmitting ? 'Sending Link...' : 'Send Reset Link'"
                      size="md"
                      variant-color="primary"
                      :full-width="true"
                      :disabled="isSubmitting"
                    />
                    <div class="text-center mt-3">
                      <button type="button" class="btn-switch-link small" @click="resetStep = 'reset'">
                        Already have a reset token?
                      </button>
                    </div>
                  </form>

                  <form v-else @submit.prevent="handleResetPassword">
                    <div class="mb-3">
                      <label for="reset-token" class="form-label small fw-semibold text-secondary">Reset Token</label>
                      <input
                        id="reset-token"
                        v-model="resetToken"
                        type="text"
                        class="form-control"
                        placeholder="Paste token from email"
                        required
                      />
                    </div>
                    <div class="mb-3">
                      <label for="reset-new-pw" class="form-label small fw-semibold text-secondary">New Password</label>
                      <input
                        id="reset-new-pw"
                        v-model="resetNewPassword"
                        :type="showPassword ? 'text' : 'password'"
                        class="form-control"
                        placeholder="Create new password (min 6 chars)"
                        minlength="6"
                        required
                      />
                      <PasswordStrengthMeter :password="resetNewPassword" :dark-surface="true" class="mt-2" />
                    </div>
                    <OrganicButton
                      type="submit"
                      :label="isSubmitting ? 'Resetting...' : 'Reset Password'"
                      size="md"
                      variant-color="primary"
                      :full-width="true"
                      :disabled="isSubmitting"
                    />
                  </form>
                </div>

                <!-- STUDENT REGISTER MODE -->
                <div v-else-if="authMode === 'student'" key="student">
                  <p class="auth-eyebrow mb-2">Student Onboarding</p>
                  <h2 class="h4 fw-bold mb-1">Student Registration</h2>
                  <p class="text-muted small mb-3">Complete your academic profile to get started.</p>

                  <FormBanner :message="message" :success="success" :dark-surface="true" />

                  <form @submit.prevent="handleStudentRegister">
                    <div class="row g-2 g-md-3">
                      <div class="col-12 col-sm-6">
                        <label for="s-name" class="form-label small fw-semibold text-secondary">Full Name</label>
                        <input type="text" class="form-control" id="s-name" v-model="student.name" placeholder="Enter full name" required />
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="s-email" class="form-label small fw-semibold text-secondary">Email</label>
                        <input
                          type="email"
                          class="form-control"
                          :class="{ 'is-invalid': studentErrors.email }"
                          id="s-email"
                          v-model="student.email"
                          placeholder="student@college.edu"
                          required
                        />
                        <div v-if="studentErrors.email" class="invalid-feedback d-block">{{ studentErrors.email }}</div>
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="s-password" class="form-label small fw-semibold text-secondary">Password</label>
                        <div class="input-group">
                          <input
                            :type="showPassword ? 'text' : 'password'"
                            class="form-control"
                            id="s-password"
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
                        <PasswordStrengthMeter :password="student.password" :dark-surface="true" />
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="s-phone" class="form-label small fw-semibold text-secondary">Phone</label>
                        <input
                          type="tel"
                          class="form-control"
                          :class="{ 'is-invalid': studentErrors.phone }"
                          id="s-phone"
                          v-model="student.phone"
                          placeholder="Phone number"
                          required
                        />
                        <div v-if="studentErrors.phone" class="invalid-feedback d-block">{{ studentErrors.phone }}</div>
                      </div>
                      <div class="col-4">
                        <label for="s-age" class="form-label small fw-semibold text-secondary">Age</label>
                        <input
                          type="number"
                          min="15"
                          max="60"
                          class="form-control"
                          :class="{ 'is-invalid': studentErrors.age }"
                          id="s-age"
                          v-model="student.age"
                          placeholder="Age"
                          required
                        />
                        <div v-if="studentErrors.age" class="invalid-feedback d-block">{{ studentErrors.age }}</div>
                      </div>
                      <div class="col-4">
                        <label for="s-cgpa" class="form-label small fw-semibold text-secondary">CGPA</label>
                        <input
                          type="number"
                          step="0.01"
                          min="0"
                          max="10"
                          class="form-control"
                          :class="{ 'is-invalid': studentErrors.cgpa }"
                          id="s-cgpa"
                          v-model="student.cgpa"
                          placeholder="8.50"
                          required
                        />
                        <div v-if="studentErrors.cgpa" class="invalid-feedback d-block">{{ studentErrors.cgpa }}</div>
                      </div>
                      <div class="col-4">
                        <label for="s-branch" class="form-label small fw-semibold text-secondary">Branch</label>
                        <input type="text" class="form-control" id="s-branch" v-model="student.branch" placeholder="CSE" required />
                      </div>
                    </div>

                    <div class="mt-4 mb-3">
                      <OrganicButton
                        type="submit"
                        :label="isSubmitting ? 'Creating Account...' : 'Create Student Account'"
                        size="md"
                        variant-color="primary"
                        :full-width="true"
                        :disabled="isSubmitting"
                      >
                        <template #icon>
                          <UserPlus :size="16" />
                        </template>
                      </OrganicButton>
                    </div>
                  </form>

                  <div class="text-center border-top pt-3 small text-muted">
                    Already have an account?
                    <button type="button" class="btn-switch-link ms-1" @click="setAuthMode('login')">Sign in</button>
                  </div>
                </div>

                <!-- COMPANY REGISTER MODE -->
                <div v-else key="company">
                  <p class="auth-eyebrow mb-2">Recruiter Partner</p>
                  <h2 class="h4 fw-bold mb-1">Register Your Company</h2>
                  <p class="text-muted small mb-3">Accounts are activated after administrator approval.</p>

                  <FormBanner :message="message" :success="success" :dark-surface="true" />

                  <form @submit.prevent="handleCompanyRegister">
                    <div class="row g-2 g-md-3">
                      <div class="col-12 col-sm-6">
                        <label for="c-name" class="form-label small fw-semibold text-secondary">Company Name</label>
                        <input type="text" class="form-control" id="c-name" v-model="company.name" placeholder="Company name" required />
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="c-email" class="form-label small fw-semibold text-secondary">Email</label>
                        <input
                          type="email"
                          class="form-control"
                          :class="{ 'is-invalid': companyErrors.email }"
                          id="c-email"
                          v-model="company.email"
                          placeholder="hr@company.com"
                          required
                        />
                        <div v-if="companyErrors.email" class="invalid-feedback d-block">{{ companyErrors.email }}</div>
                      </div>
                      <div class="col-12">
                        <label for="c-password" class="form-label small fw-semibold text-secondary">Password</label>
                        <div class="input-group">
                          <input
                            :type="showPassword ? 'text' : 'password'"
                            class="form-control"
                            id="c-password"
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
                        <PasswordStrengthMeter :password="company.password" :dark-surface="true" />
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="c-industry" class="form-label small fw-semibold text-secondary">Industry</label>
                        <input type="text" class="form-control" id="c-industry" v-model="company.industry" placeholder="Software / FinTech" required />
                      </div>
                      <div class="col-12 col-sm-6">
                        <label for="c-hr" class="form-label small fw-semibold text-secondary">HR Contact Name</label>
                        <input type="text" class="form-control" id="c-hr" v-model="company.hr_name" placeholder="HR name" required />
                      </div>
                      <div class="col-12">
                        <label for="c-website" class="form-label small fw-semibold text-secondary">Website</label>
                        <input
                          type="text"
                          class="form-control"
                          :class="{ 'is-invalid': companyErrors.website }"
                          id="c-website"
                          v-model="company.website"
                          placeholder="https://company.com"
                          @blur="company.website = normalizeWebsiteUrl(company.website)"
                        />
                        <div v-if="companyErrors.website" class="invalid-feedback d-block">{{ companyErrors.website }}</div>
                      </div>
                    </div>

                    <div class="mt-4 mb-3">
                      <OrganicButton
                        type="submit"
                        :label="isSubmitting ? 'Submitting...' : 'Register Company'"
                        size="md"
                        variant-color="primary"
                        :full-width="true"
                        :disabled="isSubmitting"
                      >
                        <template #icon>
                          <Building2 :size="16" />
                        </template>
                      </OrganicButton>
                    </div>
                  </form>

                  <div class="text-center border-top pt-3 small text-muted">
                    Already have an account?
                    <button type="button" class="btn-switch-link ms-1" @click="setAuthMode('login')">Sign in</button>
                  </div>
                </div>
              </Transition>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- FOLD 2: Clean Editorial Scroll Section -->
    <section id="workflow" class="scroll-band position-relative py-5">
      <div class="container-xl px-3 px-md-4 py-4">
        <div class="row g-4 mb-4 scroll-reveal" :class="{ 'is-visible': revealed.workflow }" data-reveal="workflow">
          <div class="col-12 col-lg-5">
            <span class="hero-kicker d-block mb-2">Placement Process</span>
            <h2 class="fw-bold text-white mb-0">Four steps from profile to offer</h2>
          </div>
          <div class="col-12 col-lg-7 d-flex align-items-end">
            <p class="small mb-0" style="color: rgba(255, 255, 255, 0.7);">
              Every account, drive, and interview stage is managed directly inside Skillbridge with role-based access for students, recruiters, and admins.
            </p>
          </div>
        </div>

        <div class="row g-4 pt-2">
          <div
            v-for="(item, idx) in workflowSteps"
            :key="item.step"
            class="col-12 col-sm-6 col-lg-3 scroll-reveal"
            :class="{ 'is-visible': revealed.workflow }"
            :style="{ transitionDelay: `${idx * 70}ms` }"
          >
            <div class="editorial-step pt-3 h-100">
              <div class="step-index mb-2">{{ item.step }}</div>
              <h3 class="h6 fw-bold text-white mb-2">{{ item.title }}</h3>
              <p class="small mb-0" style="color: rgba(255, 255, 255, 0.68);">{{ item.desc }}</p>
            </div>
          </div>
        </div>

        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mt-5 pt-4 border-top border-white border-opacity-10">
          <div class="d-flex flex-wrap align-items-center gap-4 small">
            <button type="button" class="btn-footer-link" @click="scrollToAuth('student')">
              Student Onboarding →
            </button>
            <button type="button" class="btn-footer-link" @click="scrollToAuth('company')">
              Recruiter Registration →
            </button>
            <button type="button" class="btn-footer-link text-coral" @click="scrollToAuth('login')">
              Sign In ↑
            </button>
          </div>
          <span class="small" style="color: rgba(255, 255, 255, 0.5);">Skillbridge v2.1</span>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onBeforeUnmount } from "vue";
import { useRouter } from "vue-router";
import { Eye, EyeOff, LogIn, UserPlus, Building2, ChevronDown } from "lucide-vue-next";
import GhostFibers from "../components/ui/GhostFibers.vue";
import SkillBridgeLogo from "../components/ui/SkillBridgeLogo.vue";
import OrganicButton from "../components/ui/OrganicButton.vue";
import PasswordStrengthMeter from "../components/ui/PasswordStrengthMeter.vue";
import FormBanner from "../components/ui/FormBanner.vue";
import { login as loginUser, registerStudent, registerCompany, forgotPassword, resetPassword } from "../services/api";
import { useFiberTransition } from "../composables/useFiberTransition";
import { validateEmail, validateCgpa, validateAge, validatePhone, validateUrl, normalizeWebsiteUrl } from "../utils/validation";

const router = useRouter();
const { triggerFiberTransition } = useFiberTransition();

const authMode = ref("login"); // 'login' | 'student' | 'company' | 'forgot'
const resetStep = ref("request"); // 'request' | 'reset'
const forgotEmail = ref("");
const resetToken = ref("");
const resetNewPassword = ref("");
const email = ref("");
const password = ref("");
const showPassword = ref(false);
const isSubmitting = ref(false);
const message = ref("");
const success = ref(false);

const student = reactive({
  name: "",
  email: "",
  password: "",
  age: "",
  cgpa: "",
  phone: "",
  branch: "",
  resume: null,
});

const company = reactive({
  name: "",
  email: "",
  password: "",
  industry: "",
  hr_name: "",
  website: "",
});

function setAuthMode(mode) {
  authMode.value = mode;
  if (mode === "forgot") {
    resetStep.value = "request";
    forgotEmail.value = email.value || "";
  }
  message.value = "";
  success.value = false;
}

async function handleForgotPassword() {
  const err = validateEmail(forgotEmail.value);
  if (err) {
    success.value = false;
    message.value = err;
    return;
  }
  isSubmitting.value = true;
  try {
    const res = await forgotPassword(forgotEmail.value);
    success.value = !!res?.success;
    message.value = res?.message || "If that email exists, a reset link has been sent.";
    if (res?.success) {
      if (res.reset_token) resetToken.value = res.reset_token;
      resetStep.value = "reset";
    }
  } finally {
    isSubmitting.value = false;
  }
}

async function handleResetPassword() {
  isSubmitting.value = true;
  try {
    const res = await resetPassword({
      token: resetToken.value.trim(),
      new_password: resetNewPassword.value,
    });
    success.value = !!res?.success;
    message.value = res?.message || (res?.success ? "Password reset! You can sign in now." : "Reset failed.");
    if (res?.success) {
      setTimeout(() => setAuthMode("login"), 1200);
    }
  } finally {
    isSubmitting.value = false;
  }
}

function scrollToAuth(mode) {
  setAuthMode(mode);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

const revealed = reactive({
  workflow: false,
});

const workflowSteps = [
  {
    step: "01",
    title: "Profile & Resume",
    desc: "Students register with branch and CGPA, and upload a PDF resume.",
  },
  {
    step: "02",
    title: "Approved Drives",
    desc: "Admins approve companies and drives before they appear to eligible students.",
  },
  {
    step: "03",
    title: "Screening & Interviews",
    desc: "Recruiters review resumes, shortlist applicants, and schedule interviews.",
  },
  {
    step: "04",
    title: "Selection & CSV Export",
    desc: "Students track final status updates and export their application history.",
  },
];

const loginEmailError = computed(() => validateEmail(email.value));
const studentErrors = computed(() => ({
  email: validateEmail(student.email),
  phone: validatePhone(student.phone),
  age: validateAge(student.age),
  cgpa: validateCgpa(student.cgpa),
}));
const companyErrors = computed(() => ({
  email: validateEmail(company.email),
  website: validateUrl(company.website),
}));

async function handleLogin() {
  if (loginEmailError.value) {
    success.value = false;
    message.value = loginEmailError.value;
    return;
  }
  isSubmitting.value = true;
  try {
    const response = await loginUser({
      email: email.value,
      password: password.value,
    });

    message.value = response.message;
    success.value = response.success;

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
        await triggerFiberTransition(() => router.push(targetPath));
      }
    }
  } catch (err) {
    success.value = false;
    message.value = err?.message || "Unable to reach the server. Make sure the backend is running on port 5000.";
  } finally {
    isSubmitting.value = false;
  }
}

async function handleStudentRegister() {
  const firstErr = Object.values(studentErrors.value).find(Boolean);
  if (firstErr) {
    success.value = false;
    message.value = firstErr;
    return;
  }
  isSubmitting.value = true;
  try {
    const response = await registerStudent({ ...student });
    message.value = response.message;
    success.value = response.success;

    if (response.success) {
      Object.assign(student, {
        name: "",
        email: "",
        password: "",
        age: "",
        cgpa: "",
        phone: "",
        branch: "",
        resume: null,
      });
    }
  } catch (err) {
    success.value = false;
    message.value = err?.message || "Unable to reach the server. Make sure the backend is running on port 5000.";
  } finally {
    isSubmitting.value = false;
  }
}

async function handleCompanyRegister() {
  company.website = normalizeWebsiteUrl(company.website);
  const firstErr = Object.values(companyErrors.value).find(Boolean);
  if (firstErr) {
    success.value = false;
    message.value = firstErr;
    return;
  }
  isSubmitting.value = true;
  try {
    const response = await registerCompany({ ...company });
    message.value = response.message;
    success.value = response.success;

    if (response.success) {
      Object.assign(company, {
        name: "",
        email: "",
        password: "",
        industry: "",
        hr_name: "",
        website: "",
      });
    }
  } catch (err) {
    success.value = false;
    message.value = err?.message || "Unable to reach the server. Make sure the backend is running on port 5000.";
  } finally {
    isSubmitting.value = false;
  }
}

let observer = null;

onMounted(() => {
  const targets = document.querySelectorAll("[data-reveal]");
  if (!("IntersectionObserver" in window)) {
    revealed.workflow = true;
    return;
  }

  observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const key = entry.target.getAttribute("data-reveal");
          if (key && key in revealed) revealed[key] = true;
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.14 }
  );

  targets.forEach((el) => observer.observe(el));
});

onBeforeUnmount(() => {
  if (observer) observer.disconnect();
});
</script>

<style scoped>
.hero-page {
  background: #06080E;
  overflow-x: hidden;
}

.hero-fibers-bg {
  position: fixed;
  inset: 0;
  z-index: 0;
}

.hero-navbar {
  background: rgba(6, 8, 14, 0.62);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  z-index: 20;
}

.hero-nav-link {
  color: rgba(255, 255, 255, 0.72);
  text-decoration: none;
  font-size: 0.86rem;
  font-weight: 600;
  transition: color 0.15s ease;
}

.hero-nav-link:hover {
  color: #FFFFFF;
}

.btn-hero-ghost {
  color: rgba(255, 255, 255, 0.88);
  border: 1px solid rgba(255, 255, 255, 0.18);
  background: rgba(255, 255, 255, 0.05);
}

.btn-hero-ghost:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #FFFFFF;
}

.min-hero-fold {
  min-height: calc(100vh - 61px);
}

.hero-stage {
  z-index: 2;
  pointer-events: none;
}

.hero-stage :deep(a),
.hero-stage :deep(button),
.floating-login-card,
.scroll-band {
  pointer-events: auto;
}

.hero-stage .hero-kicker {
  font-size: 0.86rem;
  letter-spacing: 0.12em;
}

.hero-headline {
  font-size: clamp(2.5rem, 4.8vw, 3.9rem);
  line-height: 1.07;
  letter-spacing: -0.03em;
}

.hero-subcopy {
  font-size: 1.12rem;
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.78);
  max-width: 560px;
}

.scroll-cue {
  color: rgba(255, 255, 255, 0.76);
  font-size: 0.92rem;
  font-weight: 600;
  transition: color 0.15s ease;
}

.scroll-cue:hover {
  color: #EF8354;
}

.scroll-mouse {
  width: 18px;
  height: 28px;
  border: 1.5px solid rgba(255, 255, 255, 0.45);
  border-radius: 999px;
  display: inline-flex;
  justify-content: center;
  padding-top: 5px;
}

.scroll-wheel {
  width: 3px;
  height: 6px;
  border-radius: 999px;
  background: #EF8354;
  animation: wheelBounce 1.6s ease-in-out infinite;
}

@keyframes wheelBounce {
  0%, 100% { transform: translateY(0); opacity: 1; }
  60% { transform: translateY(6px); opacity: 0.3; }
}

.glass-card-stage {
  position: relative;
  transition: max-width 0.28s cubic-bezier(0.22, 1, 0.36, 1);
}

.glass-ring {
  position: absolute;
  border-radius: 999px;
  pointer-events: none;
  z-index: 1;
}

.glass-ring-top {
  width: 142px;
  height: 142px;
  top: -42px;
  left: 24px;
  border: 22px solid rgba(239, 131, 84, 0.92);
  box-shadow: 0 0 44px rgba(239, 131, 84, 0.45), inset 0 0 18px rgba(239, 131, 84, 0.25);
}

.glass-ring-bottom {
  width: 176px;
  height: 176px;
  bottom: -48px;
  right: -28px;
  border: 26px solid rgba(255, 255, 255, 0.88);
  box-shadow: 0 0 40px rgba(255, 255, 255, 0.32), inset 0 0 16px rgba(255, 255, 255, 0.18);
}

.glass-ring-wire {
  position: absolute;
  width: 210px;
  height: 210px;
  top: -54px;
  right: -46px;
  border-radius: 999px;
  border: 1.5px solid rgba(255, 255, 255, 0.28);
  pointer-events: none;
  z-index: 1;
}

.floating-login-card {
  position: relative;
  z-index: 2;
  background: linear-gradient(
    155deg,
    rgba(255, 255, 255, 0.11) 0%,
    rgba(255, 255, 255, 0.03) 48%,
    rgba(10, 15, 28, 0.18) 100%
  );
  backdrop-filter: blur(2.5px) saturate(145%) contrast(1.06);
  -webkit-backdrop-filter: blur(2.5px) saturate(145%) contrast(1.06);
  border-radius: 24px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow:
    0 24px 60px -12px rgba(0, 0, 0, 0.65),
    inset 0 1px 1px rgba(255, 255, 255, 0.45),
    inset 0 -1px 2px rgba(255, 255, 255, 0.16);
}

.floating-login-card::before {
  content: "";
  position: absolute;
  inset: 0;
  padding: 1.5px;
  border-radius: inherit;
  background: linear-gradient(
    135deg,
    rgba(255, 255, 255, 0.68) 0%,
    rgba(255, 255, 255, 0.06) 35%,
    rgba(255, 255, 255, 0.04) 65%,
    rgba(255, 255, 255, 0.48) 100%
  );
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}

.floating-login-card h4,
.floating-login-card .auth-eyebrow {
  text-shadow: 0 1px 8px rgba(6, 8, 14, 0.65);
}

.floating-login-card :deep(.text-muted) {
  color: rgba(255, 255, 255, 0.74) !important;
  text-shadow: 0 1px 6px rgba(6, 8, 14, 0.6);
}

.floating-login-card :deep(.text-secondary),
.floating-login-card :deep(.form-label) {
  color: rgba(255, 255, 255, 0.88) !important;
  text-shadow: 0 1px 6px rgba(6, 8, 14, 0.6);
}

.floating-login-card :deep(.form-control) {
  background: rgba(10, 15, 28, 0.34);
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  border: 1px solid rgba(255, 255, 255, 0.24);
  color: #FFFFFF;
  border-radius: 10px;
}

.floating-login-card :deep(.form-control::placeholder) {
  color: rgba(255, 255, 255, 0.42);
}

.floating-login-card :deep(.form-control:focus) {
  background: rgba(255, 255, 255, 0.13);
  border-color: #EF8354;
  box-shadow: 0 0 0 3px rgba(239, 131, 84, 0.22);
  color: #FFFFFF;
}

.floating-login-card :deep(.btn-outline-ink) {
  color: rgba(255, 255, 255, 0.78);
  border-color: rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.06);
}

.floating-login-card :deep(.btn-outline-ink:hover) {
  background: rgba(255, 255, 255, 0.14);
  color: #FFFFFF;
}

.floating-login-card :deep(.border-top) {
  border-color: rgba(255, 255, 255, 0.14) !important;
}

.floating-login-card :deep(.invalid-feedback) {
  color: #fca5a5;
  text-shadow: 0 1px 4px rgba(6, 8, 14, 0.7);
}

.floating-login-card :deep(.form-control.is-invalid) {
  border-color: rgba(248, 113, 113, 0.68) !important;
  box-shadow: 0 0 0 3px rgba(248, 113, 113, 0.2) !important;
}

.auth-eyebrow {
  color: rgba(255, 255, 255, 0.92);
  font-weight: 700;
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.btn-switch-link {
  background: transparent;
  border: none;
  padding: 0;
  color: #EF8354;
  font-weight: 600;
  cursor: pointer;
}

.btn-switch-link:hover {
  text-decoration: underline;
}

.btn-footer-link {
  background: transparent;
  border: none;
  padding: 0;
  color: #FFFFFF;
  font-weight: 600;
  cursor: pointer;
  transition: color 0.15s ease;
}

.btn-footer-link:hover {
  color: #EF8354;
}

/* Seamless Auth Card Morph Transition */
.auth-swap-enter-active,
.auth-swap-leave-active {
  transition: opacity 0.2s cubic-bezier(0.22, 1, 0.36, 1), transform 0.2s cubic-bezier(0.22, 1, 0.36, 1);
}

.auth-swap-enter-from {
  opacity: 0;
  transform: translateY(8px);
}

.auth-swap-leave-to {
  opacity: 0;
  transform: translateY(-6px);
}

.scroll-band {
  z-index: 2;
  background: linear-gradient(180deg, rgba(6, 8, 14, 0.35) 0%, rgba(6, 8, 14, 0.82) 100%);
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.editorial-step {
  border-top: 1px solid rgba(255, 255, 255, 0.16);
  transition: border-color 0.2s ease;
}

.editorial-step:hover {
  border-top-color: #EF8354;
}

.step-index {
  font-family: var(--font-mono, monospace);
  font-size: 0.76rem;
  font-weight: 700;
  color: #EF8354;
}

.scroll-reveal {
  opacity: 0;
  transform: translateY(16px);
  transition:
    opacity 0.45s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}

.scroll-reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
}
</style>
