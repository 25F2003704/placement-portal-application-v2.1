<template>
  <DashboardShell
    role-label="Student"
    :page-title="currentPageTitle"
    :nav-items="navItems"
    :active-nav="activeSection"
    :user-name="student.name || 'Student'"
    :user-subtitle="student.branch ? `${student.branch} · CGPA ${student.cgpa ?? '-'}` : student.email"
    :searchable="true"
    v-model:search-value="searchQuery"
    :search-groups="searchGroups"
    search-placeholder="Search companies, drives, applications..."
    @select-search-item="handleSearchSelect"
    @update:active-nav="switchSection"
    @logout="handleLogout"
  >
    <template #topbar-actions>
      <button @click="refreshData" class="btn btn-outline-ink btn-sm text-nowrap" :disabled="isRefreshing">
        <RefreshCw :size="14" :class="{ 'spin-icon': isRefreshing }" />
        <span>{{ isRefreshing ? "Refreshing..." : "Refresh" }}</span>
      </button>
      <button class="btn btn-primary btn-sm text-nowrap" @click="exportApplications" :disabled="exporting">
        <FileSpreadsheet :size="14" />
        <span>{{ exporting ? "Exporting..." : "Export CSV" }}</span>
      </button>
      <button v-if="downloadFile" class="btn btn-success btn-sm fw-semibold text-nowrap" @click="downloadApplicationsCSV">
        <Download :size="14" />
        <span>Download CSV</span>
      </button>
    </template>

    <input type="file" ref="resumeInput" class="d-none" accept=".pdf" @change="handleFileUpload" />

    <Transition name="gooey-tab" mode="out-in">
      <!-- OVERVIEW: Finexy + DigiAssetTrack + Jobie Bento -->
      <div v-if="activeSection === 'overview'" key="overview">
        <!-- Greeting Header -->
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4 stagger-item" style="--stagger-i: 0;">
          <div class="min-w-0">
            <h3 class="bento-greeting-title mb-1">{{ greetingPrefix }}, {{ student.name || "Student" }}</h3>
            <p class="bento-greeting-sub mb-0">
              {{ student.branch || "Branch N/A" }} · CGPA {{ student.cgpa ?? "N/A" }} ·
              <span :class="student.resume_uploaded ? 'text-success' : 'text-warning'">
                {{ student.resume_uploaded ? "Resume Ready" : "Resume Missing" }}
              </span>
            </p>
          </div>
          <div class="d-flex flex-wrap align-items-center gap-2 flex-shrink-0">
            <button @click="openEditProfile($event)" class="btn btn-outline-ink btn-sm px-3 py-2 text-nowrap">
              <Pencil :size="14" />
              <span>Edit Profile</span>
            </button>
            <button @click="triggerResumeUpload" class="btn btn-primary btn-sm px-3 py-2 text-nowrap">
              <Upload :size="14" />
              <span>{{ student.resume_uploaded ? "Update Resume" : "Upload Resume" }}</span>
            </button>
          </div>
        </div>

        <!-- Bento Row 1: Segmented Application Hub (Left) + 2x2 Asymmetric KPI Bento (Right) -->
        <div class="row g-4 mb-4 align-items-stretch">
          <div class="col-12 col-lg-7 stagger-item" style="--stagger-i: 1;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between gap-3">
              <div class="d-flex flex-wrap align-items-start justify-content-between gap-2">
                <div>
                  <span class="stat-label mb-1">Application Progress</span>
                  <div class="d-flex align-items-baseline gap-2">
                    <span class="bento-big-stat">{{ stats.total || 0 }}</span>
                    <span class="small text-muted">total submissions</span>
                  </div>
                </div>
                <span
                  class="badge portal-badge"
                  :class="student.resume_uploaded ? 'resume-ok-hero' : 'resume-missing-hero'"
                >
                  <FileCheck2 v-if="student.resume_uploaded" :size="12" />
                  <AlertCircle v-else :size="12" />
                  <span>{{ student.resume_uploaded ? "PDF Verified" : "Upload PDF" }}</span>
                </span>
              </div>

              <div class="bento-subtile-grid">
                <div
                  v-for="stage in studentStageBreakdown"
                  :key="stage.label"
                  class="bento-subtile"
                  role="button"
                  tabindex="0"
                  @click="switchSection('applications')"
                  @keydown.enter="switchSection('applications')"
                >
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ stage.count }}</span>
                    <span class="bento-dot" :style="{ backgroundColor: stage.color }"></span>
                  </div>
                  <div class="bento-subtile-label">{{ stage.label }}</div>
                </div>
              </div>

              <div>
                <div class="bento-multiseg-bar">
                  <div
                    v-for="stage in studentStageBreakdown"
                    :key="`bar-${stage.label}`"
                    class="bento-multiseg-fill"
                    :style="{ width: `${stage.pct}%`, backgroundColor: stage.color }"
                  ></div>
                </div>
              </div>
            </div>
          </div>

          <div class="col-12 col-lg-5">
            <div class="row g-3 h-100">
              <div class="col-6 stagger-item" style="--stagger-i: 2;">
                <StatCard class="kpi-coral-hero" label="Active Companies" :value="companies.length" :icon="Building2" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 3;">
                <StatCard label="Pending" :value="stats.pending || 0" :icon="Clock" tone="warning" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 4;">
                <StatCard label="Shortlisted" :value="stats.shortlisted || 0" :icon="Sparkles" tone="coral" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 5;">
                <StatCard label="Selected" :value="stats.selected || 0" :icon="CheckCircle2" tone="success" />
              </div>
            </div>
          </div>
        </div>

        <!-- Bento Row 2: Featured Companies Grid (Left) + Recent Applications Feed (Right) -->
        <div class="row g-4 align-items-start">
          <div class="col-12 col-lg-7">
            <div class="d-flex justify-content-between align-items-center mb-3">
              <h6 class="section-title mb-0">Available Companies</h6>
              <button
                v-if="filteredCompanies.length > 0"
                type="button"
                class="btn btn-outline-ink btn-sm"
                @click="switchSection('companies')"
              >
                View All ({{ filteredCompanies.length }})
              </button>
            </div>

            <EmptyState
              v-if="filteredCompanies.length === 0"
              title="No matching companies found"
              description="Try clearing your search or check back later for new campus drives."
              :icon="Building2"
            />

            <div v-else class="row g-3">
              <div
                v-for="(companyItem, idx) in filteredCompanies.slice(0, 4)"
                :key="companyItem.company?.id || companyItem.company?.company_name"
                class="col-12 col-md-6 stagger-item"
                :style="{ '--stagger-i': idx + 2 }"
              >
                <CompanyOrganicCard :company-item="companyItem" @open="openCompanyDrives" />
              </div>
            </div>
          </div>

          <div class="col-12 col-lg-5">
            <div class="portal-card p-3 p-md-4 stagger-item" style="--stagger-i: 5;">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Recent Applications</h6>
                <button type="button" class="btn btn-outline-ink btn-sm" @click="switchSection('applications')">
                  View All ({{ applications.length }})
                </button>
              </div>
              <div v-if="applications.length === 0" class="text-muted small py-4 text-center">
                No applications yet. Open any company to apply.
              </div>
              <div v-else class="d-flex flex-column gap-2">
                <div
                  v-for="app in applications.slice(0, 4)"
                  :key="`mini-app-${app.id}`"
                  class="mini-app-row p-2 px-3 d-flex align-items-center justify-content-between gap-2"
                >
                  <div class="min-w-0">
                    <div class="fw-semibold small text-truncate">{{ app.drive?.title || "N/A" }}</div>
                    <div class="text-muted text-truncate" style="font-size: 0.74rem;">
                      {{ app.company?.company_name || "N/A" }} · {{ formatDate(app.application?.applied_date) }}
                    </div>
                  </div>
                  <div class="d-flex align-items-center gap-2 flex-shrink-0">
                    <StatusBadge :status="app.application?.status" />
                    <button
                      @click="openApplicationDetails(app, $event)"
                      class="btn btn-sm btn-outline-ink"
                    >
                      <Eye :size="13" />
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- COMPANIES DIRECTORY -->
      <div v-else-if="activeSection === 'companies'" key="companies">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h5 class="section-title mb-0">Available Companies</h5>
          <span class="badge bg-light text-secondary border portal-badge">{{ filteredCompanies.length }} Active</span>
        </div>

        <EmptyState
          v-if="filteredCompanies.length === 0"
          title="No matching companies found"
          description="Try clearing your search or check back later for new campus drives."
          :icon="Building2"
        />

        <div v-else class="row g-3">
          <div
            v-for="companyItem in filteredCompanies"
            :key="companyItem.company?.id || companyItem.company?.company_name"
            class="col-12 col-md-6 col-xl-4"
          >
            <CompanyOrganicCard :company-item="companyItem" @open="openCompanyDrives" />
          </div>
        </div>
      </div>

      <!-- MY APPLICATIONS -->
      <div v-else key="applications" class="portal-card p-3 p-md-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <div class="d-flex align-items-center gap-2">
            <h5 class="section-title mb-0">My Applications</h5>
            <span class="badge bg-light text-secondary border portal-badge">{{ filteredApplications.length }} Shown</span>
          </div>
          <div class="d-flex flex-wrap gap-2">
            <button
              v-for="status in ['All', 'Applied', 'Shortlisted', 'Interview Scheduled', 'Selected', 'Rejected']"
              :key="status"
              type="button"
              class="portal-pill-btn"
              :class="{ active: appStatusFilter === status }"
              @click="appStatusFilter = status"
            >
              {{ status }}
            </button>
          </div>
        </div>

        <EmptyState
          v-if="filteredApplications.length === 0"
          title="No matching applications"
          description="Apply to an open placement drive to track your application stages here."
          :icon="FileCheck2"
        />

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
                <td class="fw-semibold">{{ app.company?.company_name || "N/A" }}</td>
                <td>{{ app.drive?.title || "N/A" }}</td>
                <td class="text-muted">{{ formatDate(app.application?.applied_date) }}</td>
                <td><StatusBadge :status="app.application?.status" /></td>
                <td><StatusBadge :status="app.drive?.drive_status" /></td>
                <td class="text-end">
                  <button
                    @click="openApplicationDetails(app, $event)"
                    class="btn btn-sm btn-outline-ink"
                  >
                    <Eye :size="14" />
                    <span>View Details</span>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </Transition>

    <CompanyDrivesModal
      :visible="showCompanyModal"
      :origin-rect="companyOriginRect"
      :selectedCompany="selectedCompany"
      :student="student"
      :applications="applications"
      @close="showCompanyModal = false"
      @apply="applyToDrive"
    />

    <EditProfileModal
      :visible="showEditModal"
      :editProfile="editProfile"
      :student="student"
      :origin-rect="editOriginRect"
      @close="showEditModal = false"
      @save="saveProfile"
    />

    <ApplicationDetailsModal
      :visible="showAppModal"
      :origin-rect="appOriginRect"
      :selectedApp="selectedApp"
      @close="showAppModal = false"
    />

    <PixelChatbot />
  </DashboardShell>
</template>

<script setup>
import { useRouter } from "vue-router";
import { ref, computed, onMounted, reactive } from "vue";
import {
  LayoutDashboard,
  RefreshCw,
  FileSpreadsheet,
  Download,
  FileCheck2,
  AlertCircle,
  Pencil,
  Upload,
  Send,
  Clock,
  Sparkles,
  CheckCircle2,
  Building2,
  Eye,
} from "lucide-vue-next";

import DashboardShell from "../components/ui/DashboardShell.vue";
import StatCard from "../components/ui/StatCard.vue";
import StatusBadge from "../components/ui/StatusBadge.vue";
import EmptyState from "../components/ui/EmptyState.vue";
import CompanyOrganicCard from "../components/ui/CompanyOrganicCard.vue";
import PixelChatbot from "../components/ui/PixelChatbot.vue";
import CompanyDrivesModal from "../components/modals/studentDashboard/CompanyDrivesModal.vue";
import EditProfileModal from "../components/modals/studentDashboard/EditProfileModal.vue";
import ApplicationDetailsModal from "../components/modals/studentDashboard/ApplicationDetailsModal.vue";

import { useToast } from "../composables/useToast";
import { logout } from "../services/logout";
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

const { showToast } = useToast();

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
const activeSection = ref("overview");
const tabTransition = ref("page-slide-forward");
const SECTION_ORDER = { overview: 0, companies: 1, applications: 2 };

const greetingPrefix = computed(() => {
  const hr = new Date().getHours();
  if (hr < 12) return "Good morning";
  if (hr < 17) return "Good afternoon";
  return "Good evening";
});

const studentStageBreakdown = computed(() => {
  const total = applications.value.length || 1;
  const count = (status) => applications.value.filter((a) => a.application?.status === status).length;
  const pending = count("Applied");
  const shortlisted = count("Shortlisted");
  const interview = count("Interview Scheduled");
  const selected = count("Selected");
  return [
    { label: "Pending", count: pending, pct: Math.round((pending / total) * 100), color: "#FBBF24" },
    { label: "Shortlisted", count: shortlisted, pct: Math.round((shortlisted / total) * 100), color: "#EF8354" },
    { label: "Interview", count: interview, pct: Math.round((interview / total) * 100), color: "#38BDF8" },
    { label: "Selected", count: selected, pct: Math.round((selected / total) * 100), color: "#34D399" },
  ];
});
const appStatusFilter = ref("All");
const isRefreshing = ref(false);
const resumeInput = ref(null);
const selectedApp = ref(null);
const showEditModal = ref(false);
const editOriginRect = ref(null);
const showCompanyModal = ref(false);
const companyOriginRect = ref(null);
const showAppModal = ref(false);
const appOriginRect = ref(null);
const exporting = ref(false);
const downloadFile = ref("");

const router = useRouter();

const navItems = computed(() => [
  { id: "overview", label: "Overview", icon: LayoutDashboard },
  { id: "companies", label: "Browse Companies", icon: Building2, badge: companies.value.length },
  { id: "applications", label: "My Applications", icon: FileCheck2, badge: applications.value.length },
]);

const searchGroups = computed(() => [
  {
    category: "Companies",
    items: companies.value.map((c) => ({
      id: c.company?.id || c.company?.company_name,
      label: c.company?.company_name,
      sub: c.company?.website || "Campus recruiter",
      meta: `${c.drives?.length || 0} Drives`,
      section: "companies",
    })),
  },
  {
    category: "Open Drives",
    items: companies.value.flatMap((c) =>
      (c.drives || []).map((d) => ({
        id: d.id,
        label: d.title,
        sub: `${c.company?.company_name} · ${d.package} LPA`,
        meta: d.location,
        section: "companies",
      }))
    ),
  },
  {
    category: "My Applications",
    items: applications.value.map((a) => ({
      id: a.id,
      label: a.drive?.title,
      sub: a.company?.company_name,
      meta: a.application?.status,
      section: "applications",
      queryValue: a.drive?.title,
    })),
  },
]);

function handleSearchSelect(item) {
  if (item?.section) switchSection(item.section);
}

const currentPageTitle = computed(() => {
  const match = navItems.value.find((i) => i.id === activeSection.value);
  return match ? match.label : "Overview";
});

function switchSection(next) {
  if (next === activeSection.value) return;
  tabTransition.value = SECTION_ORDER[next] > SECTION_ORDER[activeSection.value] ? "page-slide-forward" : "page-slide-back";
  activeSection.value = next;
}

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
  if (drives?.success) companies.value = drives.companies || [];
  if (applicationResponse?.success) applications.value = applicationResponse.applications || [];
}

const filteredCompanies = computed(() => {
  if (!searchQuery.value.trim()) return companies.value;
  const q = searchQuery.value.toLowerCase();
  return companies.value.filter((item) => {
    const compName = item.company?.company_name?.toLowerCase() || "";
    const hasMatchingJobTitle = item.drives?.some((drive) => drive.title?.toLowerCase().includes(q));
    return compName.includes(q) || hasMatchingJobTitle;
  });
});

const filteredApplications = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  return applications.value.filter((app) => {
    const statusMatch =
      appStatusFilter.value === "All" || app.application?.status === appStatusFilter.value;
    const compName = app.company?.company_name?.toLowerCase() || "";
    const jobTitle = app.drive?.title?.toLowerCase() || "";
    const searchMatch = !q || compName.includes(q) || jobTitle.includes(q);
    return statusMatch && searchMatch;
  });
});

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

function openCompanyDrives(company, event) {
  companyOriginRect.value = event?.currentTarget?.getBoundingClientRect
    ? event.currentTarget.getBoundingClientRect()
    : null;
  selectedCompany.value = company;
  showCompanyModal.value = true;
}

function openApplicationDetails(app, event) {
  appOriginRect.value = event?.currentTarget?.getBoundingClientRect
    ? event.currentTarget.getBoundingClientRect()
    : null;
  selectedApp.value = app;
  showAppModal.value = true;
}

async function applyToDrive(drive) {
  const response = await applyDrive(drive.id);
  showToast(response.message || "Application status updated.", response.success ? "success" : "error");
  if (response.success) await loadDashboard();
}

async function exportApplications() {
  exporting.value = true;
  downloadFile.value = "";
  try {
    const response = await exportCSV();
    if (!response?.success || !response?.task_id) {
      exporting.value = false;
      showToast(response?.message || "Failed to start CSV export.", "error");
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
          showToast("CSV Export completed! Click Download CSV.", "success");
        } else if (status.status === "FAILURE") {
          clearInterval(interval);
          exporting.value = false;
          showToast("CSV Export failed.", "error");
        }
      } catch {
        clearInterval(interval);
        exporting.value = false;
        showToast("Error checking CSV export status.", "error");
      }
    }, 2000);
  } catch {
    exporting.value = false;
    showToast("Failed to start CSV export.", "error");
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
    showToast("Failed to download CSV file.", "error");
  }
}

const triggerResumeUpload = () => resumeInput.value?.click();

async function handleFileUpload(event) {
  const file = event.target.files[0];
  if (!file) return;
  const response = await uploadResume(file);
  showToast(response.message || "Resume upload complete.", response.success ? "success" : "error");
  if (response.success) await loadDashboard();
  event.target.value = "";
}

function openEditProfile(event) {
  editOriginRect.value = event?.currentTarget?.getBoundingClientRect
    ? event.currentTarget.getBoundingClientRect()
    : null;
  editProfile.name = student.value.name || "";
  editProfile.branch = student.value.branch || "";
  editProfile.cgpa = student.value.cgpa || null;
  editProfile.age = student.value.age || null;
  editProfile.contact = student.value.contact || "";
  showEditModal.value = true;
}

async function saveProfile() {
  const response = await updateStudentProfile({ ...editProfile });
  if (response.success) await loadDashboard();
  showToast(response.message || "Profile updated.", response.success ? "success" : "error");
}

const refreshData = async () => {
  isRefreshing.value = true;
  try {
    await loadDashboard();
    showToast("Dashboard refreshed.", "info", 2200);
  } finally {
    isRefreshing.value = false;
  }
};

const handleLogout = () => {
  logout(router);
  router.push("/");
};

onMounted(() => loadDashboard());
</script>

<style scoped>
.pass-metric {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: var(--radius-sm);
}

.mini-app-row {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
}

.student-avatar-hero {
  width: 56px;
  height: 56px;
  border-radius: var(--radius-md);
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.24);
  color: #FFFFFF;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  font-size: 1.4rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.resume-ok-hero {
  background-color: rgba(16, 185, 129, 0.14);
  color: #047857;
  border: 1px solid rgba(16, 185, 129, 0.28);
}

.resume-missing-hero {
  background-color: rgba(245, 158, 11, 0.14);
  color: #B45309;
  border: 1px solid rgba(245, 158, 11, 0.3);
}

.btn-sidebar-secondary {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #FFFFFF;
}

.btn-sidebar-secondary:hover {
  background: rgba(255, 255, 255, 0.15);
  color: #FFFFFF;
}

.resume-ok {
  background-color: rgba(5, 150, 105, 0.12);
  color: #047857;
}

.resume-missing {
  background-color: rgba(217, 119, 6, 0.14);
  color: #B45309;
}

.spin-icon {
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>
