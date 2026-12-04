<template>
  <EmergingDialog
    :visible="visible && !!selectedApp"
    :origin-rect="originRect"
    max-width="760px"
    @close="$emit('close')"
  >
    <template v-if="selectedApp">
      <div class="modal-header modal-header-ink text-white d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-2">
          <Briefcase :size="18" class="text-coral" />
          <h5 class="modal-title fw-bold mb-0">
            {{ selectedApp.company?.company_name }} — {{ selectedApp.drive?.title }}
          </h5>
        </div>
        <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="$emit('close')"></button>
      </div>

      <div class="p-4 overflow-y-auto" style="max-height: calc(100vh - 10rem);">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <span class="small text-muted">Applied on {{ formatDate(selectedApp.application?.applied_date) }}</span>
          <StatusBadge :status="selectedApp.application?.status" />
        </div>

        <!-- Application Progress Timeline -->
        <div class="detail-section mb-3">
          <h6 class="fw-bold mb-3">Application Progress</h6>
          <Timeline :value="progressEvents">
            <template #content="{ item }">
              <div class="d-flex flex-wrap align-items-baseline justify-content-between gap-2">
                <span
                  class="small fw-semibold"
                  :class="{
                    'text-dark': item.state === 'done' || item.state === 'active',
                    'text-success': item.state === 'success',
                    'text-danger': item.state === 'danger',
                    'text-muted': item.state === 'pending',
                  }"
                >
                  {{ item.status }}
                </span>
                <span v-if="item.detail" class="text-muted" style="font-size: 0.76rem;">
                  {{ item.detail }}
                </span>
              </div>
            </template>
          </Timeline>
        </div>

        <!-- Interview Details -->
        <div class="detail-section mb-3">
          <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
            <Calendar :size="16" class="text-coral" />
            <span>Interview Details</span>
          </h6>
          <div v-if="!selectedApp.application?.interview_date" class="text-muted small">
            No interview scheduled yet.
          </div>
          <div v-else class="small d-flex flex-column gap-1">
            <div><strong>Date:</strong> {{ formatDate(selectedApp.application?.interview_date) }}</div>
            <div><strong>Time:</strong> {{ selectedApp.application?.interview_time }}</div>
            <div>
              <strong>Location / Link:</strong>
              <span v-if="selectedApp.application?.interview_location" class="ms-1">
                {{ selectedApp.application?.interview_location }}
              </span>
              <a
                v-if="selectedApp.application?.meet_link"
                :href="selectedApp.application?.meet_link"
                target="_blank"
                class="ms-1 text-coral fw-semibold"
              >
                Join Meeting
              </a>
            </div>
          </div>
        </div>

        <!-- Company Info -->
        <div class="detail-section">
          <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
            <Building2 :size="16" class="text-coral" />
            <span>Company Information</span>
          </h6>
          <div class="small d-flex flex-column gap-1">
            <div><strong>HR Contact:</strong> {{ selectedApp.company?.hr_contact || "N/A" }}</div>
            <div><strong>Email:</strong> {{ selectedApp.company?.email || "N/A" }}</div>
            <div v-if="selectedApp.company?.website">
              <strong>Website:</strong>
              <a :href="selectedApp.company?.website" target="_blank" class="ms-1 text-coral">
                {{ selectedApp.company?.website }}
              </a>
            </div>
          </div>
        </div>
      </div>

      <div class="modal-footer">
        <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Close</button>
      </div>
    </template>
  </EmergingDialog>
</template>

<script setup>
import { computed } from "vue";
import { Briefcase, Calendar, Building2 } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import Timeline from "../../ui/Timeline.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

const props = defineProps({
  visible: { type: Boolean, default: false },
  originRect: { type: Object, default: null },
  selectedApp: Object,
});

defineEmits(["close"]);

const formatDate = (dateStr) =>
  dateStr ? new Date(dateStr).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" }) : "N/A";

const progressEvents = computed(() => {
  const status = props.selectedApp?.application?.status || "Applied";
  const appliedDate = formatDate(props.selectedApp?.application?.applied_date);
  const interviewDate = props.selectedApp?.application?.interview_date
    ? formatDate(props.selectedApp.application.interview_date)
    : "Pending schedule";

  const stages = ["Applied", "Shortlisted", "Interview Scheduled", "Selected"];
  const idx = stages.indexOf(status);

  const stateFor = (stageIndex) => {
    if (status === "Rejected") {
      if (stageIndex === 0) return "done";
      if (stageIndex === 3) return "danger";
      return "pending";
    }
    if (idx === stageIndex) {
      return status === "Selected" ? "success" : "active";
    }
    return idx > stageIndex ? "done" : "pending";
  };

  return [
    { status: "Applied", detail: `Submitted on ${appliedDate}`, state: stateFor(0) },
    { status: "Shortlisted", detail: "Profile screening", state: stateFor(1) },
    { status: "Interview Round", detail: interviewDate, state: stateFor(2) },
    {
      status: status === "Selected" ? "Selected" : status === "Rejected" ? "Rejected" : "Final Outcome",
      detail: status === "Selected" ? "Offer confirmed" : status === "Rejected" ? "Not selected" : "Awaiting decision",
      state: stateFor(3),
    },
  ];
});
</script>

<style scoped>
.modal-header-ink {
  background: #2D3142;
}

.detail-section {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
  padding: 1rem;
}
</style>
