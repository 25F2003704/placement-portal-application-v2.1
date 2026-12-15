<template>
  <EmergingDialog
    :visible="visible && !!selectedApp"
    :origin-rect="originRect"
    max-width="680px"
    theme="glass-light"
    @close="$emit('close')"
  >
    <template v-if="selectedApp">
      <div class="app-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-3 min-w-0">
          <div class="app-header-icon">
            <Briefcase :size="18" class="text-coral" />
          </div>
          <div class="min-w-0">
            <h5 class="app-modal-title text-truncate mb-0">
              {{ selectedApp.company?.company_name }} — {{ selectedApp.drive?.title }}
            </h5>
            <p class="app-modal-subtitle mb-0">
              Applied on {{ formatDate(selectedApp.application?.applied_date) }}
            </p>
          </div>
        </div>
        <div class="d-flex align-items-center gap-2 flex-shrink-0">
          <StatusBadge :status="selectedApp.application?.status" />
          <button type="button" class="app-close-btn" aria-label="Close" @click="$emit('close')">
            <X :size="18" />
          </button>
        </div>
      </div>

      <div class="app-modal-body p-4 overflow-y-auto">
        <!-- Application Progress Timeline -->
        <div class="detail-section mb-3">
          <h6 class="detail-section-title mb-3">Application Progress</h6>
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
          <h6 class="detail-section-title mb-2 d-flex align-items-center gap-2">
            <Calendar :size="15" class="text-coral" />
            <span>Interview Details</span>
          </h6>
          <div v-if="!selectedApp.application?.interview_date" class="text-muted small">
            No interview scheduled yet.
          </div>
          <div v-else class="small d-flex flex-column gap-1 detail-list">
            <div><span class="detail-key">Date:</span> {{ formatDate(selectedApp.application?.interview_date) }}</div>
            <div><span class="detail-key">Time:</span> {{ selectedApp.application?.interview_time }}</div>
            <div>
              <span class="detail-key">Location / Link:</span>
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
          <h6 class="detail-section-title mb-2 d-flex align-items-center gap-2">
            <Building2 :size="15" class="text-coral" />
            <span>Company Information</span>
          </h6>
          <div class="small d-flex flex-column gap-1 detail-list">
            <div><span class="detail-key">HR Contact:</span> {{ selectedApp.company?.hr_contact || "N/A" }}</div>
            <div><span class="detail-key">Email:</span> {{ selectedApp.company?.email || "N/A" }}</div>
            <div v-if="selectedApp.company?.website">
              <span class="detail-key">Website:</span>
              <a :href="selectedApp.company?.website" target="_blank" class="ms-1 text-coral fw-medium">
                {{ selectedApp.company?.website }}
              </a>
            </div>
          </div>
        </div>
      </div>

      <div class="app-modal-footer px-4 py-3 d-flex justify-content-end">
        <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Close</button>
      </div>
    </template>
  </EmergingDialog>
</template>

<script setup>
import { computed } from "vue";
import { Briefcase, Calendar, Building2, X } from "lucide-vue-next";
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
.app-modal-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.app-header-icon {
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background: rgba(239, 131, 84, 0.12);
  border: 1px solid rgba(239, 131, 84, 0.22);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.app-modal-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.app-modal-subtitle {
  font-size: 0.77rem;
  color: var(--sunset-slate, #4f5d75);
  margin-top: 1px;
}

.app-close-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid transparent;
  background: transparent;
  color: #64748b;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  outline: none;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.app-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.app-close-btn:focus-visible {
  box-shadow: 0 0 0 2px rgba(239, 131, 84, 0.45);
}

.app-modal-body {
  background: transparent;
  max-height: calc(100vh - 11rem);
}

.detail-section {
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(15, 23, 42, 0.07);
  border-radius: 12px;
  padding: 1.05rem 1.2rem;
  box-shadow: 0 2px 8px -2px rgba(15, 23, 42, 0.05);
}

.detail-section-title {
  font-size: 0.88rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.01em;
}

.detail-list {
  color: var(--sunset-ink, #2d3142);
}

.detail-key {
  font-weight: 600;
  color: var(--sunset-slate, #4f5d75);
}

.app-modal-footer {
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}

.app-modal-footer .btn-outline-ink {
  background: rgba(255, 255, 255, 0.75);
  border-color: rgba(15, 23, 42, 0.12);
}
</style>
