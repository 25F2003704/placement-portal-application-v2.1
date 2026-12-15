<template>
  <Teleport to="body">
    <!-- Anchored ConfirmPopup when target element is provided -->
    <Transition name="popup-spring">
      <div
        v-if="confirmState.visible && confirmState.targetRect"
        ref="popupRef"
        class="confirm-popup shadow-lg p-3"
        :style="popupStyle"
        role="alertdialog"
        aria-modal="true"
      >
        <div class="d-flex align-items-start gap-2 mb-3">
          <AlertTriangle :size="18" class="flex-shrink-0 mt-1" :class="confirmState.variant === 'danger' ? 'text-danger' : 'text-coral'" />
          <div class="small text-dark fw-medium">{{ confirmState.message }}</div>
        </div>
        <div class="d-flex justify-content-end gap-2">
          <button type="button" class="btn btn-outline-ink btn-sm px-2 py-1" @click="handleCancel">
            {{ confirmState.cancelText }}
          </button>
          <button
            type="button"
            class="btn btn-sm px-2 py-1"
            :class="confirmState.variant === 'danger' ? 'btn-danger' : 'btn-primary'"
            @click="handleConfirm"
          >
            {{ confirmState.confirmText }}
          </button>
        </div>
      </div>
    </Transition>

    <!-- Centered Fallback Dialog when no target is provided -->
    <div
      v-if="confirmState.visible && !confirmState.targetRect"
      class="confirm-backdrop d-flex align-items-center justify-content-center p-3"
      @click.self="handleCancel"
    >
      <div class="confirm-dialog bg-white shadow-lg p-4" role="dialog" aria-modal="true">
        <div class="d-flex align-items-start gap-3 mb-3">
          <div class="confirm-icon flex-shrink-0" :class="`icon-${confirmState.variant}`">
            <AlertTriangle :size="20" />
          </div>
          <div>
            <h6 class="fw-bold mb-1 text-dark">{{ confirmState.title }}</h6>
            <p class="small text-muted mb-0">{{ confirmState.message }}</p>
          </div>
        </div>
        <div class="d-flex justify-content-end gap-2 mt-4">
          <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="handleCancel">
            {{ confirmState.cancelText }}
          </button>
          <button
            type="button"
            class="btn btn-sm px-3"
            :class="confirmState.variant === 'danger' ? 'btn-danger' : 'btn-primary'"
            @click="handleConfirm"
          >
            {{ confirmState.confirmText }}
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from "vue";
import { AlertTriangle } from "lucide-vue-next";
import { useConfirm } from "../../composables/useConfirm";

const { confirmState, handleConfirm, handleCancel } = useConfirm();
const popupRef = ref(null);

const popupStyle = computed(() => {
  const rect = confirmState.targetRect;
  if (!rect) return {};

  const width = 280;
  const vw = window.innerWidth || 1200;
  const vh = window.innerHeight || 800;

  // Prefer placing below; flip above if near bottom
  const showAbove = rect.bottom + 130 > vh && rect.top > 130;
  const top = showAbove ? rect.top - 8 : rect.bottom + 8;
  const left = Math.min(Math.max(12, rect.right - width), vw - width - 12);

  return {
    top: `${top}px`,
    left: `${left}px`,
    width: `${width}px`,
    transform: showAbove ? "translateY(-100%)" : "none",
  };
});

function onDocClick(e) {
  if (!confirmState.visible || !confirmState.targetRect) return;
  if (popupRef.value && !popupRef.value.contains(e.target)) {
    // Ignore the initial click that opened it
    const r = confirmState.targetRect;
    const insideTrigger =
      e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
    if (!insideTrigger) handleCancel();
  }
}

function onKeydown(e) {
  if (e.key === "Escape" && confirmState.visible) {
    handleCancel();
  }
}

onMounted(() => {
  document.addEventListener("mousedown", onDocClick);
  document.addEventListener("keydown", onKeydown);
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", onDocClick);
  document.removeEventListener("keydown", onKeydown);
});
</script>

<style scoped>
.confirm-popup {
  position: fixed;
  z-index: 1095;
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.55);
  box-shadow: 0 18px 42px -10px rgba(45, 49, 66, 0.32);
}

.popup-spring-enter-active,
.popup-spring-leave-active {
  transition: opacity 0.16s cubic-bezier(0.16, 1, 0.3, 1), transform 0.16s cubic-bezier(0.16, 1, 0.3, 1);
}

.popup-spring-enter-from,
.popup-spring-leave-to {
  opacity: 0;
  transform: scale(0.95);
}

.confirm-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(45, 49, 66, 0.52);
  backdrop-filter: blur(2px);
  z-index: 1085;
}

.confirm-dialog {
  width: 100%;
  max-width: 420px;
  border-radius: var(--radius-lg);
  border: 1px solid var(--portal-border);
}

.confirm-icon {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
}

.icon-danger {
  background: rgba(220, 38, 38, 0.12);
  color: #DC2626;
}

.icon-warning {
  background: rgba(239, 131, 84, 0.16);
  color: #E06D3B;
}
</style>
