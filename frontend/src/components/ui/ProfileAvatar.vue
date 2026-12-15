<template>
  <div
    class="profile-avatar-wrap"
    :class="{ 'is-compact': size <= 36, 'needs-photo': needsPhoto && !src }"
    :style="wrapStyle"
    :title="name"
  >
    <span class="avatar-animated-ring" aria-hidden="true"></span>
    <span class="avatar-inner">
      <img v-if="src" :src="src" :alt="`${name || 'User'} avatar`" class="profile-avatar-img" />
      <span v-else class="profile-avatar-fallback" :style="{ fontSize: `${Math.round(size * 0.38)}px` }">
        {{ initial }}
      </span>
    </span>
  </div>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  src: { type: String, default: "" },
  name: { type: String, default: "User" },
  size: { type: Number, default: 48 },
  ringColor: { type: String, default: "#EF8354" },
  needsPhoto: { type: Boolean, default: false },
});

const initial = computed(() => (props.name || "U").trim().charAt(0).toUpperCase());

const wrapStyle = computed(() => ({
  width: `${props.size}px`,
  height: `${props.size}px`,
  "--ring-color": props.ringColor,
}));
</script>

<style scoped>
.profile-avatar-wrap {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 9999px;
  flex-shrink: 0;
}

.avatar-animated-ring {
  position: absolute;
  inset: -4px;
  border-radius: 9999px;
  padding: 2px;
  background: conic-gradient(
    from 0deg,
    var(--ring-color, #EF8354) 0deg,
    #ffba9b 110deg,
    #38bdf8 220deg,
    var(--ring-color, #EF8354) 360deg
  );
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  animation: avatarRingRotate 7s linear infinite;
  pointer-events: none;
}

.profile-avatar-wrap.is-compact .avatar-animated-ring {
  inset: -3px;
  padding: 1.5px;
}

.avatar-inner {
  width: 100%;
  height: 100%;
  border-radius: 9999px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(145deg, #2d3142, #3e4a61);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.28);
}

.profile-avatar-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 9999px;
  display: block;
}

.profile-avatar-fallback {
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 700;
  line-height: 1;
  user-select: none;
}

@keyframes avatarRingRotate {
  to {
    transform: rotate(360deg);
  }
}

@media (prefers-reduced-motion: reduce) {
  .avatar-animated-ring {
    animation: none;
  }
}
</style>
