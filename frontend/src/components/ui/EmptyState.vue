<template>
  <div class="portal-card text-center p-4 p-md-5">
    <div class="empty-icon mx-auto mb-3">
      <component :is="icon || Inbox" :size="24" />
    </div>
    <h6 class="fw-bold mb-1">{{ title }}</h6>
    <p v-if="description" class="small text-muted mb-3 mx-auto" style="max-width: 360px;">
      {{ description }}
    </p>
    <slot />
  </div>
</template>

<script setup>
import { Inbox } from "lucide-vue-next";

defineProps({
  title: { type: String, default: "No items found" },
  description: { type: String, default: "" },
  icon: { type: [Object, Function], default: null },
});
</script>

<style scoped>
.empty-icon {
  width: 52px;
  height: 52px;
  border-radius: var(--radius-md);
  background-color: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #94a3b8;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
