<template>
  <div class="d-inline-flex align-items-center gap-2">
    <svg
      :width="size"
      :height="size"
      viewBox="0 0 40 40"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      class="flex-shrink-0 skillbridge-mark"
      aria-hidden="true"
    >
      <rect width="40" height="40" rx="10" fill="#252B3B" />
      <path
        d="M 11 20 A 9 9 0 0 1 29 20"
        stroke="#EF8354"
        stroke-width="3.2"
        stroke-linecap="round"
        fill="none"
      />
      <path
        d="M 11 20 A 9 9 0 0 0 29 20"
        stroke="#526079"
        stroke-width="3.2"
        stroke-linecap="round"
        fill="none"
      />
      <path
        d="M 7.5 20 H 32.5"
        stroke="#FFFFFF"
        stroke-width="3.2"
        stroke-linecap="round"
      />
    </svg>
    <div v-if="!iconOnly" class="d-flex flex-column lh-1">
      <div class="d-flex align-items-center gap-2">
        <span class="brand-name fw-bold" :class="darkText ? 'text-dark-ink' : 'text-white'">
          Skill<span class="text-coral-brand">bridge</span>
        </span>
        <span v-if="showVersion" class="version-highlight">v2.1</span>
      </div>
      <span v-if="showTagline" class="brand-tagline" :class="darkText ? 'text-muted' : 'text-white-50'">
        SKILLS TO OPPORTUNITIES
      </span>
    </div>
  </div>
</template>

<script setup>
defineProps({
  size: { type: Number, default: 34 },
  showTagline: { type: Boolean, default: true },
  showVersion: { type: Boolean, default: true },
  darkText: { type: Boolean, default: false },
  iconOnly: { type: Boolean, default: false },
});
</script>

<style scoped>
.skillbridge-mark {
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 10px;
}

.brand-name {
  font-family: var(--font-display, "Outfit", sans-serif);
  font-size: 1.24rem;
  letter-spacing: -0.025em;
}

.text-coral-brand {
  color: #EF8354;
}

.version-highlight {
  font-family: var(--font-mono, monospace);
  background-color: #EF8354;
  color: #FFFFFF;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 0.17rem 0.46rem;
  border-radius: var(--radius-sm, 6px);
  letter-spacing: 0.02em;
}

.brand-tagline {
  font-size: 0.62rem;
  font-weight: 600;
  margin-top: 4px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.text-dark-ink {
  color: #1E2433;
}
</style>
