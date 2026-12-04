<template>
  <EmergingDialog
    :visible="show && !!applicationData"
    :origin-rect="originRect"
    max-width="760px"
    @close="$emit('close')"
  >
    <template v-if="applicationData">
      <div class="modal-header modal-header-ink text-white d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-2">
          <FileCheck2 :size="18" class="text-coral" />
          <h5 class="modal-title fw-bold mb-0">Placement Application Details</h5>
        </div>
        <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="$emit('close')"></button>
      </div>

      <div class="p-4 overflow-y-auto" style="max-height: calc(100vh - 10rem);">
          <!-- Student Information -->
          <div class="detail-section mb-4">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <h6 class="fw-bold mb-0 d-flex align-items-center gap-2">
                <User :size="16" class="text-coral" />
                <span>Student Information</span>
              </h6>
              <button
                v-if="applicationData.student?.resume_uploaded"
                class="btn btn-primary btn-sm"
                @click="$emit('download-resume', applicationData.student.id)"
              >
                <Download :size="14" />
                <span>Download Resume</span>
              </button>
            </div>
            <div class="row g-2 small">
              <div class="col-md-6"><span class="text-muted">Name:</span> <strong>{{ applicationData.student?.name || "N/A" }}</strong></div>
              <div class="col-md-6"><span class="text-muted">Email:</span> {{ applicationData.student?.email || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Phone:</span> {{ applicationData.student?.phone || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Age:</span> {{ applicationData.student?.age || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Branch:</span> {{ applicationData.student?.branch || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">CGPA:</span> <strong>{{ applicationData.student?.cgpa || "N/A" }}</strong></div>
              <div class="col-md-6">
                <span class="text-muted">Resume:</span>
                <span class="ms-1 fw-semibold" :class="applicationData.student?.resume_uploaded ? 'text-success' : 'text-warning'">
                  {{ applicationData.student?.resume_uploaded ? "Uploaded" : "Not Uploaded" }}
                </span>
              </div>
            </div>
          </div>

          <!-- Company & Drive Information -->
          <div class="row g-3 mb-4">
            <div class="col-md-6">
              <div class="detail-section h-100">
                <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
                  <Building2 :size="16" class="text-coral" />
                  <span>Company</span>
                </h6>
                <div class="d-flex flex-column gap-1 small">
                  <div><span class="text-muted">Name:</span> <strong>{{ applicationData.company?.company_name || "N/A" }}</strong></div>
                  <div><span class="text-muted">HR:</span> {{ applicationData.company?.hr_name || "N/A" }}</div>
                  <div><span class="text-muted">Email:</span> {{ applicationData.company?.email || "N/A" }}</div>
                  <div><span class="text-muted">Website:</span> {{ applicationData.company?.website || "N/A" }}</div>
                </div>
              </div>
            </div>
            <div class="col-md-6">
              <div class="detail-section h-100">
                <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
                  <Briefcase :size="16" class="text-coral" />
                  <span>Drive</span>
                </h6>
                <div class="d-flex flex-column gap-1 small">
                  <div><span class="text-muted">Title:</span> <strong>{{ applicationData.drive?.title || "N/A" }}</strong></div>
                  <div><span class="text-muted">Package:</span> {{ applicationData.drive?.package || "N/A" }}</div>
                  <div><span class="text-muted">Location:</span> {{ applicationData.drive?.location || "N/A" }}</div>
                  <div class="d-flex align-items-center gap-2 mt-1">
                    <StatusBadge :status="applicationData.drive?.status" />
                    <StatusBadge :status="applicationData.drive?.drive_status" />
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Application Information -->
          <div class="detail-section">
            <div class="d-flex justify-content-between align-items-center mb-2">
              <h6 class="fw-bold mb-0 d-flex align-items-center gap-2">
                <Calendar :size="16" class="text-coral" />
                <span>Application & Interview</span>
              </h6>
              <StatusBadge :status="applicationData.application?.status" />
            </div>
            <div class="row g-2 small">
              <div class="col-md-6"><span class="text-muted">Applied Date:</span> {{ applicationData.application?.applied_date || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Interview Date:</span> {{ applicationData.application?.interview_date || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Interview Time:</span> {{ applicationData.application?.interview_time || "N/A" }}</div>
              <div class="col-md-6"><span class="text-muted">Location:</span> {{ applicationData.application?.interview_location || "N/A" }}</div>
              <div class="col-12">
                <span class="text-muted">Meeting Link:</span>
                <a
                  v-if="applicationData.application?.meet_link"
                  :href="applicationData.application.meet_link"
                  target="_blank"
                  class="ms-1 text-coral fw-semibold text-decoration-none"
                >
                  Join Meeting
                </a>
                <span v-else class="ms-1">N/A</span>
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
import { FileCheck2, User, Building2, Briefcase, Calendar, Download } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

defineProps({
  show: Boolean,
  originRect: { type: Object, default: null },
  applicationData: Object,
});

defineEmits(["close", "download-resume"]);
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
