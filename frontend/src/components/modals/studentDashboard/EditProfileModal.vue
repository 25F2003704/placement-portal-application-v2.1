<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="448px"
    theme="dark"
    :close-on-backdrop="false"
    @close="$emit('close')"
  >
    <div class="p-4">
      <!-- Header -->
      <div class="d-flex align-items-center justify-content-between mb-4">
        <h5 class="fw-bold text-white mb-0">Edit Profile</h5>
        <button type="button" class="btn-dialog-close" aria-label="Close" @click="$emit('close')">
          <X :size="18" />
        </button>
      </div>

      <!-- Avatar + Student Summary -->
      <div class="d-flex align-items-center gap-3 mb-4 pb-3 border-bottom border-white border-opacity-10">
        <div class="dialog-avatar">
          {{ (editProfile?.name || student?.name || "S").charAt(0).toUpperCase() }}
        </div>
        <div class="min-w-0">
          <p class="fw-semibold text-white mb-0 text-truncate" style="font-size: 1.05rem;">
            {{ editProfile?.name || student?.name || "Student" }}
          </p>
          <p class="mb-0 small text-truncate" style="color: rgba(255, 255, 255, 0.6);">
            {{ student?.email || "student@skillbridge" }}
          </p>
        </div>
      </div>

      <!-- Original Profile Edit Columns -->
      <form @submit.prevent="onSave">
        <div class="d-flex flex-column gap-3">
          <div>
            <label for="ep-name" class="form-label small fw-semibold text-white-50 mb-1">Full Name</label>
            <input
              id="ep-name"
              class="form-control dialog-input"
              v-model="editProfile.name"
              placeholder="Enter full name"
              required
            />
          </div>

          <div>
            <label for="ep-branch" class="form-label small fw-semibold text-white-50 mb-1">Branch</label>
            <select id="ep-branch" class="form-select dialog-input" v-model="editProfile.branch" required>
              <option value="" disabled>Select Branch</option>
              <option>CSE</option>
              <option>ECE</option>
              <option>EEE</option>
              <option>ME</option>
              <option>IT</option>
              <option>CE</option>
              <option>BS Data Science</option>
            </select>
          </div>

          <div class="row g-3">
            <div class="col-6">
              <label for="ep-cgpa" class="form-label small fw-semibold text-white-50 mb-1">CGPA</label>
              <input
                id="ep-cgpa"
                type="number"
                step="0.01"
                min="0"
                max="10"
                class="form-control dialog-input"
                v-model="editProfile.cgpa"
                required
              />
            </div>
            <div class="col-6">
              <label for="ep-age" class="form-label small fw-semibold text-white-50 mb-1">Age</label>
              <input
                id="ep-age"
                type="number"
                min="15"
                max="60"
                class="form-control dialog-input"
                v-model="editProfile.age"
                required
              />
            </div>
          </div>

          <div>
            <label for="ep-contact" class="form-label small fw-semibold text-white-50 mb-1">Phone</label>
            <input
              id="ep-contact"
              class="form-control dialog-input"
              v-model="editProfile.contact"
              placeholder="Enter phone number"
              required
            />
          </div>
        </div>

        <div class="d-flex justify-content-end gap-2 mt-4 pt-2">
          <button type="button" class="btn btn-dialog-cancel btn-sm px-3 py-2" @click="$emit('close')">
            Cancel
          </button>
          <button type="submit" class="btn btn-dialog-save btn-sm px-3 py-2">
            Save Changes
          </button>
        </div>
      </form>
    </div>
  </EmergingDialog>
</template>

<script setup>
import { X } from "lucide-vue-next";
import EmergingDialog from "../../ui/EmergingDialog.vue";

defineProps({
  visible: { type: Boolean, default: false },
  editProfile: { type: Object, required: true },
  student: { type: Object, default: () => ({}) },
  originRect: { type: Object, default: null },
});

const emit = defineEmits(["save", "close"]);

function onSave() {
  emit("save");
  emit("close");
}
</script>

<style scoped>
.btn-dialog-close {
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.6);
  padding: 0.25rem;
  border-radius: 6px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: color 0.15s ease, background-color 0.15s ease;
}

.btn-dialog-close:hover {
  color: #FFFFFF;
  background: rgba(255, 255, 255, 0.08);
}

.dialog-avatar {
  width: 54px;
  height: 54px;
  border-radius: 999px;
  background: linear-gradient(135deg, #EF8354 0%, #4F5D75 100%);
  color: #FFFFFF;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  font-size: 1.4rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  border: 2px solid rgba(255, 255, 255, 0.18);
}

.dialog-input {
  background-color: #0B0E16;
  border: 1px solid rgba(255, 255, 255, 0.16);
  color: #FFFFFF;
  border-radius: 8px;
  padding: 0.55rem 0.8rem;
  font-size: 0.9rem;
}

.dialog-input:focus {
  background-color: #0B0E16;
  border-color: #EF8354;
  color: #FFFFFF;
  box-shadow: 0 0 0 0.16rem rgba(239, 131, 84, 0.22);
}

.dialog-input option {
  background: #141722;
  color: #FFFFFF;
}

.btn-dialog-cancel {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: #FFFFFF;
}

.btn-dialog-cancel:hover {
  background: rgba(255, 255, 255, 0.14);
  color: #FFFFFF;
}

.btn-dialog-save {
  background: #FFFFFF;
  border: 1px solid #FFFFFF;
  color: #141722;
  font-weight: 700;
}

.btn-dialog-save:hover {
  background: #EF8354;
  border-color: #EF8354;
  color: #FFFFFF;
}
</style>
