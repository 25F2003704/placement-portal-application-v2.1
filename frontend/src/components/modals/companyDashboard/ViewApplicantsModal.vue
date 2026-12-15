<!-- View Applicants Modal -->
<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="1040px"
    theme="glass-light"
    @close="emit('close')"
  >
    <div class="company-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-3 min-w-0">
        <div class="company-header-icon">
          <Users :size="18" class="text-coral" />
        </div>
        <h5 class="company-modal-title text-truncate mb-0">
          Applicants List {{ selectedDriveId ? `(Drive #${selectedDriveId})` : "(All Drives)" }}
        </h5>
      </div>
      <button type="button" class="company-close-btn" aria-label="Close" @click="emit('close')">
        <X :size="18" />
      </button>
    </div>
    <div class="modal-body p-4">
          <div v-if="filteredApplicants.length === 0" class="text-center text-muted py-4">
            No applicants found for this drive.
          </div>
          <div v-else class="table-responsive">
            <table class="table portal-table table-hover align-middle">
              <thead>
                <tr>
                  <th>Student Name</th>
                  <th>Branch</th>
                  <th>CGPA</th>
                  <th>Current Status</th>
                  <th>Applied Date</th>
                  <th class="text-end">Action</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="applicant in filteredApplicants" :key="applicant.application_id">
                  <td class="fw-semibold">{{ applicant.student_name }}</td>
                  <td><span class="badge bg-light text-dark border">{{ applicant.branch }}</span></td>
                  <td class="fw-semibold">{{ applicant.cgpa }}</td>
                  <td><StatusBadge :status="applicant.status" /></td>
                  <td class="text-muted">{{ applicant.applied_date || "N/A" }}</td>
                  <td class="text-end">
                    <button
                      class="btn btn-sm btn-outline-primary"
                      @click="emit('viewApplicant', applicant, $event)"
                    >
                      <Eye :size="14" />
                      <span>Review</span>
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
  </EmergingDialog>
</template>

<script setup>
import { Users, Eye, X } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

const { visible, originRect, selectedDriveId, filteredApplicants } = defineProps({
  visible: Boolean,
  originRect: { type: Object, default: null },
  selectedDriveId: Number,
  filteredApplicants: Array,
});

const emit = defineEmits(["viewApplicant", "close"]);
</script>

<style scoped>
.company-modal-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.company-header-icon {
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

.company-modal-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.company-close-btn {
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

.company-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.company-close-btn:focus-visible {
  box-shadow: 0 0 0 2px rgba(239, 131, 84, 0.45);
}
</style>
