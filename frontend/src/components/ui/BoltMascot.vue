<template>
  <svg
    ref="svgRef"
    :width="size"
    :height="Math.round(size * 0.95)"
    viewBox="0 0 400 380"
    role="img"
    aria-label="Pixel Mascot"
    class="bolt-mascot-svg"
  >
    <defs>
      <linearGradient :id="`shell-${uid}`" x1="0" y1="0" x2="1" y2="1">
        <stop stop-color="#fff" />
        <stop offset=".55" stop-color="#dbe5ee" />
        <stop offset="1" stop-color="#a7b7c8" />
      </linearGradient>
      <radialGradient :id="`shine-${uid}`" cx=".23" cy=".18" r=".8">
        <stop stop-color="#fff" stop-opacity=".92" />
        <stop offset=".6" stop-color="#fff" stop-opacity="0" />
      </radialGradient>
      <linearGradient :id="`visor-${uid}`" x2=".3" y2="1">
        <stop stop-color="#242c38" />
        <stop offset="1" stop-color="#080d16" />
      </linearGradient>
      <filter :id="`glow-${uid}`" x="-70%" y="-100%" width="240%" height="300%">
        <feGaussianBlur stdDeviation="3" result="b" />
        <feMerge>
          <feMergeNode in="b" />
          <feMergeNode in="SourceGraphic" />
        </feMerge>
      </filter>
    </defs>

    <g :transform="poseTransform">
      <!-- Side Ears -->
      <path
        d="M104 190Q83 184 83 208V231Q83 249 105 245M296 190Q317 184 317 208V231Q317 249 295 245"
        fill="#a8bbcc"
        stroke="#8297ad"
        stroke-width="2"
      />
      <!-- Body Shell -->
      <path :d="bodyPath" :fill="`url(#shell-${uid})`" stroke="#9caec0" stroke-width="2" />
      <path :d="bodyPath" :fill="`url(#shine-${uid})`" />

      <!-- Visor -->
      <rect x="112" y="156" width="176" height="108" rx="39" fill="#a4b5c7" />
      <rect x="116" y="160" width="168" height="100" rx="36" :fill="`url(#visor-${uid})`" stroke="#060a10" stroke-width="2" />
      <path
        d="M137 171Q148 166 164 167H232"
        stroke="#fff"
        stroke-opacity=".13"
        stroke-width="3"
        fill="none"
        stroke-linecap="round"
      />

      <!-- Face & Eyes -->
      <g transform="translate(200 210)" :filter="`url(#glow-${uid})`">
        <g :transform="lookTransform" v-html="eyeMarkup"></g>
      </g>

      <!-- Chin Accent -->
      <rect x="182" y="280" width="36" height="5" rx="2.5" fill="#869aaf" opacity=".7" />
      <circle cx="200" cy="282.5" r="2.5" fill="#ff9b39" />

      <!-- Always Wearing Graduation Cap -->
      <g v-html="graduationHatSVG"></g>
    </g>
  </svg>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from "vue";

let instanceCounter = 0;

const props = defineProps({
  size: { type: Number, default: 64 },
  expr: { type: String, default: "idle" },
  interactive: { type: Boolean, default: true },
  animated: { type: Boolean, default: true },
});

const uid = ++instanceCounter;
const svgRef = ref(null);
const lookX = ref(0);
const lookY = ref(0);
const blinkScale = ref(1);
const floatY = ref(0);
const animTick = ref(0);

const cyan = "#79fff0";
const pink = "#ff88b6";

const rect = (x, y, w, h, r = 5, c = cyan) =>
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`;
const circ = (x, y, r, c = cyan) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const line = (d, c = cyan, w = 5) =>
  `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const ell = (x, y, rx, ry, c = cyan) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${c}"/>`;
const pair = (fn) => fn(-34) + fn(34);
const normal = () => pair((x) => rect(x - 9, -15, 18, 30, 9));
const heart = (x) =>
  `<path d="M${x} 15 C${x - 33} -7 ${x - 11} -26 ${x} -12 C${x + 11} -26 ${x + 33} -7 ${x} 15Z" fill="${pink}"/>`;
const star = (x) =>
  `<polygon points="${Array.from({ length: 10 }, (_, i) => {
    const a = -Math.PI / 2 + (i * Math.PI) / 5;
    const r = i % 2 ? 7 : 17;
    return `${x + Math.cos(a) * r},${Math.sin(a) * r}`;
  }).join(" ")}" fill="#ffda7b"/>`;

const expressions = {
  idle: normal,
  happy: () => pair((x) => line(`M${x - 14} 5 Q${x} -17 ${x + 14} 5`)),
  love: () => pair(heart),
  wow: () => pair((x) => ell(x, 0, 13, 19)),
  sleepy: () => pair((x) => line(`M${x - 12} 3 Q${x} 10 ${x + 12} 3`)),
  think: () => rect(-43, -10, 18, 20, 9) + rect(25, -19, 18, 25, 9) + circ(0, 23, 3),
  error: () => pair((x) => line(`M${x - 10} -10l20 20m0 -20l-20 20`, "#ff727f")),
  dizzy: () => pair((x) => line(`M${x} 0c-12 -12 -23 8 -7 16c20 10 30 -19 10 -26`)),
  angry: () =>
    line("M-47 -14l26 9 M21 -5l26 -9", "#ff9b80", 7) +
    rect(-43, -3, 20, 19, 6, "#ff9b80") +
    rect(23, -3, 20, 19, 6, "#ff9b80"),
  wink: () => line("M-47 3Q-34 -13 -21 3") + rect(25, -14, 18, 28, 9),
  star: () => pair(star),
  loading: (t = 0) =>
    [-20, 0, 20]
      .map(
        (x, i) =>
          `<circle cx="${x}" cy="0" r="6" fill="${cyan}" opacity="${
            0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * 6 - i * 1.2))
          }"/>`
      )
      .join(""),
  success: () => line("M-24 0l16 15 33 -32", "#8affb7", 9),
  cry: () =>
    pair(
      (x) =>
        line(`M${x - 12} -4Q${x} 5 ${x + 12} -4`) +
        `<path d="M${x + 8} 8q-12 15 0 17q12-2 0-17Z" fill="#83caff"/>`
    ),
  meh: () => pair((x) => rect(x - 13, -3, 26, 6, 3)),
  focus: () => pair((x) => rect(x - 13, -7, 26, 14, 5)),
};

// Graduation cap SVG (always worn by Pixel)
const graduationHatSVG = `
  <path d="M151 96h98v40q-49 17-98 0Z" fill="#323e63"/>
  <path d="M118 94l82-36 82 36-82 38Z" fill="#53658e" stroke="#293453" stroke-width="2"/>
  <path d="M200 94l70 5v44" fill="none" stroke="#ffcb66" stroke-width="4"/>
  <circle cx="270" cy="147" r="6" fill="#ffcb66"/>
`;

function seP(n = 3.2) {
  let d = "";
  for (let i = 0; i <= 120; i++) {
    const a = (i / 120) * Math.PI * 2;
    const c = Math.cos(a);
    const s = Math.sin(a);
    const px = 200 + 108 * Math.sign(c) * Math.pow(Math.abs(c), 2 / n);
    const py = 210 + 99 * Math.sign(s) * Math.pow(Math.abs(s), 2 / n);
    d += (i ? "L" : "M") + px.toFixed(2) + " " + py.toFixed(2);
  }
  return d + "Z";
}

const bodyPath = seP(3.2);

const eyeMarkup = computed(() => {
  const fn = expressions[props.expr] || expressions.idle;
  return fn(animTick.value);
});

const poseTransform = computed(() => `translate(0 ${floatY.value.toFixed(2)})`);

const lookTransform = computed(() => {
  const track = ["loading", "success", "sleepy"].includes(props.expr) ? 0 : 1;
  return `translate(${(lookX.value * track).toFixed(2)} ${(lookY.value * track).toFixed(2)}) scale(1 ${blinkScale.value.toFixed(3)})`;
});

let rafId = null;
let pointerTarget = { x: 0, y: 0 };
let nextBlink = performance.now() + 2400;
let blinkStart = -1e6;
const prefersReducedMotion =
  typeof window !== "undefined" &&
  window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

function onPointerMove(e) {
  if (!props.interactive || prefersReducedMotion || !svgRef.value) return;
  const r = svgRef.value.getBoundingClientRect();
  if (!r.width || !r.height) return;
  pointerTarget.x = Math.max(-7, Math.min(7, ((e.clientX - r.left - r.width / 2) / Math.max(r.width, 80)) * 20));
  pointerTarget.y = Math.max(-5, Math.min(5, ((e.clientY - r.top - r.height * 0.55) / Math.max(r.height, 80)) * 16));
}

function tick(now) {
  const t = now / 1000;
  animTick.value = t;
  floatY.value = Math.sin(t * 2.1) * 2.4;

  lookX.value += (pointerTarget.x - lookX.value) * 0.14;
  lookY.value += (pointerTarget.y - lookY.value) * 0.14;

  if (now > nextBlink) {
    blinkStart = now;
    nextBlink = now + 2200 + Math.random() * 2200;
  }
  const b = (now - blinkStart) / 150;
  blinkScale.value =
    b >= 0 && b < 1 && !["sleepy", "success", "loading", "error"].includes(props.expr)
      ? 1 - 0.9 * Math.sin(Math.PI * b)
      : 1;

  rafId = requestAnimationFrame(tick);
}

onMounted(() => {
  if (props.interactive && !prefersReducedMotion) {
    window.addEventListener("pointermove", onPointerMove, { passive: true });
  }
  if (props.animated && !prefersReducedMotion) {
    rafId = requestAnimationFrame(tick);
  }
});

onBeforeUnmount(() => {
  window.removeEventListener("pointermove", onPointerMove);
  if (rafId) cancelAnimationFrame(rafId);
});
</script>

<style scoped>
.bolt-mascot-svg {
  display: block;
  flex-shrink: 0;
  overflow: visible;
}
</style>
