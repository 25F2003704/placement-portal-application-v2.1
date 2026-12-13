<template>
  <button
    ref="btnRef"
    type="button"
    role="switch"
    :aria-checked="isDark"
    :aria-label="isDark ? 'Switch to light theme' : 'Switch to dark theme'"
    class="liquid-toggle"
    :class="{ 'is-dark': isDark, 'is-pressed': isPressed, 'is-dragging': isDragging }"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerCancel"
    @keydown.enter.prevent="triggerToggle"
    @keydown.space.prevent="triggerToggle"
  >
    <!-- Hidden SVG Liquid Glass Refraction Filter -->
    <svg class="liquid-svg-defs" aria-hidden="true">
      <defs>
        <filter :id="filterId" x="-20%" y="-20%" width="140%" height="140%">
          <feTurbulence
            type="fractalNoise"
            baseFrequency="0.035 0.055"
            numOctaves="2"
            seed="7"
            result="noise"
          />
          <feDisplacementMap
            in="SourceGraphic"
            in2="noise"
            :scale="isPressed || isDragging ? 5 : 2.5"
            xChannelSelector="R"
            yChannelSelector="G"
          />
        </filter>
      </defs>
    </svg>

    <!-- Track Background Sheen -->
    <span class="liquid-track-glow" aria-hidden="true"></span>

    <!-- Subtle Track Icons (behind thumb) -->
    <span class="track-icon track-icon-sun" aria-hidden="true">
      <Sun :size="12" :stroke-width="2.2" />
    </span>
    <span class="track-icon track-icon-moon" aria-hidden="true">
      <Moon :size="12" :stroke-width="2.2" />
    </span>

    <!-- Refractive Liquid Glass Droplet Thumb -->
    <span class="liquid-thumb" :style="thumbStyle" aria-hidden="true">
      <span class="liquid-thumb-lens" :style="{ filter: `url(#${filterId})` }"></span>
      <span class="liquid-thumb-specular"></span>
      <span class="liquid-thumb-icon">
        <Moon v-if="isDark" :size="13" :stroke-width="2.2" />
        <Sun v-else :size="13" :stroke-width="2.2" />
      </span>
    </span>
  </button>
</template>

<script setup>
import { ref, computed, nextTick, onMounted, onBeforeUnmount } from "vue";
import { Sun, Moon } from "lucide-vue-next";

const props = defineProps({
  modelValue: { type: String, default: undefined },
  defaultTheme: { type: String, default: "light" },
  storageKey: { type: String, default: "skillbridge_theme" },
  syncDocument: { type: Boolean, default: true },
  duration: { type: Number, default: 580 },
});

const emit = defineEmits(["update:modelValue", "theme-change"]);

const filterId = `liquid-refract-${Math.random().toString(36).slice(2, 8)}`;
const btnRef = ref(null);
const internalTheme = ref(props.defaultTheme);
const isPressed = ref(false);
const isDragging = ref(false);
const dragRatio = ref(null); // null when resting, 0..1 while dragging

const isControlled = computed(() => props.modelValue !== undefined);
const currentTheme = computed(() => (isControlled.value ? props.modelValue : internalTheme.value));
const isDark = computed(() => currentTheme.value === "dark");

const TRACK_TRAVEL = 28; // px travel between left (3px) and right (31px) on 58px track

const thumbStyle = computed(() => {
  const ratio = dragRatio.value !== null ? dragRatio.value : isDark.value ? 1 : 0;
  const x = ratio * TRACK_TRAVEL;
  const stretchX = isPressed.value || isDragging.value ? 1.24 : 1;
  const stretchY = isPressed.value || isDragging.value ? 0.88 : 1;
  return {
    transform: `translate3d(${x}px, 0, 0) scale(${stretchX}, ${stretchY})`,
  };
});

let startX = 0;
let startRatio = 0;
let moved = false;
let classObserver = null;

function prefersReducedMotion() {
  return typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

function readDocumentTheme() {
  return document.documentElement.classList.contains("dark") ? "dark" : "light";
}

function applyThemeWithRadialReveal(nextTheme) {
  const commit = () => {
    if (!isControlled.value) internalTheme.value = nextTheme;
    if (props.storageKey) window.localStorage.setItem(props.storageKey, nextTheme);
    if (props.syncDocument) {
      document.documentElement.classList.toggle("dark", nextTheme === "dark");
    }
    emit("update:modelValue", nextTheme);
    emit("theme-change", nextTheme);
  };

  const btn = btnRef.value;
  if (
    !props.syncDocument ||
    !btn ||
    typeof document.startViewTransition !== "function" ||
    prefersReducedMotion()
  ) {
    commit();
    return;
  }

  const rect = btn.getBoundingClientRect();
  const x = rect.left + rect.width / 2;
  const y = rect.top + rect.height / 2;
  const endRadius = Math.hypot(
    Math.max(x, window.innerWidth - x),
    Math.max(y, window.innerHeight - y)
  );

  const transition = document.startViewTransition(async () => {
    commit();
    await nextTick();
  });

  transition.ready.then(() => {
    document.documentElement.animate(
      {
        clipPath: [
          `circle(0px at ${x}px ${y}px)`,
          `circle(${endRadius}px at ${x}px ${y}px)`,
        ],
      },
      {
        duration: props.duration,
        easing: "cubic-bezier(0.22, 1, 0.36, 1)",
        pseudoElement: "::view-transition-new(root)",
      }
    );
  }).catch(() => {});
}

function triggerToggle() {
  applyThemeWithRadialReveal(isDark.value ? "light" : "dark");
}

function onPointerDown(e) {
  if (e.button !== 0) return;
  isPressed.value = true;
  isDragging.value = false;
  moved = false;
  startX = e.clientX;
  startRatio = isDark.value ? 1 : 0;
  btnRef.value?.setPointerCapture?.(e.pointerId);
}

function onPointerMove(e) {
  if (!isPressed.value) return;
  const dx = e.clientX - startX;
  if (Math.abs(dx) > 4) {
    isDragging.value = true;
    moved = true;
  }
  if (isDragging.value) {
    const nextRatio = Math.min(1, Math.max(0, startRatio + dx / TRACK_TRAVEL));
    dragRatio.value = nextRatio;
  }
}

function onPointerUp(e) {
  if (!isPressed.value) return;
  btnRef.value?.releasePointerCapture?.(e.pointerId);
  const finalRatio = dragRatio.value;
  isPressed.value = false;
  isDragging.value = false;
  dragRatio.value = null;

  if (moved && finalRatio !== null) {
    const nextTheme = finalRatio >= 0.5 ? "dark" : "light";
    if (nextTheme !== currentTheme.value) {
      applyThemeWithRadialReveal(nextTheme);
    }
  } else {
    triggerToggle();
  }
}

function onPointerCancel() {
  isPressed.value = false;
  isDragging.value = false;
  dragRatio.value = null;
}

onMounted(() => {
  if (!isControlled.value) {
    const stored = props.storageKey ? window.localStorage.getItem(props.storageKey) : null;
    const initial =
      stored === "light" || stored === "dark"
        ? stored
        : props.syncDocument
          ? readDocumentTheme()
          : props.defaultTheme;
    internalTheme.value = initial;
    if (props.syncDocument && initial !== readDocumentTheme()) {
      document.documentElement.classList.toggle("dark", initial === "dark");
    }
  }

  if (props.syncDocument && !isControlled.value) {
    classObserver = new MutationObserver(() => {
      internalTheme.value = readDocumentTheme();
    });
    classObserver.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  }
});

onBeforeUnmount(() => {
  classObserver?.disconnect();
});
</script>

<style scoped>
.liquid-svg-defs {
  position: absolute;
  width: 0;
  height: 0;
  pointer-events: none;
}

.liquid-toggle {
  position: relative;
  width: 58px;
  height: 30px;
  padding: 0;
  border-radius: 9999px;
  border: 1px solid rgba(15, 23, 42, 0.12);
  background: linear-gradient(180deg, #e2e8f0 0%, #f1f5f9 100%);
  box-shadow:
    inset 0 2px 5px rgba(15, 23, 42, 0.12),
    inset 0 -1px 1px rgba(255, 255, 255, 0.8),
    0 2px 6px rgba(15, 23, 42, 0.08);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
  outline: none;
  touch-action: none;
  user-select: none;
  transition:
    background 0.42s cubic-bezier(0.22, 1, 0.36, 1),
    border-color 0.35s ease,
    box-shadow 0.35s ease;
}

.liquid-toggle.is-dark {
  border-color: rgba(56, 189, 248, 0.45);
  background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
  box-shadow:
    inset 0 2px 6px rgba(3, 105, 161, 0.45),
    inset 0 -1px 1px rgba(186, 230, 253, 0.35),
    0 2px 12px rgba(14, 165, 233, 0.35);
}

.liquid-toggle:focus-visible {
  box-shadow:
    0 0 0 2px rgba(239, 131, 84, 0.55),
    inset 0 2px 5px rgba(15, 23, 42, 0.12);
}

.liquid-track-glow {
  position: absolute;
  inset: 1px;
  border-radius: inherit;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.45) 0%, transparent 55%);
  pointer-events: none;
}

.track-icon {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  pointer-events: none;
  transition: opacity 0.25s ease;
}

.track-icon-sun {
  left: 8px;
  color: #f59e0b;
  opacity: 0.35;
}

.liquid-toggle.is-dark .track-icon-sun {
  opacity: 0.5;
  color: rgba(255, 255, 255, 0.55);
}

.track-icon-moon {
  right: 8px;
  color: #64748b;
  opacity: 0.45;
}

.liquid-toggle.is-dark .track-icon-moon {
  opacity: 0.25;
}

.liquid-thumb {
  position: absolute;
  left: 3px;
  top: 3px;
  width: 24px;
  height: 22px;
  border-radius: 9999px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  will-change: transform;
  transition: transform 0.46s cubic-bezier(0.34, 1.56, 0.64, 1);
  pointer-events: none;
}

.liquid-toggle.is-dragging .liquid-thumb {
  transition: transform 0.08s linear;
}

.liquid-thumb-lens {
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background: radial-gradient(
    circle at 32% 28%,
    rgba(255, 255, 255, 0.96) 0%,
    rgba(255, 255, 255, 0.72) 55%,
    rgba(226, 232, 240, 0.62) 100%
  );
  backdrop-filter: blur(6px) saturate(165%);
  -webkit-backdrop-filter: blur(6px) saturate(165%);
  box-shadow:
    inset 0 1.5px 2px rgba(255, 255, 255, 0.98),
    inset 0 -1.5px 2px rgba(15, 23, 42, 0.12),
    0 3px 8px rgba(15, 23, 42, 0.22);
  transition: background 0.3s ease, box-shadow 0.3s ease;
}

.liquid-toggle.is-dark .liquid-thumb-lens {
  background: radial-gradient(
    circle at 32% 28%,
    rgba(255, 255, 255, 0.92) 0%,
    rgba(224, 242, 254, 0.72) 55%,
    rgba(186, 230, 253, 0.55) 100%
  );
  box-shadow:
    inset 0 1.5px 2px rgba(255, 255, 255, 0.98),
    inset 0 -1.5px 2px rgba(2, 132, 199, 0.28),
    0 3px 10px rgba(2, 132, 199, 0.38);
}

.liquid-thumb-specular {
  position: absolute;
  top: 3px;
  left: 5px;
  right: 5px;
  height: 5px;
  border-radius: 9999px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.9) 0%, rgba(255, 255, 255, 0) 100%);
  pointer-events: none;
}

.liquid-thumb-icon {
  position: relative;
  z-index: 1;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #f59e0b;
  transition: color 0.25s ease, transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.liquid-toggle.is-dark .liquid-thumb-icon {
  color: #0369a1;
}

@media (prefers-reduced-motion: reduce) {
  .liquid-toggle,
  .liquid-thumb,
  .liquid-thumb-lens {
    transition: none !important;
  }
}
</style>
