<!-- View Applicants Modal -->
<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="1040px"
    @close="emit('close')"
  >
    <div class="modal-header modal-header-ink text-white">
      <div class="d-flex align-items-center gap-2">
        <Users :size="18" class="text-coral" />
        <h5 class="modal-title fw-bold mb-0">
          Applicants List {{ selectedDriveId ? `(Drive #${selectedDriveId})` : "(All Drives)" }}
        </h5>
      </div>
      <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="emit('close')"></button>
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
import { Users, Eye } from "lucide-vue-next";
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
.modal-header-ink {
  background: #2D3142;
  border-bottom: 1px solid rgba(191, 192, 192, 0.2);
}
</style>
