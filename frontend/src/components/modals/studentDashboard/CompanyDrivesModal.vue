<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="760px"
    @close="$emit('close')"
  >
    <div class="modal-header modal-header-ink text-white d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-2">
        <Building2 :size="18" class="text-coral" />
        <h5 class="modal-title fw-bold mb-0">{{ selectedCompany?.company?.company_name }} — Drives</h5>
      </div>
      <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="$emit('close')"></button>
    </div>

    <div class="p-4 overflow-y-auto" style="max-height: calc(100vh - 10rem);">
      <div v-if="!student?.resume_uploaded" class="alert alert-warning small py-2 mb-3">
        Upload your PDF resume from your profile card before applying to placement drives.
      </div>

      <div v-if="!selectedCompany?.drives || selectedCompany.drives.length === 0" class="text-center text-muted py-4">
        No placement drives listed for this company yet.
      </div>

      <div v-else class="d-flex flex-column gap-3">
        <div v-for="drive in selectedCompany.drives" :key="drive.id" class="drive-item-card p-3">
          <div class="d-flex justify-content-between align-items-start mb-2 flex-wrap gap-2">
            <div>
              <h6 class="fw-bold mb-1">{{ drive.title }}</h6>
              <div class="d-flex flex-wrap gap-1">
                <span class="badge portal-badge bg-light text-dark border">{{ drive.location }}</span>
                <span class="badge portal-badge bg-coral-soft">CTC: {{ drive.package }} LPA</span>
                <span
                  class="badge portal-badge"
                  :class="drive.is_eligible === false ? 'bg-warning-subtle text-warning-emphasis' : 'bg-success-subtle text-success-emphasis'"
                >
                  {{ drive.is_eligible === false ? "Criteria Not Met" : "Eligible" }}
                </span>
              </div>
            </div>
            <button
              @click="$emit('apply', drive)"
              class="btn btn-primary btn-sm px-3"
              :disabled="isApplied(drive.id) || !student.resume_uploaded || drive.is_eligible === false"
            >
              <span v-if="isApplied(drive.id)">Applied</span>
              <span v-else-if="drive.is_eligible === false">Ineligible</span>
              <span v-else>Apply Now</span>
            </button>
          </div>

          <p class="small text-secondary mb-2" v-if="drive.description">{{ drive.description }}</p>

          <div class="row g-2 small criteria-grid p-2 rounded">
            <div class="col-6 col-sm-3"><strong>Min CGPA:</strong> {{ drive.eligible_cgpa }}</div>
            <div class="col-6 col-sm-3"><strong>Branch:</strong> {{ drive.eligible_branch }}</div>
            <div class="col-6 col-sm-3"><strong>Max Age:</strong> {{ drive.eligible_age }} yrs</div>
            <div class="col-6 col-sm-3"><strong>Deadline:</strong> {{ formatDate(drive.application_deadline) }}</div>
          </div>
        </div>
      </div>
    </div>

    <div class="modal-footer">
      <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">Close</button>
    </div>
  </EmergingDialog>
</template>

<script setup>
import { Building2 } from "lucide-vue-next";
import EmergingDialog from "../../ui/EmergingDialog.vue";

const props = defineProps({
  visible: { type: Boolean, default: false },
  originRect: { type: Object, default: null },
  selectedCompany: Object,
  student: Object,
  applications: Array,
});

defineEmits(["apply", "close"]);

const isApplied = (driveId) => props.applications.some((app) => app.drive?.id === driveId);
const formatDate = (dateStr) =>
  dateStr ? new Date(dateStr).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" }) : "N/A";
</script>

<style scoped>
.modal-header-ink {
  background: rgba(24, 28, 39, 0.45);
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}

.criteria-grid {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: rgba(255, 255, 255, 0.85);
}

.drive-item-card {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
}
</style>
