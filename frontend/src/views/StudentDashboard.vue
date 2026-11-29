<template>
  <div class="container my-3">
    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-info rounded px-3 mb-3">
      <a class="navbar-brand fw-bold" href="#">Placement Portal</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navContent">
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navContent">
        <input v-model="searchQuery" type="text" class="form-control mx-lg-auto my-2 my-lg-0 w-lg-50"
          placeholder="Search company or job title..." />
        <div class="d-flex gap-2 ms-auto">
          <button @click="refreshData" class="btn btn-light btn-sm" :disabled="isRefreshing">Refresh</button>
          <button class="btn btn-success btn-sm" @click="exportApplications">Export CSV</button>
          <button v-if="downloadFile" class="btn btn-success btn-sm" @click="downloadApplicationsCSV">Download
            CSV</button>
          <button @click="handleLogout" class="btn btn-outline-light btn-sm">Logout</button>
        </div>
      </div>
    </nav>

    <!-- Student Profile Card -->
    <div class="card mb-3 p-3">
      <div class="row align-items-center g-3">
        <div class="col-md-8">
          <h4 class="mb-1">{{ student.name || 'Loading Name...' }}</h4>
          <p class="text-muted small mb-2">{{ student.email || 'N/A' }}</p>
          <span class="badge mb-2" :class="student.resume_uploaded ? 'bg-success' : 'bg-warning text-dark'">
            {{ student.resume_uploaded ? 'Resume Uploaded' : 'Resume Not Uploaded' }}
          </span>
          <div class="d-flex gap-3 small text-secondary flex-wrap">
            <span><strong>Branch:</strong> {{ student.branch || 'N/A' }}</span>
            <span><strong>CGPA:</strong> {{ student.cgpa ?? 'N/A' }}</span>
            <span><strong>Contact:</strong> {{ student.contact || 'N/A' }}</span>
          </div>
        </div>
        <div class="col-md-4 d-flex flex-column gap-2">
          <button @click="openEditProfile" data-bs-toggle="modal" data-bs-target="#editProfileModal"
            class="btn btn-outline-primary btn-sm">
            Edit Profile
          </button>
          <button @click="triggerResumeUpload" class="btn btn-primary btn-sm">Upload Resume</button>
          <input type="file" ref="resumeInput" class="d-none" accept=".pdf" @change="handleFileUpload" />
        </div>
      </div>
    </div>

    <!-- Stats Row -->
    <div class="row g-2 text-center mb-3 text-white">
      <div class="col-6 col-md-3">
        <div class="bg-primary p-2 rounded">
          <small class="d-block text-uppercase">Total</small>
          <h4 class="mb-0">{{ stats.total || 0 }}</h4>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="bg-warning text-dark p-2 rounded">
          <small class="d-block text-uppercase">Pending</small>
          <h4 class="mb-0">{{ stats.pending || 0 }}</h4>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="bg-info p-2 rounded">
          <small class="d-block text-uppercase">Shortlisted</small>
          <h4 class="mb-0">{{ stats.shortlisted || 0 }}</h4>
        </div>
      </div>
      <div class="col-6 col-md-3">
        <div class="bg-success p-2 rounded">
          <small class="d-block text-uppercase">Selected</small>
          <h4 class="mb-0">{{ stats.selected || 0 }}</h4>
        </div>
      </div>
    </div>

    <!-- Companies Grid -->
    <section class="mb-4">
      <div class="d-flex justify-content-between align-items-center mb-2">
        <h5 class="mb-0">Available Companies</h5>
        <span class="badge bg-secondary">{{ filteredCompanies.length }} Active</span>
      </div>

      <div v-if="filteredCompanies.length === 0" class="alert alert-secondary text-center">
        No Companies found.
      </div>

      <div v-else class="row g-2">
        <div v-for="companyItem in filteredCompanies"
          :key="companyItem.company?.id || companyItem.company?.company_name" class="col-12 col-md-6 col-lg-4">
          <div class="card p-3 h-100 justify-content-between">
            <div>
              <div class="d-flex justify-content-between align-items-center mb-2">
                <div class="rounded-circle bg-light text-primary fw-bold p-2 text-center"
                  style="width:40px; height:40px;">
                  {{ companyItem.company?.company_name?.charAt(0) || 'C' }}
                </div>
                <span class="badge bg-light text-primary">{{ companyItem.drives?.length || 0 }} Active Drives</span>
              </div>
              <h6 class="fw-bold mb-1">{{ companyItem.company?.company_name }}</h6>
              <p class="small text-muted mb-2 text-truncate">
                <a v-if="companyItem.company?.website" :href="companyItem.company?.website" target="_blank">{{
                  companyItem.company?.website }}</a>
                <span v-else>No website URL</span>
              </p>
            </div>
            <button @click="openCompanyDrives(companyItem)" data-bs-toggle="modal" data-bs-target="#companyDrivesModal"
              class="btn btn-outline-primary btn-sm w-100 mt-2">
              View Openings
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- Applications Table -->
    <section class="mb-4">
      <h5 class="mb-2">My Applications</h5>
      <div v-if="filteredApplications.length === 0" class="alert alert-secondary text-center">
        No matching applications found.
      </div>
      <div v-else class="table-responsive">
        <table class="table table-hover align-middle border">
          <thead class="table-light">
            <tr>
              <th>#</th>
              <th>Company</th>
              <th>Job Title</th>
              <th>Applied Date</th>
              <th>Status</th>
              <th>Drive Status</th>
              <th class="text-end">Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(app, index) in filteredApplications" :key="app.id || index">
              <td>{{ index + 1 }}</td>
              <td><strong>{{ app.company?.company_name || 'N/A' }}</strong></td>
              <td>{{ app.drive?.title || 'N/A' }}</td>
              <td>{{ formatDate(app.application?.applied_date) }}</td>
              <td><span class="badge" :class="getStatusBadgeClass(app.application?.status)">{{ app.application?.status
                  || 'Unknown' }}</span></td>
              <td><span class="badge" :class="getStatusBadgeClass(app.drive?.drive_status)">{{ app.drive?.drive_status
                  || 'Unknown' }}</span></td>
              <td class="text-end">
                <button @click="selectedApp = app" class="btn btn-sm btn-outline-primary" data-bs-toggle="modal"
                  data-bs-target="#applicationDetailsModal">
                  View Details
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <CompanyDrivesModal :selectedCompany="selectedCompany" :student="student" :applications="applications"
      @apply="applyToDrive" @format-date="formatDate" />

    <EditProfileModal :editProfile="editProfile" @save="saveProfile" />

    <ApplicationDetailsModal :selectedApp="selectedApp" @format-date="formatDate" @is-stage-passed="isStagePassed" />
  </div>

</template>

<script setup>
import { useRouter } from "vue-router";
import { ref, computed, onMounted, reactive } from "vue";
import {
  getStudentDashboard,
  getStudentDrives,
  getStudentApplications,
  applyDrive,
  uploadResume,
  updateStudentProfile,
  exportCSV,
  checkExportStatus,
  downloadCSV,
} from "../services/student";

import CompanyDrivesModal from "../components/modals/studentDashboard/CompanyDrivesModal.vue";
import EditProfileModal from "../components/modals/studentDashboard/EditProfileModal.vue";
import ApplicationDetailsModal from "../components/modals/studentDashboard/ApplicationDetailsModal.vue";

// state variables
const student = ref({});
const stats = ref({});
const companies = ref([]);
const applications = ref([]);
const selectedCompany = ref(null);
const editProfile = reactive({
  name: "",
  branch: "",
  cgpa: null,
  age: null,
  contact: "",
});
const searchQuery = ref("");
const isRefreshing = ref(false);
const resumeInput = ref(null);
const selectedApp = ref(null);
const exporting = ref(false);
const downloadFile = ref("");

const router = useRouter();

// data fetching  
async function loadDashboard() {
  const [dashboard, drives, applicationResponse] = await Promise.all([
    getStudentDashboard(),
    getStudentDrives(),
    getStudentApplications(),
  ]);

  if (dashboard?.success) {
    student.value = dashboard.student || {};
    stats.value = dashboard.stats || {};
  }
  if (drives?.success) {
    companies.value = drives.companies || [];
  }
  if (applicationResponse?.success) {
    applications.value = applicationResponse.applications || [];
  }
}

// computed filtering
const filteredCompanies = computed(() => {
  if (!searchQuery.value.trim()) return companies.value;
  const q = searchQuery.value.toLowerCase();
  return companies.value.filter((item) => {
    const compName = item.company?.company_name?.toLowerCase() || "";
    const hasMatchingJobTitle = item.drives?.some((drive) =>
      drive.title?.toLowerCase().includes(q)
    );
    return compName.includes(q) || hasMatchingJobTitle;
  });
});

const filteredApplications = computed(() => {
  if (!searchQuery.value.trim()) return applications.value;
  const q = searchQuery.value.toLowerCase();
  return applications.value.filter((app) => {
    const compName = app.company?.company_name?.toLowerCase() || "";
    const jobTitle = app.drive?.title?.toLowerCase() || "";
    return compName.includes(q) || jobTitle.includes(q);
  });
});

// formatting
const formatDate = (dateStr) => {
  if (!dateStr) return "N/A";
  const d = new Date(dateStr);
  if (isNaN(d.getTime())) return "N/A";
  return d.toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
  });
};

const getStatusBadgeClass = (status) => {
  switch (status) {
    case "Applied":
      return "bg-primary";
    case "Shortlisted":
      return "bg-warning text-dark";
    case "Interview Scheduled":
      return "bg-info text-dark";
    case "Selected":
      return "bg-success";
    case "Rejected":
      return "bg-danger";
    case "Closed":
      return "bg-danger";
    case "Open":
      return "bg-success";
    default:
      return "bg-secondary";
  }
};

const isStagePassed = (currentStatus, stage) => {
  const stages = ["Applied", "Shortlisted", "Interview Scheduled", "Selected"];
  const currentIndex = stages.indexOf(currentStatus);
  const targetIndex = stages.indexOf(stage);
  if (currentIndex === -1 && currentStatus === "Rejected")
    return targetIndex <= 1;
  return currentIndex >= targetIndex;
};

// modal and drive action
function openCompanyDrives(company) {
  selectedCompany.value = company;
}

async function applyToDrive(drive) {
  const response = await applyDrive(drive.id);
  alert(response.message || "Application status updated.");
  if (response.success) await loadDashboard();
}

// csv export
async function exportApplications() {
  exporting.value = true;
  downloadFile.value = "";
  const response = await exportCSV();
  const taskId = response.task_id;
  const interval = setInterval(async () => {
    const status = await checkExportStatus(taskId);
    if (status.status === "SUCCESS") {
      clearInterval(interval);
      exporting.value = false;
      downloadFile.value = status.filename;
      alert("CSV Export Completed!");
    }
  }, 2000);
}

async function downloadApplicationsCSV() {
  const blob = await downloadCSV(downloadFile.value);
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = downloadFile.value;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.URL.revokeObjectURL(url);
}

// resume handling
const triggerResumeUpload = () => resumeInput.value?.click();

async function handleFileUpload(event) {
  const file = event.target.files[0];
  if (!file) return;
  const response = await uploadResume(file);
  alert(response.message || "Resume upload complete.");
  if (response.success) await loadDashboard();
  event.target.value = "";
}

// profile editing
function openEditProfile() {
  editProfile.name = student.value.name || "";
  editProfile.branch = student.value.branch || "";
  editProfile.cgpa = student.value.cgpa || null;
  editProfile.age = student.value.age || null;
  editProfile.contact = student.value.contact || "";
}

async function saveProfile() {
  const response = await updateStudentProfile({ ...editProfile });
  if (response.success) await loadDashboard();
  alert(response.message || "Profile updated.");
}

// global action and authentication
const refreshData = async () => {
  isRefreshing.value = true;
  try {
    await loadDashboard();
  } finally {
    isRefreshing.value = false;
  }
};

const handleLogout = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("role");
  localStorage.removeItem("user_id");
  router.push("/login");
};

//lifecycle hoook
onMounted(() => loadDashboard());
</script>