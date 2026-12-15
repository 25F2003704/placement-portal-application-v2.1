<template>
  <div class="auth-shell min-vh-100 d-flex flex-column position-relative">
    <div class="auth-fibers-layer">
      <GhostFibers
        glow-color="#C85D32"
        line-color="#EF8354"
        secondary-color="#364156"
        gradient="depth"
        fiber-style="lines"
        hover-effect="focus"
        :mouse-interaction="true"
        :pulse-on-click="true"
        :intro="true"
        :light-mode="false"
        :vignette="0.68"
        :glow="0.72"
        :brightness="0.68"
      />
    </div>

    <nav class="navbar auth-topbar navbar-dark px-3 px-md-4 py-2 position-relative">
      <div class="container-xl px-0 d-flex align-items-center justify-content-between">
        <router-link to="/" class="navbar-brand mb-0 d-flex align-items-center text-decoration-none">
          <SkillBridgeLogo :size="40" :show-tagline="true" />
        </router-link>
      </div>
    </nav>

    <div class="flex-grow-1 d-flex align-items-center justify-content-center p-3 p-md-4 position-relative">
      <div class="floating-auth-card p-4 p-md-5 w-100" :style="{ maxWidth: cardWidth }">
        <p class="auth-eyebrow mb-2">{{ badge }}</p>
        <slot />
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import SkillBridgeLogo from "./SkillBridgeLogo.vue";
import GhostFibers from "./GhostFibers.vue";

const props = defineProps({
  badge: { type: String, default: "Campus Recruitment" },
  heroTitle: { type: String, default: "Placement Portal" },
  heroDescription: { type: String, default: "" },
  maxWidth: { type: String, default: "450px" },
  heroColClass: { type: String, default: "col-12 col-md-5" },
  formColClass: { type: String, default: "col-12 col-md-7" },
});

const cardWidth = computed(() => {
  if (props.maxWidth === "920px") return "540px";
  return "450px";
});
</script>

<style scoped>
.auth-shell {
  z-index: 1;
}

.auth-fibers-layer {
  position: fixed;
  inset: 0;
  z-index: 0;
  background: #06080E;
}

.auth-shell > .flex-grow-1 {
  pointer-events: none;
  z-index: 2;
}

.floating-auth-card {
  pointer-events: auto;
  position: relative;
  z-index: 3;
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(18px) saturate(150%);
  -webkit-backdrop-filter: blur(18px) saturate(150%);
  border-radius: 16px;
  border: 1px solid rgba(255, 255, 255, 0.45);
  box-shadow:
    0 0 0 1px rgba(45, 49, 66, 0.08),
    0 28px 70px -12px rgba(0, 0, 0, 0.68);
}

.auth-topbar {
  background: rgba(6, 8, 14, 0.52);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(191, 192, 192, 0.1);
  z-index: 3;
}

.auth-eyebrow {
  color: #EF8354;
  font-weight: 700;
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}
</style>
