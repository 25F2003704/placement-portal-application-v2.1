<template>
  <div class="corner-bolt" aria-live="polite">
    <Transition name="bolt-pill">
      <span v-if="boltLabel" class="corner-bolt-pill" :class="`is-${boltStatus}`">
        {{ boltLabel }}
      </span>
    </Transition>
    <div class="corner-bolt-frame" title="Bolt">
      <BoltMascot :size="44" :expr="boltExpr" />
    </div>
  </div>
</template>

<script setup>
import BoltMascot from "./BoltMascot.vue";
import { useBoltStatus } from "../../composables/useBoltStatus";

const { boltStatus, boltExpr, boltLabel } = useBoltStatus();
</script>

<style scoped>
.corner-bolt {
  position: fixed;
  right: 1.1rem;
  bottom: 1.1rem;
  z-index: 1050;
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  pointer-events: none;
}

.corner-bolt-frame {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  background: rgba(16, 21, 33, 0.72);
  backdrop-filter: blur(18px) saturate(135%);
  -webkit-backdrop-filter: blur(18px) saturate(135%);
  border: 1px solid rgba(255, 255, 255, 0.14);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.08),
    0 10px 24px -12px rgba(0, 0, 0, 0.6);
}

.corner-bolt-pill {
  font-size: 0.72rem;
  font-weight: 700;
  padding: 0.25rem 0.6rem;
  border-radius: 999px;
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
}

.corner-bolt-pill.is-thinking {
  background: rgba(16, 21, 33, 0.84);
  color: #7dd3fc;
  border: 1px solid rgba(56, 189, 248, 0.4);
}

.corner-bolt-pill.is-done {
  background: rgba(16, 21, 33, 0.84);
  color: #6ee7b7;
  border: 1px solid rgba(16, 185, 129, 0.4);
}

.corner-bolt-pill.is-error {
  background: rgba(16, 21, 33, 0.84);
  color: #fca5a5;
  border: 1px solid rgba(239, 68, 68, 0.4);
}

.bolt-pill-enter-active,
.bolt-pill-leave-active {
  transition: opacity 0.18s ease, transform 0.18s ease;
}

.bolt-pill-enter-from,
.bolt-pill-leave-to {
  opacity: 0;
  transform: translateX(6px);
}

@media (prefers-reduced-motion: reduce) {
  .bolt-pill-enter-active,
  .bolt-pill-leave-active {
    transition: none;
  }
}
</style>
