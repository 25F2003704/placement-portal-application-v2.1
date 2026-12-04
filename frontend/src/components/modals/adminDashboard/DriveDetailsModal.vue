<template>
  <EmergingDialog
    :visible="show && !!driveData"
    :origin-rect="originRect"
    max-width="760px"
    @close="$emit('close')"
  >
    <template v-if="driveData">
      <div class="modal-header modal-header-ink text-white d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-2">
          <Briefcase :size="18" class="text-coral" />
          <h5 class="modal-title fw-bold mb-0">Drive Details</h5>
        </div>
        <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="$emit('close')"></button>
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

      <div class="modal-footer">
        <button class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Close</button>
      </div>
    </template>
  </EmergingDialog>
</template>

<script setup>
import { Briefcase, Building2, Info } from "lucide-vue-next";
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
