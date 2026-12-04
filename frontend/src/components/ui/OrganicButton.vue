<template>
  <component
    :is="tag"
    :to="to || undefined"
    :href="href || undefined"
    :type="tag === 'button' ? type : undefined"
    :disabled="tag === 'button' ? disabled : undefined"
    class="organic-btn"
    :class="[`size-${size}`, `variant-${variantColor}`, { 'is-full': fullWidth, 'is-disabled': disabled }]"
  >
    <!-- Main Label Segment with slanted right edge -->
    <span class="ob-left-group">
      <span class="ob-main">
        <slot name="icon" />
        <span class="ob-label">{{ label }}</span>
      </span>
      <svg class="ob-cap ob-slant-right" viewBox="0 0 22 44" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0,0 L16.5,0 C19.8,0 21.4,2.4 20.2,5.6 L8.8,38.4 C7.6,41.6 4.8,44 1.5,44 L0,44 Z" />
      </svg>
    </span>

    <!-- Detached Arrow Segment with parallel slanted left edge -->
    <span class="ob-right-group">
      <svg class="ob-cap ob-slant-left" viewBox="0 0 22 44" preserveAspectRatio="none" aria-hidden="true">
        <path d="M22,0 L20.5,0 C17.2,0 14.4,2.4 13.2,5.6 L1.8,38.4 C0.6,41.6 2.2,44 5.5,44 L22,44 Z" />
      </svg>
      <span class="ob-arrow-box">
        <ArrowUpRight :size="iconSize" class="ob-arrow-icon" />
      </span>
    </span>
  </component>
</template>

<script setup>
import { computed } from "vue";
import { ArrowUpRight } from "lucide-vue-next";

const props = defineProps({
  label: { type: String, required: true },
  to: { type: [String, Object], default: null },
  href: { type: String, default: null },
  type: { type: String, default: "button" },
  size: { type: String, default: "md" }, // sm | md | lg
  variantColor: { type: String, default: "primary" }, // primary | secondary | slate
  fullWidth: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
});

const tag = computed(() => {
  if (props.to) return "router-link";
  if (props.href) return "a";
  return "button";
});

const iconSize = computed(() => {
  if (props.size === "sm") return 14;
  if (props.size === "lg") return 19;
  return 16;
});
</script>

<style scoped>
.organic-btn {
  --ob-bg: #EF8354;
  --ob-bg-hover: #E06D3B;
  --ob-text: #FFFFFF;

  display: inline-flex;
  align-items: stretch;
  border: none;
  background: transparent;
  padding: 0;
  text-decoration: none;
  cursor: pointer;
  color: var(--ob-text);
  font-family: var(--font-sans, "DM Sans", sans-serif);
  font-weight: 600;
  transition: transform 0.16s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.16s ease;
  user-select: none;
}

.organic-btn.is-full {
  width: 100%;
}

.organic-btn:hover:not(.is-disabled) {
  --ob-bg: var(--ob-bg-hover);
}

.organic-btn:hover:not(.is-disabled) .ob-right-group {
  transform: translateX(5px);
}

.organic-btn:hover:not(.is-disabled) .ob-arrow-icon {
  transform: rotate(45deg);
}

.organic-btn:active:not(.is-disabled) {
  transform: scale(0.985);
}

.organic-btn.is-disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.organic-btn:focus-visible {
  outline: 2px solid #EF8354;
  outline-offset: 3px;
  border-radius: 10px;
}

/* Variants */
.variant-primary {
  --ob-bg: #EF8354;
  --ob-bg-hover: #E06D3B;
  --ob-text: #FFFFFF;
}

.variant-secondary {
  --ob-bg: #2D3142;
  --ob-bg-hover: #3D445C;
  --ob-text: #FFFFFF;
}

.variant-slate {
  --ob-bg: #4F5D75;
  --ob-bg-hover: #3D495E;
  --ob-text: #FFFFFF;
}

/* Sizes: 36px / 44px / 56px */
.size-sm {
  height: 36px;
  font-size: 0.78rem;
}

.size-md {
  height: 44px;
  font-size: 0.92rem;
}

.size-lg {
  height: 56px;
  font-size: 1rem;
}

/* Left Main Segment */
.ob-left-group {
  display: inline-flex;
  align-items: stretch;
  flex: 1 1 auto;
  min-width: 0;
}

.ob-main {
  background-color: var(--ob-bg);
  color: var(--ob-text);
  border-radius: 9px 0 0 9px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
  padding: 0 0.55rem 0 1rem;
  flex: 1 1 auto;
  white-space: nowrap;
  transition: background-color 0.16s ease;
}

.size-sm .ob-main {
  border-radius: 8px 0 0 8px;
  padding: 0 0.3rem 0 0.65rem;
}

/* Right Arrow Segment */
.ob-right-group {
  display: inline-flex;
  align-items: stretch;
  flex-shrink: 0;
  margin-left: -4px;
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.ob-arrow-box {
  background-color: var(--ob-bg);
  color: var(--ob-text);
  border-radius: 0 9px 9px 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0 0.8rem 0 0.15rem;
  transition: background-color 0.16s ease;
}

.size-sm .ob-arrow-box {
  border-radius: 0 8px 8px 0;
  padding: 0 0.65rem 0 0.1rem;
}

.ob-arrow-icon {
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* Slanted SVG Caps */
.ob-cap {
  height: 100%;
  width: 20px;
  flex-shrink: 0;
  fill: var(--ob-bg);
  transition: fill 0.16s ease;
}

.size-sm .ob-cap {
  width: 16px;
}

.size-lg .ob-cap {
  width: 24px;
}

.ob-slant-right {
  margin-left: -1px;
}

.ob-slant-left {
  margin-right: -1px;
}
</style>
