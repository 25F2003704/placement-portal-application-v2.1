<template>
  <div class="portal-timeline" role="list">
    <div
      v-for="(item, index) in value"
      :key="item.key || item.status || index"
      class="timeline-event"
      role="listitem"
    >
      <div class="timeline-separator">
        <span
          class="timeline-marker"
          :class="[
            item.state ? `is-${item.state}` : '',
          ]"
        >
          <span v-if="item.state === 'active' || item.state === 'done' || item.state === 'success' || item.state === 'danger'" class="marker-core"></span>
        </span>
        <span
          v-if="index < value.length - 1"
          class="timeline-connector"
          :class="{ 'is-filled': item.state === 'done' || item.state === 'success' }"
        ></span>
      </div>

      <div class="timeline-content">
        <slot name="content" :item="item" :index="index">
          <div class="small fw-semibold">{{ item.status }}</div>
        </slot>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  value: { type: Array, default: () => [] },
});
</script>

<style scoped>
.portal-timeline {
  display: flex;
  flex-direction: column;
}

.timeline-event {
  display: flex;
  align-items: stretch;
  gap: 0.85rem;
}

.timeline-separator {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
  width: 18px;
}

.timeline-marker {
  width: 16px;
  height: 16px;
  border-radius: 999px;
  border: 2px solid #CBD5E1;
  background: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 2px;
  flex-shrink: 0;
  transition: border-color 0.2s ease, background-color 0.2s ease;
}

.marker-core {
  width: 6px;
  height: 6px;
  border-radius: 999px;
  background: currentColor;
}

.timeline-marker.is-done {
  border-color: #EF8354;
  color: #EF8354;
  background: rgba(239, 131, 84, 0.14);
}

.timeline-marker.is-active {
  border-color: #EF8354;
  color: #FFFFFF;
  background: #EF8354;
  box-shadow: 0 0 0 4px rgba(239, 131, 84, 0.2);
}

.timeline-marker.is-success {
  border-color: #059669;
  color: #FFFFFF;
  background: #059669;
  box-shadow: 0 0 0 4px rgba(5, 150, 105, 0.18);
}

.timeline-marker.is-danger {
  border-color: #DC2626;
  color: #FFFFFF;
  background: #DC2626;
  box-shadow: 0 0 0 4px rgba(220, 38, 38, 0.18);
}

.timeline-connector {
  width: 2px;
  flex: 1 1 auto;
  min-height: 22px;
  background: #E2E8F0;
  margin: 3px 0;
  border-radius: 2px;
}

.timeline-connector.is-filled {
  background: #EF8354;
}

.timeline-content {
  padding-bottom: 1rem;
  flex: 1 1 auto;
}

.timeline-event:last-child .timeline-content {
  padding-bottom: 0;
}
</style>
