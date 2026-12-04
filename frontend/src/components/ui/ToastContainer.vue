<template>
  <div class="toast-stack position-fixed bottom-0 end-0 p-3" aria-live="polite" aria-atomic="true">
    <TransitionGroup name="toast-slide">
      <div
        v-for="toast in toasts"
        :key="toast.id"
        class="portal-toast shadow-lg d-flex align-items-start gap-2"
        :class="`toast-${toast.type}`"
        role="status"
      >
        <component :is="iconFor(toast.type)" :size="18" class="flex-shrink-0 mt-1" />
        <span class="small fw-medium flex-grow-1">{{ toast.message }}</span>
        <button
          type="button"
          class="btn-close-toast"
          aria-label="Close notification"
          @click="removeToast(toast.id)"
        >
          <X :size="14" />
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
  max-width: 380px;
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
  pointer-events: none;
}

.portal-toast {
  pointer-events: auto;
  background: #2D3142;
  color: #FFFFFF;
  border-radius: var(--radius-md);
  padding: 0.8rem 0.95rem;
  border-left: 4px solid #EF8354;
}

.toast-success {
  border-left-color: #10B981;
}
.toast-success :deep(svg:first-child) {
  color: #34D399;
}

.toast-error {
  border-left-color: #EF4444;
}
.toast-error :deep(svg:first-child) {
  color: #F87171;
}

.toast-warning {
  border-left-color: #F59E0B;
}
.toast-warning :deep(svg:first-child) {
  color: #FBBF24;
}

.toast-info {
  border-left-color: #EF8354;
}
.toast-info :deep(svg:first-child) {
  color: #EF8354;
}

.btn-close-toast {
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.65);
  padding: 0.15rem;
  line-height: 1;
  cursor: pointer;
}

.btn-close-toast:hover {
  color: #FFFFFF;
}

.toast-slide-enter-active,
.toast-slide-leave-active {
  transition: all 0.22s ease;
}

.toast-slide-enter-from,
.toast-slide-leave-to {
  opacity: 0;
  transform: translateY(10px) scale(0.97);
}
</style>
