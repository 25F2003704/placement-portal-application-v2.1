<!-- Create Drive Modal -->
<template>
  <div class="modal fade" id="createDriveModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-lg">
      <div class="modal-content">
        <div class="modal-header bg-primary text-white">
          <h5 class="modal-title">{{ editingDriveId ? "Edit Drive" : "Create Drive" }}</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" ref="closeModalBtn"></button>
        </div>
        <form @submit.prevent="emit('save')">
          <div class="modal-body">
            <div class="mb-3">
              <label class="form-label">Job Title</label>
              <input v-model="driveForm.title" type="text" class="form-control" placeholder="e.g. Software Engineer"
                required />
            </div>
            <div class="mb-3">
              <label class="form-label">Job Description</label>
              <textarea v-model="driveForm.description" class="form-control" rows="3"
                placeholder="Brief role summary..." required></textarea>
            </div>
            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label class="form-label">CTC / Package</label>
                <input v-model="driveForm.package" type="text" class="form-control" placeholder="e.g. 12 LPA"
                  required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Location</label>
                <input v-model="driveForm.location" type="text" class="form-control"
                  placeholder="e.g. Bangalore / Remote" required />
              </div>
            </div>
            <div class="row g-3 mb-3">
              <div class="col-md-4">
                <label class="form-label">Eligible Branch</label>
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
                <label class="form-label">Minimum CGPA</label>
                <input type="number" class="form-control" min="0" max="10" step="0.1" v-model="driveForm.eligible_cgpa"
                  required />
              </div>
              <div class="col-md-4">
                <label class="form-label">Maximum Age</label>
                <input type="number" class="form-control" v-model="driveForm.eligible_age" required />
              </div>
            </div>
            <div class="mb-3">
              <label class="form-label">Application Deadline</label>
              <input v-model="driveForm.application_deadline" type="date" class="form-control" required />
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
            <button type="submit" class="btn btn-primary">{{ editingDriveId ? "Save Changes" : "Publish Drive" }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>
<script setup>
defineProps({
  driveForm: Object,
  editingDriveId: Number
})

const emit = defineEmits([

  "save"

])

</script>