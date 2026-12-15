<template>
  <span>{{ displayValue }}</span>
</template>

<script setup>
import { ref, watch, onBeforeUnmount } from "vue";

const props = defineProps({
  value: { type: [Number, String], default: 0 },
  duration: { type: Number, default: 650 },
});

const displayValue = ref(0);
let rafId = null;

const prefersReducedMotion =
  typeof window !== "undefined" &&
  window.matchMedia &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;

function animateTo(targetNum) {
  if (rafId !== null) cancelAnimationFrame(rafId);

  const numericTarget = Number(targetNum);
  if (Number.isNaN(numericTarget)) {
    displayValue.value = targetNum;
    return;
  }

  if (prefersReducedMotion || props.duration <= 0) {
    displayValue.value = numericTarget;
    return;
  }

  const startVal = Number(displayValue.value) || 0;
  const diff = numericTarget - startVal;
  if (diff === 0) {
    displayValue.value = numericTarget;
    return;
  }

  const startTime = performance.now();

  const tick = (now) => {
    const elapsed = now - startTime;
    const progress = Math.min(elapsed / props.duration, 1);
    // Ease out cubic
    const eased = 1 - Math.pow(1 - progress, 3);
    displayValue.value = Math.round(startVal + diff * eased);

    if (progress < 1) {
      rafId = requestAnimationFrame(tick);
    } else {
      displayValue.value = numericTarget;
      rafId = null;
    }
  };

  rafId = requestAnimationFrame(tick);
}

watch(
  () => props.value,
  (val) => animateTo(val),
  { immediate: true }
);

onBeforeUnmount(() => {
  if (rafId !== null) cancelAnimationFrame(rafId);
});
</script>
