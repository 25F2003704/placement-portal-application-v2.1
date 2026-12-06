<template>
  <Teleport to="body">
    <div
      v-if="visible"
      class="celeb-backdrop d-flex align-items-center justify-content-center p-3"
      role="dialog"
      aria-modal="true"
      @click.self="$emit('close')"
    >
      <canvas ref="confettiRef" class="celeb-canvas" aria-hidden="true"></canvas>

      <div class="celeb-card">
        <div class="d-flex align-items-center justify-content-between mb-3">
          <span class="celeb-kicker">
            <span class="celeb-dot" :class="isSelected ? 'is-selected' : 'is-shortlisted'"></span>
            <span>{{ isSelected ? "Selected" : "Shortlisted" }}</span>
          </span>
          <button
            type="button"
            class="celeb-close"
            aria-label="Close"
            @click="$emit('close')"
          >
            <X :size="15" />
          </button>
        </div>

        <h4 class="celeb-title mb-2">
          {{ isSelected ? "You got the offer." : "You're on the shortlist." }}
        </h4>

        <p class="celeb-copy mb-4">
          <strong class="text-white">{{ companyName }}</strong>
          {{ isSelected ? "selected you for" : "shortlisted your application for" }}
          <strong class="text-white">{{ driveTitle }}</strong>.
        </p>

        <div class="celeb-meta mb-4">
          <div class="celeb-meta-row">
            <span class="celeb-meta-label">Company</span>
            <span class="celeb-meta-val text-truncate">{{ companyName }}</span>
          </div>
          <div class="celeb-meta-row">
            <span class="celeb-meta-label">Role</span>
            <span class="celeb-meta-val text-truncate">{{ driveTitle }}</span>
          </div>
        </div>

        <div class="d-flex align-items-center justify-content-between gap-2">
          <button type="button" class="celeb-dismiss" @click="$emit('close')">
            Dismiss
          </button>
          <button type="button" class="btn-pill-circle is-coral" @click="$emit('inspect')">
            <span class="pill-body">View details</span>
            <span class="pill-orb"><ChevronRight :size="14" /></span>
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, nextTick, onBeforeUnmount } from "vue";
import { ChevronRight, X } from "lucide-vue-next";

const props = defineProps({
  visible: { type: Boolean, default: false },
  status: { type: String, default: "Shortlisted" },
  companyName: { type: String, default: "" },
  driveTitle: { type: String, default: "" },
});

defineEmits(["close", "inspect"]);

const confettiRef = ref(null);
const isSelected = computed(() => props.status === "Selected");
let rafId = null;

function launchConfetti() {
  const prefersReduced =
    typeof window !== "undefined" &&
    window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  if (prefersReduced) return;

  const canvas = confettiRef.value;
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;

  const palette = isSelected.value
    ? ["#EF8354", "#34D399", "#F8FAFC", "#FFBA9B"]
    : ["#EF8354", "#38BDF8", "#F8FAFC", "#FFBA9B"];

  const particles = Array.from({ length: 56 }, (_, i) => ({
    x: Math.random() * canvas.width,
    y: -10 - Math.random() * (canvas.height * 0.25),
    vx: (Math.random() - 0.5) * 1.8,
    vy: 2.2 + Math.random() * 2.8,
    w: 5 + Math.random() * 4,
    h: 2.5 + Math.random() * 2,
    rot: Math.random() * Math.PI * 2,
    vr: (Math.random() - 0.5) * 0.14,
    color: palette[i % palette.length],
    alpha: 0.92,
  }));

  function frame() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    let alive = 0;
    for (const p of particles) {
      p.vy += 0.04;
      p.x += p.vx;
      p.y += p.vy;
      p.rot += p.vr;
      p.alpha -= 0.0055;
      if (p.alpha > 0 && p.y < canvas.height + 20) {
        alive++;
        ctx.save();
        ctx.globalAlpha = Math.max(0, p.alpha);
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      }
    }
    if (alive > 0) {
      rafId = requestAnimationFrame(frame);
    }
  }

  if (rafId) cancelAnimationFrame(rafId);
  rafId = requestAnimationFrame(frame);
}

watch(
  () => props.visible,
  (val) => {
    if (val) {
      nextTick(launchConfetti);
    } else if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = null;
    }
  }
);

onBeforeUnmount(() => {
  if (rafId) cancelAnimationFrame(rafId);
});
</script>

<style scoped>
.celeb-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1085;
  background: rgba(8, 12, 20, 0.36);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
  animation: celebFade 0.2s ease;
}

.celeb-canvas {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 1;
}

.celeb-card {
  position: relative;
  z-index: 2;
  width: 100%;
  max-width: 390px;
  padding: 1.5rem;
  border-radius: 16px;
  background: rgba(18, 24, 38, 0.62);
  backdrop-filter: blur(24px) saturate(145%);
  -webkit-backdrop-filter: blur(24px) saturate(145%);
  border: 1px solid rgba(255, 255, 255, 0.16);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.12),
    0 24px 60px -18px rgba(0, 0, 0, 0.65);
  animation: celebPop 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}

.celeb-kicker {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #cbd5e1;
}

.celeb-dot {
  width: 7px;
  height: 7px;
  border-radius: 999px;
}

.celeb-dot.is-selected {
  background: #34d399;
}

.celeb-dot.is-shortlisted {
  background: #ef8354;
}

.celeb-close {
  width: 28px;
  height: 28px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.05);
  color: #94a3b8;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.celeb-close:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #ffffff;
}

.celeb-title {
  font-family: var(--font-display, "Outfit", sans-serif);
  font-size: 1.45rem;
  font-weight: 700;
  letter-spacing: -0.025em;
  color: #f8fafc;
}

.celeb-copy {
  font-size: 0.86rem;
  color: #94a3b8;
  line-height: 1.5;
}

.celeb-meta {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding: 0.65rem 0;
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.celeb-meta-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.8rem;
}

.celeb-meta-label {
  color: #64748b;
  font-weight: 500;
}

.celeb-meta-val {
  color: #e2e8f0;
  font-weight: 600;
}

.celeb-dismiss {
  border: none;
  background: transparent;
  color: #94a3b8;
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.4rem 0.25rem;
  cursor: pointer;
  transition: color 0.15s ease;
}

.celeb-dismiss:hover {
  color: #ffffff;
}

@keyframes celebFade {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes celebPop {
  from {
    opacity: 0;
    transform: scale(0.94) translateY(8px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .celeb-backdrop,
  .celeb-card {
    animation: none;
  }
}
</style>
