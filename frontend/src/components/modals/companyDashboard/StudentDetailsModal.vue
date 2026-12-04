<!-- Student Details Modal -->
<template>
  <EmergingDialog
    :visible="visible && !!selectedApplicant"
    :origin-rect="originRect"
    max-width="760px"
    :z-index="1075"
    @close="emit('close')"
  >
    <div class="modal-header modal-header-ink text-white">
      <div class="d-flex align-items-center gap-2">
        <UserCheck :size="18" class="text-coral" />
        <h5 class="modal-title fw-bold mb-0">Candidate Profile & Evaluation</h5>
      </div>
      <button type="button" class="btn-close btn-close-white" aria-label="Close" @click="emit('close')"></button>
    </div>

    <div class="modal-body p-4" v-if="selectedApplicant">
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <div class="detail-section h-100">
                <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
                  <User :size="15" class="text-coral" />
                  <span>Student Information</span>
                </h6>
                <div class="d-flex flex-column gap-1 small">
                  <div><span class="text-muted">Full Name:</span> <strong>{{ selectedApplicant.student_name }}</strong></div>
                  <div><span class="text-muted">Email:</span> {{ selectedApplicant.email || "N/A" }}</div>
                  <div><span class="text-muted">Phone:</span> {{ selectedApplicant.phone || "N/A" }}</div>
                  <div><span class="text-muted">Age:</span> {{ selectedApplicant.age || "N/A" }}</div>
                  <div><span class="text-muted">Branch:</span> {{ selectedApplicant.branch }}</div>
                  <div><span class="text-muted">CGPA:</span> <strong>{{ selectedApplicant.cgpa }}</strong></div>
                </div>
              </div>
            </div>

            <div class="col-md-6">
              <div class="detail-section h-100">
                <h6 class="fw-bold mb-2 d-flex align-items-center gap-2">
                  <Briefcase :size="15" class="text-coral" />
                  <span>Application Details</span>
                </h6>
                <div class="d-flex flex-column gap-2 small">
                  <div><span class="text-muted">Drive Title:</span> <strong>{{ selectedApplicant.drive_title }}</strong></div>
                  <div><span class="text-muted">Applied Date:</span> {{ selectedApplicant.applied_date || "N/A" }}</div>
                  <div class="d-flex align-items-center gap-2">
                    <span class="text-muted">Status:</span>
                    <StatusBadge :status="selectedApplicant.status" />
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="detail-section mb-3 d-flex flex-wrap justify-content-between align-items-center gap-2">
            <span class="small"><strong>Resume:</strong> Review the candidate's uploaded PDF resume</span>
            <button class="btn btn-outline-primary btn-sm" :disabled="!selectedApplicant.resume" @click="emit('resume')">
              <FileText :size="14" />
              <span>View Resume PDF</span>
            </button>
          </div>

          <div class="border-top pt-3">
            <h6 class="fw-bold mb-3">Workflow Actions</h6>

            <div v-if="applicantStatus === 'Applied'" class="d-flex gap-2">
              <button class="btn btn-primary btn-sm px-3" @click="emit('shortlist')">
                <CheckCircle2 :size="15" />
                <span>Shortlist Candidate</span>
              </button>
              <button class="btn btn-outline-danger btn-sm px-3" @click="emit('reject')">
                <XCircle :size="15" />
                <span>Reject</span>
              </button>
            </div>

            <div v-else-if="applicantStatus === 'Shortlisted'" class="detail-section">
              <h6 class="fw-bold text-coral mb-3 d-flex align-items-center gap-2">
                <Calendar :size="16" />
                <span>Schedule Interview</span>
              </h6>
              <form @submit.prevent="emit('schedule')">
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="form-label small fw-semibold text-secondary">Interview Date</label>
                    <DatePicker v-model="interviewForm.interview_date" placeholder="Pick interview date" required />
                  </div>
                  <div class="col-md-6">
                    <label class="form-label small fw-semibold text-secondary">Interview Time</label>
                    <TimePicker v-model="interviewForm.interview_time" placeholder="Pick interview time" required />
                  </div>
                </div>

                <div class="mb-3">
                  <label class="form-label small fw-semibold text-secondary d-block">Interview Type</label>
                  <div class="form-check form-check-inline">
                    <input class="form-check-input" type="radio" value="Offline" id="offlineType" v-model="interviewForm.interview_type" />
                    <label class="form-check-label small" for="offlineType">Offline</label>
                  </div>
                  <div class="form-check form-check-inline">
                    <input class="form-check-input" type="radio" value="Online" id="onlineType" v-model="interviewForm.interview_type" />
                    <label class="form-check-label small" for="onlineType">Online</label>
                  </div>
                </div>

                <div v-if="interviewForm.interview_type === 'Offline'" class="mb-3">
                  <label class="form-label small fw-semibold text-secondary">Interview Location</label>
                  <input type="text" class="form-control" placeholder="e.g. Office Campus, Building 4" v-model="interviewForm.interview_location" required />
                </div>

                <div v-if="interviewForm.interview_type === 'Online'" class="mb-3">
                  <label class="form-label small fw-semibold text-secondary">Google Meet Link</label>
                  <input type="url" class="form-control" placeholder="https://meet.google.com/xyz-abc-def" v-model="interviewForm.meet_link" required />
                </div>

                <button type="submit" class="btn btn-primary w-100">
                  <Calendar :size="15" />
                  <span>Schedule Interview</span>
                </button>
              </form>
            </div>

            <div v-else-if="applicantStatus === 'Interview Scheduled'">
              <div class="detail-section mb-3">
                <h6 class="fw-bold mb-2">Interview Scheduled</h6>
                <div class="small d-flex flex-column gap-1">
                  <div><strong>Date:</strong> {{ selectedApplicant.interview_date || interviewForm.interview_date }}</div>
                  <div><strong>Time:</strong> {{ selectedApplicant.interview_time || interviewForm.interview_time }}</div>
                  <div v-if="selectedApplicant.interview_location || interviewForm.interview_location">
                    <strong>Location:</strong> {{ selectedApplicant.interview_location || interviewForm.interview_location }}
                  </div>
                  <div v-if="selectedApplicant.meet_link || interviewForm.meet_link">
                    <strong>Meet Link:</strong>
                    <a :href="selectedApplicant.meet_link || interviewForm.meet_link" target="_blank" class="ms-1 text-coral">
                      {{ selectedApplicant.meet_link || interviewForm.meet_link }}
                    </a>
                  </div>
                </div>
              </div>
              <div class="d-flex gap-2">
                <button class="btn btn-success btn-sm px-3" @click="emit('select')">
                  <CheckCircle2 :size="15" />
                  <span>Select Candidate</span>
                </button>
                <button class="btn btn-outline-danger btn-sm px-3" @click="emit('reject')">
                  <XCircle :size="15" />
                  <span>Reject</span>
                </button>
              </div>
            </div>

            <div v-else-if="applicantStatus === 'Selected'" class="alert alert-success text-center fw-semibold mb-0">
              Student Selected
            </div>

            <div v-else-if="applicantStatus === 'Rejected'" class="alert alert-danger text-center fw-semibold mb-0">
              Student Rejected
            </div>
          </div>
        </div>
  </EmergingDialog>
</template>

<script setup>
import { UserCheck, User, Briefcase, FileText, CheckCircle2, XCircle, Calendar } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import DatePicker from "../../ui/DatePicker.vue";
import TimePicker from "../../ui/TimePicker.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";

const { visible, originRect, selectedApplicant, interviewForm, applicantStatus } = defineProps({
  visible: Boolean,
  originRect: { type: Object, default: null },
  selectedApplicant: Object,
  interviewForm: Object,
  applicantStatus: String,
});

const emit = defineEmits(["resume", "shortlist", "reject", "schedule", "select", "close"]);
</script>

<style scoped>
.modal-header-ink {
  background: #2D3142;
  border-bottom: 1px solid rgba(191, 192, 192, 0.2);
}

.detail-section {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
  padding: 1rem;
}
</style>
