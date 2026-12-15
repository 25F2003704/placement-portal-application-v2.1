<template>
  <span class="badge portal-badge" :class="badgeClass">
    <span class="status-dot"></span>
    <span>{{ status || "Unknown" }}</span>
  </span>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  status: { type: String, default: "" },
});

const badgeClass = computed(() => {
  switch (props.status) {
    case "Approved":
    case "Selected":
    case "Active":
    case "Open":
      return "badge-soft-success";
    case "Pending":
    case "Shortlisted":
      return "badge-soft-warning";
    case "Interview Scheduled":
      return "badge-soft-info";
    case "Applied":
      return "badge-soft-coral";
    case "Rejected":
      return "badge-soft-danger";
    case "Blocked":
    case "Closed":
      return "badge-soft-ink";
    default:
      return "badge-soft-slate";
  }
});
</script>

<style scoped>
.status-dot {
  width: 6px;
  height: 6px;
  border-radius: 999px;
  background-color: currentColor;
}

.badge-soft-success {
  background-color: rgba(16, 185, 129, 0.14);
  color: #047857;
  border: 1px solid rgba(16, 185, 129, 0.25);
}

.badge-soft-warning {
  background-color: rgba(245, 158, 11, 0.14);
  color: #b45309;
  border: 1px solid rgba(245, 158, 11, 0.26);
}

.badge-soft-info {
  background-color: rgba(2, 132, 199, 0.13);
  color: #0369a1;
  border: 1px solid rgba(2, 132, 199, 0.24);
}

.badge-soft-coral {
  background-color: rgba(239, 131, 84, 0.16);
  color: #c25324;
  border: 1px solid rgba(239, 131, 84, 0.28);
}

.badge-soft-danger {
  background-color: rgba(220, 38, 38, 0.12);
  color: #b91c1c;
  border: 1px solid rgba(220, 38, 38, 0.24);
}

.badge-soft-ink {
  background-color: rgba(30, 41, 59, 0.1);
  color: #334155;
  border: 1px solid rgba(30, 41, 59, 0.18);
}

.badge-soft-slate {
  background-color: rgba(100, 116, 139, 0.12);
  color: #475569;
  border: 1px solid rgba(100, 116, 139, 0.2);
}
</style>
