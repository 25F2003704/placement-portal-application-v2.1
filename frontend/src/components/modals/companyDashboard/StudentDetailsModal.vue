<!-- Student Details Modal -->
<template>
  <EmergingDialog
    :visible="visible && !!selectedApplicant"
    :origin-rect="originRect"
    max-width="760px"
    theme="glass-light"
    :z-index="1075"
    @close="emit('close')"
  >
    <div class="company-modal-header px-4 py-3 d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-3 min-w-0">
        <ProfileAvatar
          :src="candidateAvatarSrc"
          :name="selectedApplicant?.student_name || 'Candidate'"
          :size="38"
          ring-offset="#ffffff"
        />
        <div class="min-w-0">
          <h5 class="company-modal-title text-truncate mb-0">Candidate Profile &amp; Evaluation</h5>
          <p v-if="selectedApplicant" class="company-modal-subtitle mb-0 text-truncate">
            {{ selectedApplicant.student_name }} · {{ selectedApplicant.drive_title }}
          </p>
        </div>
      </div>
      <button type="button" class="company-close-btn" aria-label="Close" @click="emit('close')">
        <X :size="18" />
      </button>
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
                    <DatePicker v-model="interviewForm.interview_date" placeholder="Pick interview date" min-date="today" required />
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
import { computed } from "vue";
import { User, Briefcase, FileText, CheckCircle2, XCircle, Calendar, X } from "lucide-vue-next";
import StatusBadge from "../../ui/StatusBadge.vue";
import DatePicker from "../../ui/DatePicker.vue";
import TimePicker from "../../ui/TimePicker.vue";
import EmergingDialog from "../../ui/EmergingDialog.vue";
import ProfileAvatar from "../../ui/ProfileAvatar.vue";
import { getStudentDemoAvatar } from "../../../utils/demoAvatars";

const { visible, originRect, selectedApplicant, interviewForm, applicantStatus } = defineProps({
  visible: Boolean,
  originRect: { type: Object, default: null },
  selectedApplicant: Object,
  interviewForm: Object,
  applicantStatus: String,
});

const emit = defineEmits(["resume", "shortlist", "reject", "schedule", "select", "close"]);

const candidateAvatarSrc = computed(() => {
  const a = selectedApplicant || {};
  return (
    a.profile_picture ||
    a.avatar_url ||
    a.student_profile_picture ||
    (a.student_id ? localStorage.getItem(`skillbridge_avatar_student_${a.student_id}`) : "") ||
    getStudentDemoAvatar(a) ||
    ""
  );
});
</script>

<style scoped>
.company-modal-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.company-modal-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.company-modal-subtitle {
  font-size: 0.77rem;
  color: var(--sunset-slate, #4f5d75);
  margin-top: 1px;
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

.detail-section {
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(15, 23, 42, 0.07);
  border-radius: 12px;
  padding: 1.05rem 1.2rem;
  box-shadow: 0 2px 8px -2px rgba(15, 23, 42, 0.05);
}
</style>
