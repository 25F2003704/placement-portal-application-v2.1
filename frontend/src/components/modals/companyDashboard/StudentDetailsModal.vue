<!-- Student Details Modal -->
 <template>
    <div class="modal fade" id="studentDetailsModal" tabindex="-1" aria-hidden="true">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header bg-primary text-white">
            <h5 class="modal-title">Candidate Profile & Evaluation</h5>
            <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body" v-if="selectedApplicant">
            
            <!-- Student & Application Cards -->
            <div class="row g-3 mb-3">
              <!-- Student Info -->
              <div class="col-md-6">
                <div class="card p-3 h-100">
                  <h6>Student Information</h6>
                  <hr />
                  <p class="mb-1"><strong>Full Name:</strong> {{ selectedApplicant.student_name }}</p>
                  <p class="mb-1"><strong>Email:</strong> {{ selectedApplicant.email || 'N/A' }}</p>
                  <p class="mb-1"><strong>Phone:</strong> {{ selectedApplicant.phone || 'N/A' }}</p>
                  <p class="mb-1"><strong>Age:</strong> {{ selectedApplicant.age || 'N/A' }}</p>
                  <p class="mb-1"><strong>Branch:</strong> {{ selectedApplicant.branch }}</p>
                  <p class="mb-0"><strong>CGPA:</strong> {{ selectedApplicant.cgpa }}</p>
                </div>
            </div>

              <!-- Application Details -->
              <div class="col-md-6">
                <div class="card p-3 h-100">
                  <h6>Application Details</h6>
                  <hr />
                  <p class="mb-1"><strong>Drive Title:</strong> {{ selectedApplicant.drive_title }}</p>
                  <p class="mb-1"><strong>Applied Date:</strong> {{ selectedApplicant.applied_date || 'N/A' }}</p>
                  <p class="mb-0">
                    <strong>Status:</strong>
                    <span class="badge" :class="{
                      'bg-warning text-dark': selectedApplicant.status === 'Applied',
                      'bg-info text-dark': selectedApplicant.status === 'Shortlisted',
                      'bg-primary': selectedApplicant.status === 'Interview Scheduled',
                      'bg-success': selectedApplicant.status === 'Selected',
                      'bg-danger': selectedApplicant.status === 'Rejected'
                    }">
                      {{ selectedApplicant.status }}
                    </span>
                  </p>
                </div>
              </div>
            </div>

            <!-- Resume Action Box -->
            <div class="card p-3 mb-3 text-center">
              <div class="d-flex justify-content-between align-items-center">
                <span><strong>Resume:</strong> To see resume click on View Resume PDF</span>
                <button class="btn btn-outline-primary" :disabled="!selectedApplicant.resume" @click="emit('resume')">
                  View Resume PDF
                </button>
              </div>
            </div>

            <!-- Workflow Actions -->
            <div class="border-top pt-3">
              <h6>Workflow Actions</h6>

              <!-- Status: Applied -->
              <div v-if="applicantStatus === 'Applied'" class="d-flex gap-2">
                <button class="btn btn-warning text-dark" @click="emit('shortlist')">
                  Shortlist
                </button>
                <button class="btn btn-danger" @click="emit('reject')">
                  Reject
                </button>
              </div>

              <!-- Status: Shortlisted -->
              <div v-else-if="applicantStatus === 'Shortlisted'" class="card p-3">
                <h6 class="text-primary">Schedule Interview</h6>
                <form @submit.prevent="emit('schedule')">
                  <div class="row g-3 mb-3">
                    <div class="col-md-6">
                      <label class="form-label">Interview Date</label>
                      <input type="date" class="form-control" v-model="interviewForm.interview_date" required />
                    </div>
                    <div class="col-md-6">
                      <label class="form-label">Interview Time</label>
                      <input type="time" class="form-control" v-model="interviewForm.interview_time" required />
                    </div>
                  </div>

                  <div class="mb-3">
                    <label class="form-label d-block">Interview Type</label>
                    <div class="form-check form-check-inline">
                      <input class="form-check-input" type="radio" value="Offline" id="offlineType" v-model="interviewForm.interview_type" />
                      <label class="form-check-label" for="offlineType">Offline</label>
                    </div>
                    <div class="form-check form-check-inline">
                      <input class="form-check-input" type="radio" value="Online" id="onlineType" v-model="interviewForm.interview_type" />
                      <label class="form-check-label" for="onlineType">Online</label>
                    </div>
                  </div>

                  <div v-if="interviewForm.interview_type === 'Offline'" class="mb-3">
                    <label class="form-label">Interview Location</label>
                    <input type="text" class="form-control" placeholder="e.g. Office Campus, Building 4" v-model="interviewForm.interview_location" required />
                  </div>

                  <div v-if="interviewForm.interview_type === 'Online'" class="mb-3">
                    <label class="form-label">Google Meet Link</label>
                    <input type="url" class="form-control" placeholder="https://meet.google.com/xyz-abc-def" v-model="interviewForm.meet_link" required />
                  </div>

                  <button type="submit" class="btn btn-primary w-100">
                    Schedule Interview
                  </button>
                </form>
              </div>

              <!-- Status: Interview Scheduled -->
              <div v-else-if="applicantStatus === 'Interview Scheduled'">
                <div class="alert alert-info">
                  <h6>Interview Scheduled Details:</h6>
                  <p class="mb-1"><strong>Date:</strong> {{ selectedApplicant.interview_date || interviewForm.interview_date }}</p>
                  <p class="mb-1"><strong>Time:</strong> {{ selectedApplicant.interview_time || interviewForm.interview_time }}</p>
                  <p class="mb-0" v-if="selectedApplicant.interview_location || interviewForm.interview_location">
                    <strong>Location:</strong> {{ selectedApplicant.interview_location || interviewForm.interview_location }}
                  </p>
                  <p class="mb-0" v-if="selectedApplicant.meet_link || interviewForm.meet_link">
                    <strong>Meet Link:</strong> <a :href="selectedApplicant.meet_link || interviewForm.meet_link" target="_blank">{{ selectedApplicant.meet_link || interviewForm.meet_link }}</a>
                  </p>
                </div>
                <div class="d-flex gap-2">
                  <button class="btn btn-success" @click="emit('select')">
                    Select
                  </button>
                  <button class="btn btn-danger" @click="emit('reject')">
                    Reject
                  </button>
                </div>
              </div>

              <!-- Status: Selected -->
              <div v-else-if="applicantStatus === 'Selected'" class="alert alert-success text-center">
                <h5 class="mb-0">Student Selected</h5>
              </div>

              <!-- Status: Rejected -->
              <div v-else-if="applicantStatus === 'Rejected'" class="alert alert-danger text-center">
                <h5 class="mb-0">Student Rejected</h5>
              </div>
            </div>

          </div>
        </div>
      </div>
    </div>
</template>


<script setup>

const {
    selectedApplicant,
    interviewForm,
    applicantStatus
} = defineProps({

    selectedApplicant: Object,
    interviewForm: Object,
    applicantStatus: String

})

const emit = defineEmits([

    "resume",

    "shortlist",

    "reject",

    "schedule",

    "select"

])

</script>