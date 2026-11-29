<template>
  <div class="modal fade" id="editProfileModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header bg-primary text-white">
          <h5 class="modal-title mb-0">Edit Profile</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
        </div>
        <div class="modal-body">
          <div class="mb-2">
            <label class="form-label small fw-bold">Full Name</label>
            <input class="form-control form-control-sm" v-model="editProfile.name" />
          </div>
          <div class="mb-2">
            <label class="form-label small fw-bold">Branch</label>
            <select class="form-select form-select-sm" v-model="editProfile.branch">
              <option>CSE</option>
              <option>ECE</option>
              <option>EEE</option>
              <option>ME</option>
              <option>IT</option>
              <option>CE</option>
              <option>BS Data Science</option>
            </select>
          </div>
          <div class="mb-2">
            <label class="form-label small fw-bold">CGPA</label>
            <input type="number" step="0.01" class="form-control form-control-sm" v-model="editProfile.cgpa" />
          </div>
          <div class="mb-2">
            <label class="form-label small fw-bold">Age</label>
            <input type="number" class="form-control form-control-sm" v-model="editProfile.age" />
          </div>
          <div class="mb-2">
            <label class="form-label small fw-bold">Phone</label>
            <input class="form-control form-control-sm" v-model="editProfile.contact" />
          </div>
        </div>
        <div class="modal-footer">
          <button class="btn btn-secondary btn-sm" data-bs-dismiss="modal">Cancel</button>
          <button class="btn btn-primary btn-sm" @click="$emit('save')" data-bs-dismiss="modal">Save Changes</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({ editProfile: Object });
defineEmits(['save']);
</script>