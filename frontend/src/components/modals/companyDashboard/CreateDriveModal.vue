<!-- Create Drive Modal -->
<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="760px"
    @close="emit('close')"
  >
    <div class="modal-header modal-header-ink text-white">
      <div class="d-flex align-items-center gap-2">
        <Briefcase :size="18" class="text-coral" />
        <h5 class="modal-title fw-bold mb-0">{{ editingDriveId ? "Edit Drive" : "Create Drive" }}</h5>
      </div>
      <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="emit('close')"></button>
    </div>
    <form @submit.prevent="emit('save')">
      <div class="modal-body p-4">
            <div class="mb-3">
              <label class="form-label small fw-semibold text-secondary">Job Title</label>
              <input v-model="driveForm.title" type="text" class="form-control" placeholder="e.g. Software Engineer" required />
            </div>
            <div class="mb-3">
              <label class="form-label small fw-semibold text-secondary">Job Description</label>
              <textarea v-model="driveForm.description" class="form-control" rows="3" placeholder="Brief role summary..." required></textarea>
            </div>
            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label class="form-label small fw-semibold text-secondary">CTC / Package</label>
                <input v-model="driveForm.package" type="text" class="form-control" placeholder="e.g. 12 LPA" required />
              </div>
              <div class="col-md-6">
                <label class="form-label small fw-semibold text-secondary">Location</label>
                <input v-model="driveForm.location" type="text" class="form-control" placeholder="e.g. Bangalore / Remote" required />
              </div>
            </div>
            <div class="row g-3 mb-3">
              <div class="col-md-4">
                <label class="form-label small fw-semibold text-secondary">Eligible Branch</label>
                <select class="form-select" v-model="driveForm.eligible_branch" required>
                  <option value="">Select Branch</option>
                  <option>All branches</option>
                  <option>CSE</option>
                  <option>IT</option>
                  <option>ECE</option>
                  <option>EEE</option>
                  <option>ME</option>
                  <option>Civil</option>
                  <option>BS Data Science</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label small fw-semibold text-secondary">Minimum CGPA</label>
                <input type="number" class="form-control" min="0" max="10" step="0.1" v-model="driveForm.eligible_cgpa" required />
              </div>
              <div class="col-md-4">
                <label class="form-label small fw-semibold text-secondary">Maximum Age</label>
                <input type="number" class="form-control" v-model="driveForm.eligible_age" required />
              </div>
            </div>
            <div class="mb-0">
              <label class="form-label small fw-semibold text-secondary">Application Deadline</label>
              <DatePicker v-model="driveForm.application_deadline" placeholder="Pick a deadline date" placement="top" required />
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="emit('close')">Cancel</button>
            <button type="submit" class="btn btn-primary btn-sm px-4">
              {{ editingDriveId ? "Save Changes" : "Publish Drive" }}
            </button>
          </div>
        </form>
  </EmergingDialog>
</template>

<script setup>
import { Briefcase } from "lucide-vue-next";
import DatePicker from "../../ui/DatePicker.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

defineProps({
  visible: Boolean,
  originRect: { type: Object, default: null },
  driveForm: Object,
  editingDriveId: Number,
});

const emit = defineEmits(["save", "close"]);
</script>

<style scoped>
.modal-header-ink {
  background: #2D3142;
  border-bottom: 1px solid rgba(191, 192, 192, 0.2);
}
</style>
