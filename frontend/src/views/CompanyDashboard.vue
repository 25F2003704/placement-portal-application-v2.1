<template>
  <div class="min-vh-100 pb-5">
    <!-- NAVBAR -->
    <nav class="navbar portal-navbar navbar-dark px-3 px-md-4 py-2 mb-4">
      <span class="navbar-brand fw-bold mb-0">Placement Portal <span class="badge bg-primary bg-opacity-25 text-info ms-1">Company</span></span>
      <div class="d-flex gap-2 ms-auto flex-wrap">
        <button class="btn btn-primary btn-sm px-3" data-bs-toggle="modal" data-bs-target="#createDriveModal">Create Drive</button>
        <button class="btn btn-outline-light btn-sm" data-bs-toggle="modal" data-bs-target="#applicantModal" @click="resetApplicantFilter">View Applicants</button>
        <button class="btn btn-outline-light btn-sm" @click="loadDashboard">Refresh</button>
        <button class="btn btn-outline-danger btn-sm" @click="handleLogout">Logout</button>
      </div>
    </nav>

    <div class="container-xl px-3 px-md-4">
      <!-- Top Profile & Header -->
      <div class="portal-card p-4 mb-4">
        <div class="d-flex justify-content-between align-items-start flex-wrap gap-3 mb-4">
          <div>
            <span class="stat-label">Recruiter Workspace</span>
            <h4 class="fw-bold mb-2">{{ company.company_name || 'Company Name' }}</h4>
            <div class="d-flex flex-wrap gap-3 text-muted small">
              <span>
                <strong>Website:</strong>
                <a v-if="company.website" :href="company.website" target="_blank" class="text-decoration-none ms-1">{{ company.website }}</a>
                <span v-else class="ms-1">N/A</span>
              </span>
              <span><strong>HR Contact:</strong> {{ company.hr_name || 'N/A' }}</span>
              <span v-if="company.industry"><strong>Industry:</strong> {{ company.industry }}</span>
            </div>
          </div>
        </div>

        <!-- Key Metrics -->
        <div class="row g-3 pt-3 border-top">
          <div class="col-12 col-md-4">
            <div class="stat-card border-start border-primary border-4">
              <span class="stat-label">Total Drives</span>
              <h4 class="stat-value text-primary">{{ drives.length }}</h4>
            </div>
          </div>
          <div class="col-12 col-md-4">
            <div class="stat-card border-start border-success border-4">
              <span class="stat-label">Total Applicants</span>
              <h4 class="stat-value text-success">{{ applicants.length }}</h4>
            </div>
          </div>
          <div class="col-12 col-md-4">
            <div class="stat-card border-start border-warning border-4">
              <span class="stat-label">Pending Applications</span>
              <h4 class="stat-value text-warning">{{ stats.pending_applications || 0 }}</h4>
            </div>
          </div>
        </div>
      </div>

      <!-- Placement Drives Header -->
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h5 class="section-title mb-0">Placement Drives</h5>
        <span class="badge bg-light text-secondary border portal-badge">{{ drives.length }} Drives</span>
      </div>

      <!-- Empty State -->
      <div v-if="drives.length === 0" class="portal-card text-center p-5">
        <h6 class="fw-bold mb-2">No placement drives created yet.</h6>
        <p class="text-muted small mb-3">Post new job requirements to start receiving applications.</p>
        <button class="btn btn-primary btn-sm px-4" data-bs-toggle="modal"
          data-bs-target="#createDriveModal">Create Your First Drive</button>
      </div>

      <!-- Drives List Grid -->
      <div v-else class="row g-3">
        <div v-for="drive in drives" :key="drive.id" class="col-12 col-md-6 col-lg-4">
          <div class="portal-card portal-hover-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between">
            <div>
              <!-- Card Title & Status Badges -->
              <div class="d-flex justify-content-between align-items-start gap-2 mb-2">
                <h6 class="fw-bold mb-0">{{ drive.title }}</h6>
                <div class="d-flex gap-1 flex-wrap justify-content-end">
                  <span class="badge portal-badge" :class="{
                    'bg-warning text-dark': drive.status === 'Pending', 'bg-success': drive.status === 'Approved',
                    'bg-danger': drive.status === 'Rejected'
                  }">{{ drive.status }}</span>
                  <span v-if="drive.status === 'Approved'" class="badge portal-badge"
                    :class="drive.drive_status === 'Open' ? 'bg-primary' : 'bg-secondary'">
                    {{ drive.drive_status }}</span>
                </div>
              </div>

              <p class="text-muted small mb-3 text-truncate">{{ drive.description }}</p>

              <!-- Drive Info List -->
              <ul class="list-unstyled mb-3 small border-top pt-3 text-secondary d-flex flex-column gap-1">
                <li><strong>Package:</strong> {{ drive.package }} LPA</li>
                <li><strong>Location:</strong> {{ drive.location }}</li>
                <li><strong>Eligible CGPA:</strong> {{ drive.eligible_cgpa }}</li>
                <li><strong>Deadline:</strong> <span class="text-danger fw-medium">{{ drive.application_deadline }}</span></li>
              </ul>
            </div>

            <!-- Conditional Actions Section -->
            <div class="pt-3 border-top mt-auto">
              <!-- Pending Approval -->
              <div v-if="drive.status === 'Pending'">
                <div class="alert alert-warning text-center py-1 mb-2 small">Waiting for Admin Approval</div>
                <div class="d-flex gap-2">
                  <button class="btn btn-sm btn-outline-primary w-100" data-bs-toggle="modal"
                    data-bs-target="#createDriveModal" @click="openEditDrive(drive)">
                    Edit Drive
                  </button>
                </div>
              </div>

              <!-- State 2: Rejected -->
              <div v-else-if="drive.status === 'Rejected'" class="alert alert-danger text-center py-1 mb-0 small">Rejected
                by Admin</div>

              <!-- State 3: Approved & Open -->
              <div v-else-if="drive.status === 'Approved' && drive.drive_status === 'Open'">
                <div class="text-muted small mb-2 text-center"><strong>{{ drive.applicant_count || 0 }}</strong>
                  Applicants</div>
                <div class="d-flex gap-2">
                  <button class="btn btn-sm btn-success w-50" data-bs-toggle="modal" data-bs-target="#applicantModal"
                    @click="filterApplicantsByDrive(drive.id)">Applicants</button>
                  <button class="btn btn-sm btn-outline-danger w-50" @click="closeDriveHandler(drive)">
                    Close
                  </button>
                </div>
              </div>

              <!-- State 4: approved Closed -->
              <div v-else-if="drive.status === 'Approved' && drive.drive_status === 'Closed'"
                class="alert alert-secondary text-center py-1 mb-0 small">Drive Closed
              </div>
              
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Modals -->
    <ApplicantListModal :selectedDriveId="selectedDriveId" :filteredApplicants="filteredApplicants"
      @viewApplicant="openApplicantDetails" />

    <createDriveModal :driveForm="driveForm" :editingDriveId="editingDriveId" @save="saveDrive" />

    <StudentDetailsModal :selectedApplicant="selectedApplicant" :interviewForm="interviewForm"
      :applicantStatus="applicantStatus" @resume="openResume" @shortlist="shortlistApplicant" @reject="rejectApplicant"
      @schedule="scheduleApplicantInterview" @select="selectApplicant" />
  </div>
</template>

<script setup>
import StudentDetailsModal from "../components/modals/companyDashboard/StudentDetailsModal.vue"
import createDriveModal from "../components/modals/companyDashboard/CreateDriveModal.vue"
import ApplicantListModal from "../components/modals/companyDashboard/ViewApplicantsModal.vue"


import { ref, onMounted, reactive, computed } from "vue"
import { useRouter } from "vue-router"
import { logout } from "../services/logout"
import {
  getCompanyDashboard, createDrive, getCompanyDrives, getApplicants,
  updateApplicationStatus, viewResume, scheduleInterview, closeDrive, editDrive
} from "../services/company"

const company = ref({})
const stats = ref({})
const drives = ref([])
const applicants = ref([])
const selectedApplicant = ref(null)
const selectedDriveId = ref(null)
const editingDriveId = ref(null)

const interviewForm = reactive({
  interview_date: "",
  interview_time: "",
  interview_type: "Offline",
  interview_location: "",
  meet_link: ""
})

const driveForm = reactive({
  title: "",
  description: "",
  package: "",
  location: "",
  eligible_branch: "",
  eligible_cgpa: "",
  eligible_age: "",
  application_deadline: ""
})

const closeModalBtn = ref(null)

async function loadDashboard() {
  const [dashboard, driveResponse, applicantResponse] = await Promise.all([
    getCompanyDashboard(),
    getCompanyDrives(),
    getApplicants()
  ])

  if (dashboard.success) {
    company.value = dashboard.company
    stats.value = dashboard.stats
  }

  if (driveResponse.success) {
    drives.value = driveResponse.drives
  }

  if (applicantResponse.success) {
    applicants.value = applicantResponse.applicants
  }
}

function openApplicantDetails(applicant) {
  selectedApplicant.value = applicant
}

function filterApplicantsByDrive(driveId) {
  selectedDriveId.value = driveId
}

function resetApplicantFilter() {
  selectedDriveId.value = null
}

const filteredApplicants = computed(() => {
  if (!selectedDriveId.value) {
    return applicants.value
  }
  return applicants.value.filter(
    applicant => applicant.drive_id === selectedDriveId.value || applicant.drive?.id === selectedDriveId.value
  )
})

async function shortlistApplicant() {
  const response = await updateApplicationStatus(
    selectedApplicant.value.application_id,
    "Shortlisted"
  )
  alert(response.message)
  if (response.success) {
    await loadDashboard()
    selectedApplicant.value.status = "Shortlisted"
  }
}

async function rejectApplicant() {
  const response = await updateApplicationStatus(
    selectedApplicant.value.application_id,
    "Rejected"
  )
  alert(response.message)
  if (response.success) {
    await loadDashboard()
    selectedApplicant.value.status = "Rejected"
  }
}

async function selectApplicant() {
  const response = await updateApplicationStatus(
    selectedApplicant.value.application_id,
    "Selected"
  )
  alert(response.message)
  if (response.success) {
    await loadDashboard()
    selectedApplicant.value.status = "Selected"
  }
}

async function scheduleApplicantInterview() {
  const response = await scheduleInterview(
    selectedApplicant.value.application_id,
    interviewForm
  )
  alert(response.message)
  if (response.success) {
    await loadDashboard()
    selectedApplicant.value.status = "Interview Scheduled"
  }
}

function openResume() {
  if (selectedApplicant.value?.student_id) {
    viewResume(selectedApplicant.value.student_id)
  }
}

const applicantStatus = computed(() => {
  return selectedApplicant.value?.status
})

async function saveDrive() {
  let response

  if (editingDriveId.value) {

    response = await editDrive(
      editingDriveId.value,
      driveForm
    )

  }

  else {
    response = await createDrive(driveForm)
  }

  alert(response.message)
  if (response.success) {
    editingDriveId.value = null
    Object.assign(driveForm, {

      title: "",
      description: "",
      package: "",
      location: "",
      eligible_branch: "",
      eligible_cgpa: "",
      eligible_age: "",
      application_deadline: ""

    })
    closeModalBtn.value?.click()

    await loadDashboard()

  }

}

async function closeDriveHandler(drive) {

  if (!confirm("Are you sure you want to close this drive?")) {

    return
  }
  const response = await closeDrive(drive.id)
  alert(response.message)
  if (response.success) {
    await loadDashboard()
  }

}

function openEditDrive(drive) {
  editingDriveId.value = drive.id
  Object.assign(driveForm, {
    title: drive.title,
    description: drive.description,
    package: drive.package,
    location: drive.location,
    eligible_branch: drive.eligible_branch,
    eligible_cgpa: drive.eligible_cgpa,
    eligible_age: drive.eligible_age,
    application_deadline: drive.application_deadline
  })

}

const router = useRouter()
function handleLogout() {
  logout(router)
}

onMounted(() => {
  loadDashboard()
})
</script>