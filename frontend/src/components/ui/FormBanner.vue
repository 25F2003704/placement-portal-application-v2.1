<template>
  <Transition name="banner-pop">
    <div
      v-if="message"
      class="form-banner d-flex align-items-center gap-2 mb-3"
      :class="[
        success ? 'is-success' : 'is-error',
        { 'is-dark': darkSurface },
      ]"
      role="status"
    >
      <span class="banner-icon flex-shrink-0">
        <CheckCircle2 v-if="success" :size="15" />
        <AlertCircle v-else :size="15" />
      </span>
      <span class="banner-text flex-grow-1">{{ message }}</span>
    </div>
  </Transition>
</template>

<script setup>
import { CheckCircle2, AlertCircle } from "lucide-vue-next";

defineProps({
  message: { type: String, default: "" },
  success: { type: Boolean, default: false },
  darkSurface: { type: Boolean, default: false },
});
</script>

<style scoped>
.form-banner {
  padding: 0.6rem 0.85rem;
  border-radius: 10px;
  font-size: 0.82rem;
  font-weight: 500;
  line-height: 1.35;
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}

.banner-icon {
  width: 22px;
  height: 22px;
  border-radius: 6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.form-banner.is-success {
  background: rgba(16, 185, 129, 0.12);
  border: 1px solid rgba(16, 185, 129, 0.28);
  color: #065f46;
}

.form-banner.is-success .banner-icon {
  background: rgba(16, 185, 129, 0.18);
  color: #059669;
}

.form-banner.is-error {
  background: rgba(239, 68, 68, 0.1);
  border: 1px solid rgba(239, 68, 68, 0.26);
  color: #991b1b;
}

.form-banner.is-error .banner-icon {
  background: rgba(239, 68, 68, 0.16);
  color: #dc2626;
}

.form-banner.is-dark.is-success {
  background: rgba(16, 185, 129, 0.16);
  border-color: rgba(52, 211, 153, 0.34);
  color: #a7f3d0;
}

.form-banner.is-dark.is-success .banner-icon {
  background: rgba(16, 185, 129, 0.24);
  color: #34d399;
}

.form-banner.is-dark.is-error {
  background: rgba(239, 68, 68, 0.16);
  border-color: rgba(248, 113, 113, 0.36);
  color: #fecaca;
}

.form-banner.is-dark.is-error .banner-icon {
  background: rgba(239, 68, 68, 0.24);
  color: #f87171;
}

.banner-pop-enter-active,
.banner-pop-leave-active {
  transition: opacity 0.2s ease, transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
}

.banner-pop-enter-from,
.banner-pop-leave-to {
  opacity: 0;
  transform: translateY(-4px) scale(0.985);
}
</style>
