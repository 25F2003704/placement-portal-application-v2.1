<template>
  <div v-if="password" class="mt-2">
    <div class="d-flex gap-1 mb-1">
      <span
        v-for="bar in 4"
        :key="bar"
        class="strength-bar flex-grow-1"
        :style="{
          backgroundColor: bar <= info.score ? info.color : trackBg,
        }"
      ></span>
    </div>
    <div class="d-flex justify-content-end" style="font-size: 0.72rem;">
      <span :style="{ color: info.color, fontWeight: 600 }">{{ info.label }}</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { getPasswordStrength } from "../../utils/validation";

const props = defineProps({
  password: { type: String, default: "" },
  darkSurface: { type: Boolean, default: false },
});

const info = computed(() => getPasswordStrength(props.password));
const trackBg = computed(() => (props.darkSurface ? "rgba(255, 255, 255, 0.14)" : "rgba(15, 23, 42, 0.1)"));
</script>

<style scoped>
.strength-bar {
  height: 4px;
  border-radius: 999px;
  transition: background-color 0.2s ease;
}
</style>
