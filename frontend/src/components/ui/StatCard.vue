<template>
  <div class="stat-card d-flex align-items-center justify-content-between gap-2">
    <div class="min-w-0 flex-grow-1">
      <span class="stat-label text-truncate">{{ label }}</span>
      <h4 class="stat-value">
        <AnimatedNumber :value="value" />
      </h4>
      <span v-if="hint" class="text-muted" style="font-size: 0.75rem;">{{ hint }}</span>
    </div>
    <div v-if="icon" class="stat-icon-box" :class="`tone-${tone}`">
      <component :is="icon" :size="18" />
    </div>
  </div>
</template>

<script setup>
import AnimatedNumber from "./AnimatedNumber.vue";

defineProps({
  label: { type: String, required: true },
  value: { type: [String, Number], default: 0 },
  hint: { type: String, default: "" },
  icon: { type: [Object, Function], default: null },
  tone: { type: String, default: "coral" },
});
</script>

<style scoped>
.stat-card {
  transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1),
    box-shadow 0.24s ease,
    border-color 0.24s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
  border-color: rgba(255, 255, 255, 0.2);
}

.stat-icon-box {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: transform 0.24s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.stat-card:hover .stat-icon-box {
  transform: scale(1.06);
}

.tone-coral {
  background: rgba(239, 131, 84, 0.16);
  color: #e06d3b;
}

.tone-ink {
  background: rgba(30, 41, 59, 0.09);
  color: #1e293b;
}

.tone-slate {
  background: rgba(100, 116, 139, 0.14);
  color: #475569;
}

.tone-success {
  background: rgba(16, 185, 129, 0.15);
  color: #059669;
}

.tone-warning {
  background: rgba(245, 158, 11, 0.16);
  color: #b45309;
}

.tone-danger {
  background: rgba(220, 38, 38, 0.12);
  color: #DC2626;
}

.tone-info {
  background: rgba(2, 132, 199, 0.12);
  color: #0284C7;
}
</style>
