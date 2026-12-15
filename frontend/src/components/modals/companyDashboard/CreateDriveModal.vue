<!-- Create Drive Modal -->
<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="760px"
    theme="glass-light"
    @close="requestClose"
  >
    <div class="company-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-3 min-w-0">
        <div class="company-header-icon">
          <Briefcase :size="18" class="text-coral" />
        </div>
        <h5 class="company-modal-title text-truncate mb-0">{{ editingDriveId ? "Edit Drive" : "Create Drive" }}</h5>
      </div>
      <button type="button" class="company-close-btn" aria-label="Close" @click="requestClose">
        <X :size="18" />
      </button>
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
                <GlassSelect
                  v-model="driveForm.eligible_branch"
                  placeholder="Select Branch"
                  :options="['All branches', 'CSE', 'IT', 'ECE', 'EEE', 'ME', 'Civil', 'BS Data Science']"
                  required
                />
              </div>
              <div class="col-md-4">
                <label class="form-label small fw-semibold text-secondary">Minimum CGPA</label>
                <input type="number" class="form-control" min="0" max="10" step="0.1" v-model="driveForm.eligible_cgpa" required />
              </div>
              <div class="col-md-4">
                <label class="form-label small fw-semibold text-secondary">Maximum Age</label>
                <input type="number" class="form-control" min="16" max="100" v-model="driveForm.eligible_age" required />
              </div>
            </div>
            <div class="mb-0">
              <label class="form-label small fw-semibold text-secondary">Application Deadline</label>
              <DatePicker v-model="driveForm.application_deadline" placeholder="Pick a deadline date" placement="top" min-date="today" required />
            </div>
          </div>
          <div class="company-modal-footer px-4 py-3 d-flex justify-content-end gap-2">
            <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="requestClose">Cancel</button>
            <button type="submit" class="btn btn-primary btn-sm px-4">
              {{ editingDriveId ? "Save Changes" : "Publish Drive" }}
            </button>
          </div>
        </form>
  </EmergingDialog>
</template>

<script setup>
import { ref, watch } from "vue";
import { Briefcase, X } from "lucide-vue-next";
import DatePicker from "../../ui/DatePicker.vue";
import GlassSelect from "../../ui/GlassSelect.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";
import { useConfirm } from "../../../composables/useConfirm";

const props = defineProps({
  visible: Boolean,
  originRect: { type: Object, default: null },
  driveForm: Object,
  editingDriveId: Number,
});

const emit = defineEmits(["save", "close"]);
const { confirmAction } = useConfirm();
const initialSnapshot = ref("");

watch(
  () => props.visible,
  (isOpen) => {
    if (isOpen) {
      initialSnapshot.value = JSON.stringify(props.driveForm || {});
    }
  },
  { immediate: true }
);

async function requestClose() {
  const isDirty = JSON.stringify(props.driveForm || {}) !== initialSnapshot.value;
  if (!isDirty) {
    emit("close");
    return;
  }
  const confirmed = await confirmAction({
    title: "Discard unsaved drive?",
    message: "You have unsaved drive details. Closing now will discard them.",
    confirmText: "Discard",
    cancelText: "Keep Editing",
    variant: "danger",
  });
  if (confirmed) emit("close");
}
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

.company-modal-footer {
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}

.company-modal-footer .btn-outline-ink {
  background: rgba(255, 255, 255, 0.75);
  border-color: rgba(15, 23, 42, 0.12);
}
</style>
