<template>
  <div class="min-vh-100 pb-5">
    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg portal-navbar navbar-dark px-3 px-md-4 py-2 mb-4">
      <a class="navbar-brand fw-bold" href="#">Placement Portal <span class="badge bg-primary bg-opacity-25 text-info ms-1">Student</span></a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navContent">
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse gap-2" id="navContent">
        <input v-model="searchQuery" type="text" class="form-control form-control-sm portal-search mx-lg-auto my-2 my-lg-0 w-lg-50"
          placeholder="Search company or job title..." />
        <div class="d-flex gap-2 ms-auto flex-wrap">
          <button @click="refreshData" class="btn btn-outline-light btn-sm" :disabled="isRefreshing">
            {{ isRefreshing ? 'Refreshing...' : 'Refresh' }}
          </button>
          <button class="btn btn-success btn-sm" @click="exportApplications" :disabled="exporting">
            {{ exporting ? 'Exporting...' : 'Export CSV' }}
          </button>
          <button v-if="downloadFile" class="btn btn-info text-dark fw-semibold btn-sm" @click="downloadApplicationsCSV">Download CSV</button>
          <button @click="handleLogout" class="btn btn-outline-danger btn-sm">Logout</button>
        </div>
      </div>
    </nav>

    <div class="container-xl px-3 px-md-4">
      <!-- Student Profile Card -->
      <div class="portal-card mb-4 p-4">
        <div class="row align-items-center g-3">
          <div class="col-md-8">
            <span class="stat-label">Student Profile</span>
            <h4 class="fw-bold mb-1">{{ student.name || 'Loading Name...' }}</h4>
            <p class="text-muted small mb-2">{{ student.email || 'N/A' }}</p>
            <span class="badge portal-badge mb-3" :class="student.resume_uploaded ? 'bg-success' : 'bg-warning text-dark'">
              {{ student.resume_uploaded ? 'Resume Uploaded' : 'Resume Not Uploaded' }}
            </span>
            <div class="d-flex gap-4 small text-secondary flex-wrap">
              <span><strong>Branch:</strong> {{ student.branch || 'N/A' }}</span>
              <span><strong>CGPA:</strong> {{ student.cgpa ?? 'N/A' }}</span>
              <span><strong>Contact:</strong> {{ student.contact || 'N/A' }}</span>
            </div>
          </div>
          <div class="col-md-4 d-flex flex-column gap-2">
            <button @click="openEditProfile" data-bs-toggle="modal" data-bs-target="#editProfileModal"
              class="btn btn-outline-primary btn-sm py-2">
              Edit Profile
            </button>
            <button @click="triggerResumeUpload" class="btn btn-primary btn-sm py-2">Upload Resume (PDF)</button>
            <input type="file" ref="resumeInput" class="d-none" accept=".pdf" @change="handleFileUpload" />
          </div>
        </div>
      </div>

      <!-- Stats Row -->
      <div class="row g-3 mb-4">
        <div class="col-6 col-md-3">
          <div class="stat-card border-start border-primary border-4">
            <span class="stat-label">Total Applied</span>
            <h4 class="stat-value text-primary">{{ stats.total || 0 }}</h4>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="stat-card border-start border-warning border-4">
            <span class="stat-label">Pending</span>
            <h4 class="stat-value text-warning">{{ stats.pending || 0 }}</h4>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="stat-card border-start border-info border-4">
            <span class="stat-label">Shortlisted</span>
            <h4 class="stat-value text-info">{{ stats.shortlisted || 0 }}</h4>
          </div>
        </div>
        <div class="col-6 col-md-3">
          <div class="stat-card border-start border-success border-4">
            <span class="stat-label">Selected</span>
            <h4 class="stat-value text-success">{{ stats.selected || 0 }}</h4>
          </div>
        </div>
      </div>

      <!-- Companies Grid -->
      <section class="mb-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h5 class="section-title mb-0">Available Companies</h5>
          <span class="badge bg-light text-secondary border portal-badge">{{ filteredCompanies.length }} Active</span>
        </div>

        <div v-if="filteredCompanies.length === 0" class="portal-card p-4 text-center text-muted">
          No matching companies found.
        </div>

        <div v-else class="row g-3">
          <div v-for="companyItem in filteredCompanies"
            :key="companyItem.company?.id || companyItem.company?.company_name" class="col-12 col-md-6 col-lg-4">
            <div class="portal-card portal-hover-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between">
              <div>
                <div class="d-flex justify-content-between align-items-center mb-3">
                  <div class="rounded-circle bg-primary bg-opacity-10 text-primary fw-bold d-flex align-items-center justify-content-center"
                    style="width:42px; height:42px;">
                    {{ companyItem.company?.company_name?.charAt(0) || 'C' }}
                  </div>
                  <span class="badge portal-badge bg-light text-primary border">{{ companyItem.drives?.length || 0 }} Active Drives</span>
                </div>
                <h6 class="fw-bold mb-1">{{ companyItem.company?.company_name }}</h6>
                <p class="small text-muted mb-3 text-truncate">
                  <a v-if="companyItem.company?.website" :href="companyItem.company?.website" target="_blank" class="text-decoration-none">{{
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
        <div class="portal-card p-3 p-md-4">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h5 class="section-title mb-0">My Applications</h5>
            <span class="badge bg-light text-secondary border portal-badge">{{ filteredApplications.length }} Total</span>
          </div>
          <div v-if="filteredApplications.length === 0" class="text-center text-muted py-4">
            No matching applications found.
          </div>
          <div v-else class="table-responsive">
            <table class="table portal-table table-hover align-middle">
              <thead>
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
                  <td class="text-muted">{{ index + 1 }}</td>
                  <td><strong>{{ app.company?.company_name || 'N/A' }}</strong></td>
                  <td>{{ app.drive?.title || 'N/A' }}</td>
                  <td class="text-muted">{{ formatDate(app.application?.applied_date) }}</td>
                  <td><span class="badge portal-badge" :class="getStatusBadgeClass(app.application?.status)">{{ app.application?.status
                      || 'Unknown' }}</span></td>
                  <td><span class="badge portal-badge" :class="getStatusBadgeClass(app.drive?.drive_status)">{{ app.drive?.drive_status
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
        </div>
      </section>
    </div>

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
  try {
    const response = await exportCSV();
    if (!response?.success || !response?.task_id) {
      exporting.value = false;
      alert(response?.message || "Failed to start CSV export.");
      return;
    }
    const taskId = response.task_id;
    const interval = setInterval(async () => {
      try {
        const status = await checkExportStatus(taskId);
        if (status.status === "SUCCESS") {
          clearInterval(interval);
          exporting.value = false;
          downloadFile.value = status.filename;
          alert("CSV Export Completed!");
        } else if (status.status === "FAILURE") {
          clearInterval(interval);
          exporting.value = false;
          alert("CSV Export Failed.");
        }
      } catch {
        clearInterval(interval);
        exporting.value = false;
        alert("Error checking CSV export status.");
      }
    }, 2000);
  } catch {
    exporting.value = false;
    alert("Failed to start CSV export.");
  }
}

async function downloadApplicationsCSV() {
  try {
    const blob = await downloadCSV(downloadFile.value);
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = downloadFile.value;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(url);
  } catch {
    alert("Failed to download CSV file.");
  }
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