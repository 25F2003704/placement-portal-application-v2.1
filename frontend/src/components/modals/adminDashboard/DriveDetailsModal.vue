<template>
  <EmergingDialog
    :visible="show && !!driveData"
    :origin-rect="originRect"
    max-width="760px"
    theme="glass-light"
    @close="$emit('close')"
  >
    <template v-if="driveData">
      <div class="admin-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-3 min-w-0">
          <div class="admin-header-icon">
            <Briefcase :size="18" class="text-coral" />
          </div>
          <div class="min-w-0">
            <h5 class="admin-modal-title text-truncate mb-0">Drive Details</h5>
            <p class="admin-modal-subtitle mb-0 text-truncate">
              {{ driveData.company?.company_name || "Company" }} · {{ driveData.drive?.title || "Placement Drive" }}
            </p>
          </div>
        </div>
        <button type="button" class="admin-close-btn" aria-label="Close" @click="$emit('close')">
          <X :size="18" />
        </button>
      </div>

      <div class="p-4 overflow-y-auto" style="max-height: calc(100vh - 10rem);">
          <div class="d-flex flex-wrap justify-content-between align-items-start gap-2 mb-3">
            <div>
              <h5 class="fw-bold mb-1">{{ driveData.drive?.title || "-" }}</h5>
              <p class="small text-muted mb-0">{{ driveData.company?.company_name || "-" }}</p>
            </div>
            <div class="d-flex gap-2">
              <StatusBadge :status="driveData.drive?.status" />
              <StatusBadge :status="driveData.drive?.drive_status" />
            </div>
          </div>

          <div class="detail-section mb-3">
            <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
              <Building2 :size="16" class="text-coral" />
              <span>Company Information</span>
            </h6>
            <div class="row g-2 small">
              <div class="col-md-6"><span class="text-muted">HR Name:</span> {{ driveData.company?.hr_name || "-" }}</div>
              <div class="col-md-6"><span class="text-muted">Email:</span> {{ driveData.company?.email || "-" }}</div>
              <div class="col-12"><span class="text-muted">Website:</span> {{ driveData.company?.website || "-" }}</div>
            </div>
          </div>

          <div class="detail-section mb-3">
            <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
              <Info :size="16" class="text-coral" />
              <span>Role & Eligibility</span>
            </h6>
            <div class="row g-2 small">
              <div class="col-md-6"><span class="text-muted">Package:</span> <strong>{{ driveData.drive?.package || "-" }}</strong></div>
              <div class="col-md-6"><span class="text-muted">Location:</span> {{ driveData.drive?.location || "-" }}</div>
              <div class="col-md-4"><span class="text-muted">Deadline:</span> {{ driveData.drive?.deadline || "-" }}</div>
              <div class="col-md-4"><span class="text-muted">Eligible Branch:</span> {{ driveData.drive?.eligible_branch || "-" }}</div>
              <div class="col-md-4"><span class="text-muted">Min CGPA:</span> {{ driveData.drive?.eligible_cgpa || "-" }}</div>
              <div class="col-md-4"><span class="text-muted">Max Age:</span> {{ driveData.drive?.eligible_age || "-" }}</div>
              <div class="col-12 mt-2">
                <span class="text-muted d-block mb-1">Description:</span>
                <p class="mb-0 text-secondary">{{ driveData.drive?.description || "No description provided." }}</p>
              </div>
            </div>
          </div>

          <div class="row g-2 text-center">
            <div class="col-6 col-sm-3">
              <div class="detail-section py-2">
                <small class="text-muted d-block">Applicants</small>
                <strong class="fs-5">{{ driveData.drive?.applicant_count || 0 }}</strong>
              </div>
            </div>
            <div class="col-6 col-sm-3">
              <div class="detail-section py-2">
                <small class="text-muted d-block">Shortlisted</small>
                <strong class="fs-5 text-warning">{{ driveData.drive?.shortlisted_count || 0 }}</strong>
              </div>
            </div>
            <div class="col-6 col-sm-3">
              <div class="detail-section py-2">
                <small class="text-muted d-block">Selected</small>
                <strong class="fs-5 text-success">{{ driveData.drive?.selected_count || 0 }}</strong>
              </div>
            </div>
            <div class="col-6 col-sm-3">
              <div class="detail-section py-2">
                <small class="text-muted d-block">Rejected</small>
                <strong class="fs-5 text-danger">{{ driveData.drive?.rejected_count || 0 }}</strong>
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
import { Briefcase, Building2, Info, X } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

defineProps({
  show: Boolean,
  originRect: { type: Object, default: null },
  driveData: Object,
});

defineEmits(["close"]);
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
