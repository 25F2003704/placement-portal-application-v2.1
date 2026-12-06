<template>
  <Teleport to="body">
    <div
      v-if="rendered"
      class="emerging-backdrop d-flex align-items-center justify-content-center p-3"
      :class="{ 'is-backdrop-visible': backdropVisible }"
      :style="{ zIndex }"
      @click.self="closeOnBackdrop ? $emit('close') : null"
    >
      <div
        class="emerging-dialog-box shadow-lg"
        :class="[theme === 'dark' ? 'theme-dark' : 'theme-light', { 'is-scrollable': scrollable }]"
        :style="[boxSizeStyle, motionStyle]"
        role="dialog"
        aria-modal="true"
      >
        <slot />
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, nextTick, onMounted, onBeforeUnmount } from "vue";

const props = defineProps({
  visible: { type: Boolean, default: false },
  originRect: { type: Object, default: null },
  maxWidth: { type: String, default: "720px" },
  theme: { type: String, default: "dark" }, // light | dark
  scrollable: { type: Boolean, default: true },
  closeOnBackdrop: { type: Boolean, default: true },
  zIndex: { type: Number, default: 1070 },
});

const emit = defineEmits(["close"]);

const rendered = ref(false);
const backdropVisible = ref(false);
const motionStyle = ref({});
let closeTimer = null;

const boxSizeStyle = computed(() => ({
  maxWidth: props.maxWidth,
}));

function getOriginTransform() {
  if (props.originRect) {
    const cx = window.innerWidth / 2;
    const cy = window.innerHeight / 2;
    const bx = props.originRect.left + props.originRect.width / 2;
    const by = props.originRect.top + props.originRect.height / 2;
    const dx = bx - cx;
    const dy = by - cy;
    return `translate3d(${dx}px, ${dy}px, 0) scale(0.18)`;
  }
  return "translate3d(0, 14px, 0) scale(0.94)";
}

watch(
  () => props.visible,
  async (isOpen) => {
    if (closeTimer) {
      clearTimeout(closeTimer);
      closeTimer = null;
    }

    if (isOpen) {
      rendered.value = true;
      backdropVisible.value = false;
      motionStyle.value = {
        transform: getOriginTransform(),
        opacity: "0",
      };

      await nextTick();
      requestAnimationFrame(() => {
        requestAnimationFrame(() => {
          backdropVisible.value = true;
          motionStyle.value = {
            transform: "translate3d(0, 0, 0) scale(1)",
            opacity: "1",
          };
        });
      });
    } else if (rendered.value) {
      // Animate back into the origin button before unmounting
      backdropVisible.value = false;
      motionStyle.value = {
        transform: getOriginTransform(),
        opacity: "0",
      };

      closeTimer = setTimeout(() => {
        rendered.value = false;
        motionStyle.value = {};
        closeTimer = null;
      }, 310);
    }
  },
  { immediate: true }
);

function onKeydown(e) {
  if (e.key === "Escape" && props.visible) {
    emit("close");
  }
}

onMounted(() => {
  document.addEventListener("keydown", onKeydown);
});

onBeforeUnmount(() => {
  document.removeEventListener("keydown", onKeydown);
  if (closeTimer) clearTimeout(closeTimer);
});
</script>

<style scoped>
.emerging-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(6, 8, 14, 0);
  backdrop-filter: blur(0px);
  -webkit-backdrop-filter: blur(0px);
  transition: background-color 0.28s ease, backdrop-filter 0.28s ease;
}

.emerging-backdrop.is-backdrop-visible {
  background: rgba(8, 12, 20, 0.34);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
}

.emerging-dialog-box {
  width: 100%;
  border-radius: 16px;
  overflow: hidden;
  transition:
    transform 0.32s cubic-bezier(0.22, 1, 0.36, 1),
    opacity 0.24s ease;
  will-change: transform, opacity;
}

.emerging-dialog-box.is-scrollable {
  max-height: calc(100vh - 2rem);
  display: flex;
  flex-direction: column;
}

.emerging-dialog-box.is-scrollable :deep(.modal-header),
.emerging-dialog-box.is-scrollable :deep(.modal-footer) {
  flex-shrink: 0;
}

.emerging-dialog-box.is-scrollable :deep(form) {
  display: flex;
  flex-direction: column;
  flex: 1 1 auto;
  min-height: 0;
  overflow: hidden;
}

.emerging-dialog-box.is-scrollable :deep(.modal-body) {
  flex: 1 1 auto;
  min-height: 0;
  overflow-y: auto;
  overscroll-behavior: contain;
}

.theme-light {
  background: #FFFFFF;
  color: var(--sunset-ink, #2D3142);
  border: 1px solid rgba(255, 255, 255, 0.45);
  box-shadow: 0 28px 70px -12px rgba(0, 0, 0, 0.55);
}

.theme-dark {
  color-scheme: dark;
  --portal-surface: rgba(18, 24, 38, 0.42);
  --portal-surface-subtle: rgba(255, 255, 255, 0.065);
  --portal-border: rgba(255, 255, 255, 0.14);
  --portal-text: #f1f5f9;
  --portal-muted: #cbd5e1;
  background: rgba(18, 24, 38, 0.44);
  backdrop-filter: blur(22px) saturate(145%);
  -webkit-backdrop-filter: blur(22px) saturate(145%);
  color: #f1f5f9;
  border: 1px solid rgba(255, 255, 255, 0.18);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.14),
    0 20px 52px -16px rgba(0, 0, 0, 0.55);
}

.theme-dark :deep(.modal-header-ink) {
  background: rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}

.theme-dark :deep(.modal-footer) {
  border-top: 1px solid rgba(255, 255, 255, 0.12);
}

.theme-dark :deep(.text-dark) {
  color: #f1f5f9 !important;
}

.theme-dark :deep(.text-muted),
.theme-dark :deep(.text-secondary) {
  color: #94a3b8 !important;
}

.theme-dark :deep(.bg-light) {
  background-color: rgba(255, 255, 255, 0.07) !important;
  color: #e2e8f0 !important;
  border-color: rgba(255, 255, 255, 0.14) !important;
}

.theme-dark :deep(.form-control),
.theme-dark :deep(.form-select) {
  color-scheme: dark;
  background-color: rgba(255, 255, 255, 0.07);
  border-color: rgba(255, 255, 255, 0.16);
  color: #f1f5f9;
}

.theme-dark :deep(.form-control::placeholder) {
  color: #94a3b8;
}

.theme-dark :deep(.form-control:focus),
.theme-dark :deep(.form-select:focus) {
  background-color: rgba(255, 255, 255, 0.11);
  border-color: rgba(239, 131, 84, 0.65);
  box-shadow: none;
  color: #ffffff;
}

.theme-dark :deep(input[type="number"]::-webkit-inner-spin-button),
.theme-dark :deep(input[type="number"]::-webkit-outer-spin-button) {
  opacity: 0.45;
  background: transparent;
}

.theme-dark :deep(.form-select option) {
  background-color: #141926;
  color: #f1f5f9;
}

.theme-dark :deep(.btn-outline-ink) {
  background: rgba(255, 255, 255, 0.05);
  border-color: rgba(255, 255, 255, 0.16);
  color: #e2e8f0;
}

.theme-dark :deep(.portal-table) {
  --bs-table-bg: transparent;
  --bs-table-hover-bg: rgba(255, 255, 255, 0.05);
  --bs-table-color: #e2e8f0;
  color: #e2e8f0;
}

.theme-dark :deep(.portal-table thead th) {
  background-color: rgba(255, 255, 255, 0.04);
  color: #94a3b8;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.theme-dark :deep(.portal-table tbody td) {
  color: #e2e8f0;
  border-color: rgba(255, 255, 255, 0.08);
}
</style>
