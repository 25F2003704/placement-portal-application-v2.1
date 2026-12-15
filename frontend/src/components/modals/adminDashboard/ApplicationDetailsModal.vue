<template>
  <EmergingDialog
    :visible="show && !!applicationData"
    :origin-rect="originRect"
    max-width="760px"
    theme="glass-light"
    @close="$emit('close')"
  >
    <template v-if="applicationData">
      <div class="admin-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-3 min-w-0">
          <div class="admin-header-icon">
            <FileCheck2 :size="18" class="text-coral" />
          </div>
          <div class="min-w-0">
            <h5 class="admin-modal-title text-truncate mb-0">Placement Application Details</h5>
            <p class="admin-modal-subtitle mb-0 text-truncate">
              {{ applicationData.student?.name || "Student" }} · {{ applicationData.company?.company_name || "Company" }}
            </p>
          </div>
        </div>
        <button type="button" class="admin-close-btn" aria-label="Close" @click="$emit('close')">
          <X :size="18" />
        </button>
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

      <div class="admin-modal-footer px-4 py-3 d-flex justify-content-end">
        <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Close</button>
      </div>
    </template>
  </EmergingDialog>
</template>

<script setup>
import { FileCheck2, User, Building2, Briefcase, Calendar, Download, X } from "lucide-vue-next";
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
.admin-modal-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.admin-header-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: rgba(239, 131, 84, 0.12);
  border: 1px solid rgba(239, 131, 84, 0.22);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.admin-modal-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.admin-modal-subtitle {
  font-size: 0.77rem;
  color: var(--sunset-slate, #4f5d75);
  margin-top: 1px;
}

.admin-close-btn {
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
  flex-shrink: 0;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.admin-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.admin-close-btn:focus-visible {
  box-shadow: 0 0 0 2px rgba(239, 131, 84, 0.45);
}

.detail-section {
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(15, 23, 42, 0.07);
  border-radius: 12px;
  padding: 1.05rem 1.2rem;
  box-shadow: 0 2px 8px -2px rgba(15, 23, 42, 0.05);
}

.admin-modal-footer {
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}

.admin-modal-footer .btn-outline-ink {
  background: rgba(255, 255, 255, 0.75);
  border-color: rgba(15, 23, 42, 0.12);
}
</style>
