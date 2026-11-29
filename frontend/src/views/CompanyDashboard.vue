<template>
  <div class="container my-3">
    <!-- Top Profile & Header -->
    <div class="card p-3 mb-3">
      <div class="d-flex justify-content-between align-items-center flex-wrap gap-2 mb-3">
        <div>
          <h4 class="mb-1">{{ company.company_name || 'Company Name' }}</h4>
          <span class="text-muted small me-3">
            <strong>Website:</strong>
            <a :href="company.website" target="_blank">{{ company.website || 'www.company.com' }}</a>
          </span>
          <span class="text-muted small"><strong>HR:</strong> {{ company.hr_name || 'N/A' }}</span>
        </div>

        <!-- Quick Actions -->
        <div class="d-flex gap-1 flex-wrap">
          <button class="btn btn-primary btn-sm" data-bs-toggle="modal" data-bs-target="#createDriveModal">Create
            Drive
          </button>
          <button class="btn btn-outline-primary btn-sm" data-bs-toggle="modal" data-bs-target="#applicantModal"
            @click="resetApplicantFilter">View All Applicants
          </button>
          <button class="btn btn-light border btn-sm" @click="loadDashboard">Refresh</button>
          <button class="btn btn-outline-danger btn-sm" @click="handleLogout">Logout</button>
        </div>
      </div>

      <!-- Key Metrics -->
      <div class="row text-center g-2 pt-2 border-top">
        <div class="col-12 col-md-4">
          <div class="p-2 border rounded bg-light">
            <small class="text-muted d-block">Total Drives</small>
            <h4 class="mb-0 text-primary">{{ drives.length }}</h4>
          </div>
        </div>
        <div class="col-12 col-md-4">
          <div class="p-2 border rounded bg-light">
            <small class="text-muted d-block">Total Applicants</small>
            <h4 class="mb-0 text-success">{{ applicants.length }}</h4>
          </div>
        </div>
        <div class="col-12 col-md-4">
          <div class="p-2 border rounded bg-light">
            <small class="text-muted d-block">Pending Applications</small>
            <h4 class="mb-0 text-warning">{{ stats.pending_applications || 0 }}</h4>
          </div>
        </div>
      </div>
    </div>

    <!-- Placement Drives Header -->
    <div class="d-flex justify-content-between align-items-center mb-2">
      <h5 class="mb-0">Active Placement Drives</h5>
      <span class="badge bg-secondary">{{ drives.length }} Drives</span>
    </div>

    <!-- Empty State -->
    <div v-if="drives.length === 0" class="card text-center p-4">
      <h6>No placement drives created yet.</h6>
      <p class="text-muted small">Post new job requirements to start receiving applications.</p>
      <button class="btn btn-primary btn-sm col-12 col-md-4 mx-auto" data-bs-toggle="modal"
        data-bs-target="#createDriveModal">Create Your First Drive</button>
    </div>

    <!-- Drives List Grid -->
    <div v-else class="row g-2">
      <div v-for="drive in drives" :key="drive.id" class="col-12 col-md-6 col-lg-4">
        <div class="card p-3 h-100 d-flex flex-column justify-content-between">
          <div>
            <!-- Card Title & Status Badges -->
            <div class="d-flex justify-content-between align-items-start gap-1 mb-2">
              <h6 class="fw-bold mb-0">{{ drive.title }}</h6>
              <div class="d-flex gap-1 flex-wrap">
                <span class="badge" :class="{
                  'bg-warning text-dark': drive.status === 'Pending', 'bg-success': drive.status === 'Approved',
                  'bg-danger': drive.status === 'Rejected'
                }">{{
                  drive.status }}</span>
                <span v-if="drive.status === 'Approved'" class="badge"
                  :class="drive.drive_status === 'Open' ? 'bg-primary' : 'bg-secondary'">
                  {{ drive.drive_status }}</span>
              </div>
            </div>

            <p class="text-muted small mb-2 text-truncate">{{ drive.description }}</p>

            <!-- Drive Info List -->
            <ul class="list-unstyled mb-2 small border-top pt-2 text-secondary">
              <li><strong>Package:</strong> {{ drive.package }} LPA</li>
              <li><strong>Location:</strong> {{ drive.location }}</li>
              <li><strong>Eligible CGPA:</strong> {{ drive.eligible_cgpa }}</li>
              <li><strong>Deadline:</strong> <span class="text-danger">{{ drive.application_deadline }}</span></li>
            </ul>
          </div>

          <!-- Conditional Actions Section -->
          <div class="pt-2 border-top mt-auto">
            <!-- Pending Approval -->
            <div v-if="drive.status === 'Pending'">
              <div class="alert alert-warning text-center py-1 mb-2 small">Waiting for Admin Approval</div>
              <div class="d-flex gap-2">
                <button class="btn btn-sm btn-outline-primary w-50" data-bs-toggle="modal"
                  data-bs-target="#createDriveModal" @click="openEditDrive(drive)">
                  Edit
                </button>
                
              </div>
            </div>

            <!-- State 2: Rejected -->
            <div v-else-if="drive.status === 'Rejected'" class="alert alert-danger text-center py-1 mb-0 small">Rejected
              by Admin</div>

            <!-- State 3: Approved & Open -->
            <div v-else-if="drive.status === 'Approved' && drive.drive_status === 'Open'">
              <div class="text-muted small mb-1 text-center"><strong>{{ drive.applicant_count || 0 }}</strong>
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