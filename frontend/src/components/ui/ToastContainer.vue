<template>
  <div class="toast-stack position-fixed" aria-live="polite" aria-atomic="true">
    <TransitionGroup name="toast-slide">
      <div
        v-for="toast in toasts"
        :key="toast.id"
        class="portal-toast d-flex align-items-center gap-2"
        :class="`toast-${toast.type}`"
        role="status"
      >
        <span class="toast-icon-wrap flex-shrink-0">
          <component :is="iconFor(toast.type)" :size="15" />
        </span>
        <span class="toast-msg flex-grow-1">{{ toast.message }}</span>
        <button
          type="button"
          class="btn-close-toast flex-shrink-0"
          aria-label="Close notification"
          @click="removeToast(toast.id)"
        >
          <X :size="13" />
        </button>
      </div>
    </TransitionGroup>
  </div>
</template>

<script setup>
import { CheckCircle2, AlertCircle, AlertTriangle, Info, X } from "lucide-vue-next";
import { useToast } from "../../composables/useToast";

const { toasts, removeToast } = useToast();

function iconFor(type) {
  switch (type) {
    case "success":
      return CheckCircle2;
    case "error":
      return AlertCircle;
    case "warning":
      return AlertTriangle;
    default:
      return Info;
  }
}
</script>

<style scoped>
.toast-stack {
  z-index: 1090;
  bottom: 4.85rem;
  right: 1.25rem;
  max-width: calc(100vw - 2.5rem);
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.5rem;
  pointer-events: none;
}

.portal-toast {
  pointer-events: auto;
  min-width: 240px;
  max-width: 360px;
  background: rgba(24, 28, 39, 0.72);
  backdrop-filter: blur(18px) saturate(160%);
  -webkit-backdrop-filter: blur(18px) saturate(160%);
  color: rgba(255, 255, 255, 0.94);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 14px;
  padding: 0.62rem 0.8rem;
  box-shadow:
    0 12px 30px rgba(15, 23, 42, 0.18),
    inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

.toast-icon-wrap {
  width: 24px;
  height: 24px;
  border-radius: 8px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.toast-msg {
  font-size: 0.83rem;
  font-weight: 500;
  line-height: 1.35;
  letter-spacing: -0.005em;
}

.toast-success .toast-icon-wrap {
  background: rgba(16, 185, 129, 0.16);
  color: #34D399;
}

.toast-error .toast-icon-wrap {
  background: rgba(239, 68, 68, 0.16);
  color: #F87171;
}

.toast-warning .toast-icon-wrap {
  background: rgba(245, 158, 11, 0.16);
  color: #FBBF24;
}

.toast-info .toast-icon-wrap {
  background: rgba(239, 131, 84, 0.18);
  color: #EF8354;
}

.btn-close-toast {
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.55);
  width: 22px;
  height: 22px;
  border-radius: 6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  line-height: 1;
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.btn-close-toast:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #FFFFFF;
}

.toast-slide-enter-active,
.toast-slide-leave-active {
  transition: opacity 0.24s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
}

.toast-slide-enter-from,
.toast-slide-leave-to {
  opacity: 0;
  transform: translateY(8px) scale(0.97);
}

@media (prefers-reduced-motion: reduce) {
  .toast-slide-enter-active,
  .toast-slide-leave-active {
    transition: none !important;
  }
}
</style>
