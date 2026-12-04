<template>
  <Teleport to="body">
    <div
      v-if="fiberTransitionActive"
      class="fiber-curtain-root"
      :class="`phase-${fiberSweepPhase}`"
      aria-hidden="true"
    >
      <div class="fiber-curtain-canvas">
        <GhostFibers
          glow-color="#C85D32"
          line-color="#EF8354"
          secondary-color="#364156"
          gradient="depth"
          fiber-style="lines"
          hover-effect="none"
          :mouse-interaction="false"
          :pulse-on-click="false"
          :intro="false"
          :light-mode="false"
          :speed="fiberSweepPhase === 'entering' ? 1.15 : 1.55"
          :flow="fiberSweepPhase === 'entering' ? 1.1 : 1.45"
          :vignette="0.62"
          :glow="0.82"
          :brightness="0.78"
        />
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import GhostFibers from "./GhostFibers.vue";
import { useFiberTransition } from "../../composables/useFiberTransition";

const { fiberTransitionActive, fiberSweepPhase } = useFiberTransition();
</script>

<style scoped>
.fiber-curtain-root {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: radial-gradient(circle at 50% 45%, #202738 0%, #151a27 100%);
  overflow: hidden;
  pointer-events: all;
  will-change: opacity, transform;
  animation-fill-mode: forwards;
}

.fiber-curtain-canvas {
  position: absolute;
  inset: 0;
  will-change: transform, opacity;
}

.fiber-curtain-root.phase-entering {
  animation: fiberFadeIn 0.28s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.fiber-curtain-root.phase-covering {
  opacity: 1;
  transform: scale(1.015);
  transition: transform 0.25s ease-out;
}

.fiber-curtain-root.phase-exiting {
  pointer-events: none;
  animation: fiberDissolveOut 0.56s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

@keyframes fiberFadeIn {
  from {
    opacity: 0;
    transform: scale(0.99);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes fiberDissolveOut {
  from {
    opacity: 1;
    transform: scale(1.015);
    filter: blur(0px);
  }
  to {
    opacity: 0;
    transform: scale(1.06);
    filter: blur(8px);
  }
}

@media (prefers-reduced-motion: reduce) {
  .fiber-curtain-root {
    display: none;
  }
}
</style>
