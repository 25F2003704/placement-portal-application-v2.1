<template>
  <EmergingDialog
    :visible="visible"
    max-width="460px"
    theme="glass-light"
    @close="$emit('close')"
  >
    <div class="cp-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-3 min-w-0">
        <div class="cp-header-icon">
          <KeyRound :size="17" class="text-coral" />
        </div>
        <div class="min-w-0">
          <h5 class="cp-modal-title text-truncate mb-0">Change Password</h5>
          <p class="cp-modal-subtitle mb-0">Update your account security credentials</p>
        </div>
      </div>
      <button type="button" class="cp-close-btn" aria-label="Close" @click="$emit('close')">
        <X :size="18" />
      </button>
    </div>

    <form @submit.prevent="handleSubmit">
      <div class="p-4 d-flex flex-column gap-3">
        <FormBanner v-if="bannerMessage" :message="bannerMessage" :type="bannerSuccess ? 'success' : 'error'" />

        <div>
          <label for="cp-current" class="form-label small fw-semibold text-secondary mb-1">Current Password</label>
          <input
            id="cp-current"
            v-model="form.current_password"
            :type="showPasswords ? 'text' : 'password'"
            class="form-control"
            placeholder="Enter current password"
            required
          />
        </div>

        <div>
          <label for="cp-new" class="form-label small fw-semibold text-secondary mb-1">New Password</label>
          <div class="input-group">
            <input
              id="cp-new"
              v-model="form.new_password"
              :type="showPasswords ? 'text' : 'password'"
              class="form-control"
              placeholder="Create new password (min 6 chars)"
              minlength="6"
              required
            />
            <button
              type="button"
              class="btn btn-outline-ink px-3"
              :aria-label="showPasswords ? 'Hide passwords' : 'Show passwords'"
              @click="showPasswords = !showPasswords"
            >
              <EyeOff v-if="showPasswords" :size="15" />
              <Eye v-else :size="15" />
            </button>
          </div>
          <PasswordStrengthMeter :password="form.new_password" class="mt-2" />
        </div>

        <div>
          <label for="cp-confirm" class="form-label small fw-semibold text-secondary mb-1">Confirm New Password</label>
          <input
            id="cp-confirm"
            v-model="form.confirm_password"
            :type="showPasswords ? 'text' : 'password'"
            class="form-control"
            placeholder="Re-enter new password"
            required
          />
        </div>
      </div>

      <div class="cp-modal-footer px-4 py-3 d-flex justify-content-end gap-2">
        <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Cancel</button>
        <button type="submit" class="btn btn-primary btn-sm px-4" :disabled="submitting">
          {{ submitting ? "Updating..." : "Update Password" }}
        </button>
      </div>
    </form>
  </EmergingDialog>
</template>

<script setup>
import { reactive, ref, watch } from "vue";
import { KeyRound, X, Eye, EyeOff } from "lucide-vue-next";
import EmergingDialog from "./EmergingDialog.vue";
import PasswordStrengthMeter from "./PasswordStrengthMeter.vue";
import FormBanner from "./FormBanner.vue";
import { changePassword } from "../../services/api";

const props = defineProps({
  visible: { type: Boolean, default: false },
});

const emit = defineEmits(["close"]);

const showPasswords = ref(false);
const submitting = ref(false);
const bannerMessage = ref("");
const bannerSuccess = ref(false);

const form = reactive({
  current_password: "",
  new_password: "",
  confirm_password: "",
});

watch(
  () => props.visible,
  (isOpen) => {
    if (isOpen) {
      form.current_password = "";
      form.new_password = "";
      form.confirm_password = "";
      bannerMessage.value = "";
      bannerSuccess.value = false;
    }
  }
);

async function handleSubmit() {
  if (form.new_password !== form.confirm_password) {
    bannerSuccess.value = false;
    bannerMessage.value = "New password and confirmation do not match.";
    return;
  }
  submitting.value = true;
  bannerMessage.value = "";
  try {
    const res = await changePassword({
      current_password: form.current_password,
      new_password: form.new_password,
    });
    bannerSuccess.value = !!res?.success;
    bannerMessage.value = res?.message || (res?.success ? "Password updated." : "Could not update password.");
    if (res?.success) {
      setTimeout(() => emit("close"), 900);
    }
  } finally {
    submitting.value = false;
  }
}
</script>

<style scoped>
.cp-modal-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.cp-header-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: rgba(239, 131, 84, 0.12);
  border: 1px solid rgba(239, 131, 84, 0.22);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.cp-modal-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.cp-modal-subtitle {
  font-size: 0.77rem;
  color: var(--sunset-slate, #4f5d75);
  margin-top: 1px;
}

.cp-close-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid transparent;
  background: transparent;
  color: #64748b;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  outline: none;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.cp-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.cp-modal-footer {
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}
</style>
