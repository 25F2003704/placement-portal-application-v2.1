<template>
  <DashboardShell
    role-label="Company"
    :page-title="currentPageTitle"
    :nav-items="navItems"
    :active-nav="activeSection"
    :user-name="company.company_name || 'Company'"
    :user-subtitle="company.hr_name ? `HR · ${company.hr_name}` : 'Recruiter Workspace'"
    :searchable="true"
    v-model:search-value="searchQuery"
    :search-groups="searchGroups"
    :search-placeholder="activeSection === 'applicants' ? 'Search applicants by name, branch, drive...' : 'Search drives or candidates...'"
    @select-search-item="handleSearchSelect"
    @update:active-nav="switchSection"
    @logout="handleLogout"
  >
    <template #topbar-actions>
      <button
        type="button"
        class="btn btn-primary btn-sm px-3 text-nowrap"
        @click="openCreateDrive($event)"
      >
        <Plus :size="14" />
        <span>Create Drive</span>
      </button>
      <button type="button" class="btn btn-outline-ink btn-sm text-nowrap" :disabled="isRefreshing" @click="refreshData">
        <RefreshCw :size="14" :class="{ 'spin-icon': isRefreshing }" />
        <span>Refresh</span>
      </button>
    </template>

    <Transition name="gooey-tab" mode="out-in">
      <!-- OVERVIEW & DRIVES: Finexy + DigiAssetTrack + Jobie Bento -->
      <div v-if="activeSection === 'drives'" key="drives">
        <!-- Greeting Header -->
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4 stagger-item" style="--stagger-i: 0;">
          <div class="min-w-0">
            <h3 class="bento-greeting-title mb-1">{{ greetingPrefix }}, {{ company.company_name || "Recruiter" }}</h3>
            <p class="bento-greeting-sub mb-0 d-flex flex-wrap align-items-center gap-2">
              <span>HR: {{ company.hr_name || "N/A" }}</span>
              <span v-if="company.industry">· {{ company.industry }}</span>
              <a v-if="company.website" :href="company.website" target="_blank" class="text-coral text-decoration-none fw-medium">
                · Website ↗
              </a>
            </p>
          </div>
          <button
            type="button"
            class="btn btn-outline-ink btn-sm px-3 py-2 text-nowrap flex-shrink-0"
            @click="switchSection('applicants')"
          >
            <Users :size="15" />
            <span>All Applicants ({{ applicants.length }})</span>
          </button>
        </div>

        <!-- Bento Row 1: Recruitment Funnel Hub (Left) + 2x2 Asymmetric KPI Bento (Right) -->
        <div class="row g-4 mb-4 align-items-stretch">
          <div class="col-12 col-lg-7 stagger-item" style="--stagger-i: 1;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between gap-3">
              <div class="d-flex flex-wrap align-items-start justify-content-between gap-2">
                <div>
                  <span class="stat-label mb-1">Candidate Pipeline</span>
                  <div class="d-flex align-items-baseline gap-2">
                    <span class="bento-big-stat">{{ applicants.length }}</span>
                    <span class="small text-muted">total candidates</span>
                  </div>
                </div>
                <span class="badge bg-coral-soft portal-badge">
                  {{ openDrivesCount }} Open Drives
                </span>
              </div>

              <div class="bento-subtile-grid">
                <div class="bento-subtile" role="button" tabindex="0" @click="driveFilter = 'Open'">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ openDrivesCount }}</span>
                    <span class="bento-dot" style="background-color: #34D399;"></span>
                  </div>
                  <div class="bento-subtile-label">Open Drives</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="driveFilter = 'Pending'">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ stats.pending_drives || 0 }}</span>
                    <span class="bento-dot" style="background-color: #FBBF24;"></span>
                  </div>
                  <div class="bento-subtile-label">Pending</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="switchSection('applicants')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ shortlistedCount }}</span>
                    <span class="bento-dot" style="background-color: #EF8354;"></span>
                  </div>
                  <div class="bento-subtile-label">Shortlisted</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="switchSection('applicants')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ selectedCount }}</span>
                    <span class="bento-dot" style="background-color: #38BDF8;"></span>
                  </div>
                  <div class="bento-subtile-label">Selected</div>
                </div>
              </div>

              <div class="bento-multiseg-bar">
                <div
                  v-for="stage in companyStageBreakdown"
                  :key="`cseg-${stage.label}`"
                  class="bento-multiseg-fill"
                  :style="{ width: `${stage.pct}%`, backgroundColor: stage.color }"
                ></div>
              </div>
            </div>
          </div>

          <div class="col-12 col-lg-5">
            <div class="row g-3 h-100">
              <div class="col-6 stagger-item" style="--stagger-i: 2;">
                <StatCard class="kpi-coral-hero" label="Total Drives" :value="drives.length" :icon="Briefcase" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 3;">
                <StatCard label="Applicants" :value="applicants.length" :icon="Users" tone="success" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 4;">
                <StatCard label="Pending Drives" :value="stats.pending_drives || 0" :icon="Clock" tone="warning" />
              </div>
              <div class="col-6 stagger-item" style="--stagger-i: 5;">
                <StatCard label="Selected" :value="selectedCount" :icon="CheckCircle2" tone="coral" />
              </div>
            </div>
          </div>
        </div>

        <!-- Bento Row 2: Drives List (Left) + Live Candidate Screening Rail (Right) -->
        <div class="row g-4 align-items-start">
          <div class="col-12 col-lg-8">
            <div class="portal-card p-3 p-md-4">
              <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
                <div class="d-flex align-items-center gap-2">
                  <h5 class="section-title mb-0">Placement Drives</h5>
                  <span class="badge bg-light text-secondary border portal-badge">{{ filteredDrives.length }}</span>
                </div>
                <div class="d-flex flex-wrap gap-1">
                  <button
                    v-for="filter in ['All', 'Open', 'Pending', 'Closed', 'Rejected']"
                    :key="filter"
                    type="button"
                    class="portal-pill-btn"
                    :class="{ active: driveFilter === filter }"
                    @click="driveFilter = filter"
                  >
                    {{ filter }}
                  </button>
                </div>
              </div>

              <EmptyState
                v-if="filteredDrives.length === 0"
                :title="drives.length === 0 ? 'No placement drives created yet' : 'No matching drives'"
                :description="drives.length === 0 ? 'Post new job requirements to start receiving student applications.' : 'Try clearing your search or selecting a different status filter.'"
                :icon="Briefcase"
              >
                <button
                  v-if="drives.length === 0"
                  class="btn btn-primary btn-sm px-4"
                  @click="openCreateDrive($event)"
                >
                  <Plus :size="15" />
                  <span>Create Your First Drive</span>
                </button>
              </EmptyState>

              <div v-else class="d-flex flex-column gap-3">
                <div
                  v-for="(drive, idx) in filteredDrives"
                  :key="drive.id"
                  class="drive-row-card p-3 stagger-item"
                  :style="{ '--stagger-i': idx }"
                >
                  <div class="d-flex flex-wrap justify-content-between align-items-start gap-2 mb-2">
                    <div>
                      <div class="d-flex align-items-center gap-2 flex-wrap">
                        <h6 class="fw-bold mb-0">{{ drive.title }}</h6>
                        <StatusBadge :status="drive.status" />
                        <StatusBadge v-if="drive.status === 'Approved'" :status="drive.drive_status" />
                      </div>
                      <p class="text-muted small mb-0 mt-1">{{ drive.description }}</p>
                    </div>
                    <span class="badge bg-coral-soft portal-badge">{{ drive.package }} LPA</span>
                  </div>

                  <div class="d-flex flex-wrap align-items-center justify-content-between gap-2 pt-2 mt-2 border-top small text-secondary">
                    <div class="d-flex flex-wrap gap-3">
                      <span class="d-inline-flex align-items-center gap-1">
                        <MapPin :size="13" /> {{ drive.location }}
                      </span>
                      <span class="d-inline-flex align-items-center gap-1">
                        <Award :size="13" /> CGPA ≥ {{ drive.eligible_cgpa }}
                      </span>
                      <span class="d-inline-flex align-items-center gap-1 text-danger">
                        <Calendar :size="13" /> {{ drive.application_deadline }}
                      </span>
                    </div>

                    <div class="d-flex align-items-center gap-2">
                      <button
                        v-if="drive.status === 'Pending'"
                        class="btn btn-sm btn-outline-ink"
                        @click="openEditDrive(drive, $event)"
                      >
                        <Pencil :size="13" />
                        <span>Edit</span>
                      </button>
                      <template v-else-if="drive.status === 'Approved' && drive.drive_status === 'Open'">
                        <button
                          class="btn btn-sm btn-primary"
                          @click="filterApplicantsByDrive(drive.id, $event)"
                        >
                          <Users :size="13" />
                          <span>Applicants ({{ drive.applicant_count || 0 }})</span>
                        </button>
                        <button class="btn btn-sm btn-outline-danger" @click="closeDriveHandler(drive, $event)">
                          Close
                        </button>
                      </template>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Right Rail: Live Candidate Screening -->
          <div class="col-12 col-lg-4">
            <div class="portal-card p-3 p-md-4">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Candidate Screening</h6>
                <button type="button" class="btn btn-outline-ink btn-sm" @click="switchSection('applicants')">
                  All ({{ applicants.length }})
                </button>
              </div>

              <div v-if="applicants.length === 0" class="text-center text-muted small py-4">
                No candidates have applied yet.
              </div>

              <div v-else class="d-flex flex-column gap-2">
                <div
                  v-for="applicant in applicants.slice(0, 6)"
                  :key="`rail-${applicant.application_id}`"
                  class="candidate-rail-item p-2 p-md-3 d-flex align-items-center justify-content-between gap-2"
                >
                  <div class="min-w-0">
                    <div class="fw-semibold small text-truncate">{{ applicant.student_name }}</div>
                    <div class="text-muted text-truncate" style="font-size: 0.74rem;">
                      {{ applicant.drive_title }} · CGPA {{ applicant.cgpa }}
                    </div>
                    <div class="mt-1">
                      <StatusBadge :status="applicant.status" />
                    </div>
                  </div>
                  <button
                    class="btn btn-sm btn-outline-primary flex-shrink-0"
                    @click="openApplicantDetails(applicant, $event)"
                  >
                    Review
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- APPLICANTS DIRECTORY -->
      <div v-else key="applicants" class="portal-card p-3 p-md-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <div class="d-flex align-items-center gap-2">
            <h6 class="section-title mb-0">All Candidates</h6>
            <span class="badge bg-light text-secondary border portal-badge">{{ searchedApplicants.length }} Shown</span>
          </div>

          <div class="d-flex flex-wrap gap-2">
            <button
              v-for="status in ['All', 'Applied', 'Shortlisted', 'Interview Scheduled', 'Selected', 'Rejected']"
              :key="status"
              type="button"
              class="portal-pill-btn"
              :class="{ active: applicantStatusFilter === status }"
              @click="applicantStatusFilter = status"
            >
              {{ status }}
            </button>
          </div>
        </div>

        <EmptyState
          v-if="searchedApplicants.length === 0"
          title="No candidates found"
          description="No applicants match your current search or status filter."
          :icon="Users"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>#</th>
                <th>Student Name</th>
                <th>Drive</th>
                <th>Branch</th>
                <th>CGPA</th>
                <th>Status</th>
                <th>Applied Date</th>
                <th class="text-end">Action</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(applicant, index) in searchedApplicants" :key="applicant.application_id">
                <td class="text-muted">{{ index + 1 }}</td>
                <td class="fw-semibold">{{ applicant.student_name }}</td>
                <td>{{ applicant.drive_title }}</td>
                <td><span class="badge bg-light text-dark border">{{ applicant.branch }}</span></td>
                <td class="fw-semibold">{{ applicant.cgpa }}</td>
                <td><StatusBadge :status="applicant.status" /></td>
                <td class="text-muted">{{ applicant.applied_date || "N/A" }}</td>
                <td class="text-end">
                  <button
                    class="btn btn-sm btn-outline-primary"
                    @click="openApplicantDetails(applicant, $event)"
                  >
                    <Eye :size="14" />
                    <span>Review</span>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </Transition>

    <ApplicantListModal
      :visible="showApplicantsModal"
      :origin-rect="applicantsOriginRect"
      :selectedDriveId="selectedDriveId"
      :filteredApplicants="filteredApplicants"
      @viewApplicant="openApplicantDetails"
      @close="showApplicantsModal = false"
    />

    <createDriveModal
      :visible="showCreateModal"
      :origin-rect="createOriginRect"
      :driveForm="driveForm"
      :editingDriveId="editingDriveId"
      @save="saveDrive"
      @close="showCreateModal = false"
    />

    <StudentDetailsModal
      :visible="showStudentModal"
      :origin-rect="studentOriginRect"
      :selectedApplicant="selectedApplicant"
      :interviewForm="interviewForm"
      :applicantStatus="applicantStatus"
      @resume="openResume"
      @shortlist="shortlistApplicant"
      @reject="rejectApplicant"
      @schedule="scheduleApplicantInterview"
      @select="selectApplicant"
      @close="showStudentModal = false"
    />
  </DashboardShell>
</template>

<script setup>
import { ref, onMounted, reactive, computed } from "vue";
import { useRouter } from "vue-router";
import {
  Plus,
  Users,
  RefreshCw,
  Globe,
  UserCheck,
  Building2,
  Briefcase,
  Clock,
  IndianRupee,
  MapPin,
  Award,
  Calendar,
  Pencil,
  Eye,
  CheckCircle2,
} from "lucide-vue-next";

import DashboardShell from "../components/ui/DashboardShell.vue";
import StatCard from "../components/ui/StatCard.vue";
import StatusBadge from "../components/ui/StatusBadge.vue";
import EmptyState from "../components/ui/EmptyState.vue";
import StudentDetailsModal from "../components/modals/companyDashboard/StudentDetailsModal.vue";
import createDriveModal from "../components/modals/companyDashboard/CreateDriveModal.vue";
import ApplicantListModal from "../components/modals/companyDashboard/ViewApplicantsModal.vue";

import { useToast } from "../composables/useToast";
import { useConfirm } from "../composables/useConfirm";
import { logout } from "../services/logout";
import {
  getCompanyDashboard,
  createDrive,
  getCompanyDrives,
  getApplicants,
  updateApplicationStatus,
  viewResume,
  scheduleInterview,
  closeDrive,
  editDrive,
} from "../services/company";

const { showToast } = useToast();
const { confirmAction } = useConfirm();

const company = ref({});
const stats = ref({});
const drives = ref([]);
const applicants = ref([]);
const selectedApplicant = ref(null);
const selectedDriveId = ref(null);
const editingDriveId = ref(null);
const showCreateModal = ref(false);
const createOriginRect = ref(null);
const showApplicantsModal = ref(false);
const applicantsOriginRect = ref(null);
const showStudentModal = ref(false);
const studentOriginRect = ref(null);

const activeSection = ref("drives");
const tabTransition = ref("page-slide-forward");
const searchQuery = ref("");
const driveFilter = ref("All");
const applicantStatusFilter = ref("All");
const isRefreshing = ref(false);

const greetingPrefix = computed(() => {
  const hr = new Date().getHours();
  if (hr < 12) return "Good morning";
  if (hr < 17) return "Good afternoon";
  return "Good evening";
});

const openDrivesCount = computed(
  () => drives.value.filter((d) => d.status === "Approved" && d.drive_status === "Open").length
);
const shortlistedCount = computed(
  () => applicants.value.filter((a) => a.status === "Shortlisted").length
);
const selectedCount = computed(
  () => applicants.value.filter((a) => a.status === "Selected").length
);

const companyStageBreakdown = computed(() => {
  const total = applicants.value.length || 1;
  const count = (s) => applicants.value.filter((a) => a.status === s).length;
  const applied = count("Applied");
  const shortlisted = count("Shortlisted");
  const interview = count("Interview Scheduled");
  const selected = count("Selected");
  return [
    { label: "Applied", count: applied, pct: Math.round((applied / total) * 100), color: "#FBBF24" },
    { label: "Shortlisted", count: shortlisted, pct: Math.round((shortlisted / total) * 100), color: "#EF8354" },
    { label: "Interview", count: interview, pct: Math.round((interview / total) * 100), color: "#38BDF8" },
    { label: "Selected", count: selected, pct: Math.round((selected / total) * 100), color: "#34D399" },
  ];
});

const navItems = computed(() => [
  { id: "drives", label: "Overview & Drives", icon: Briefcase, badge: drives.value.length },
  { id: "applicants", label: "Candidates", icon: Users, badge: applicants.value.length },
]);

const searchGroups = computed(() => [
  {
    category: "Placement Drives",
    items: drives.value.map((d) => ({
      id: d.id,
      label: d.title,
      sub: `${d.location} · ${d.package} LPA`,
      meta: d.status === "Approved" ? d.drive_status : d.status,
      section: "drives",
    })),
  },
  {
    category: "Candidates",
    items: applicants.value.map((a) => ({
      id: a.application_id,
      label: a.student_name,
      sub: `${a.drive_title} · ${a.branch} (${a.cgpa})`,
      meta: a.status,
      section: "applicants",
    })),
  },
]);

function handleSearchSelect(item) {
  if (item?.section) switchSection(item.section);
}

const currentPageTitle = computed(() =>
  activeSection.value === "applicants" ? "Candidates" : "Overview & Drives"
);

function switchSection(next) {
  if (next === activeSection.value) return;
  tabTransition.value = next === "applicants" ? "page-slide-forward" : "page-slide-back";
  activeSection.value = next;
}

const interviewForm = reactive({
  interview_date: "",
  interview_time: "",
  interview_type: "Offline",
  interview_location: "",
  meet_link: "",
});

const driveForm = reactive({
  title: "",
  description: "",
  package: "",
  location: "",
  eligible_branch: "",
  eligible_cgpa: "",
  eligible_age: "",
  application_deadline: "",
});

async function loadDashboard() {
  const [dashboard, driveResponse, applicantResponse] = await Promise.all([
    getCompanyDashboard(),
    getCompanyDrives(),
    getApplicants(),
  ]);

  if (dashboard.success) {
    company.value = dashboard.company;
    stats.value = dashboard.stats;
  }
  if (driveResponse.success) drives.value = driveResponse.drives;
  if (applicantResponse.success) applicants.value = applicantResponse.applicants;
}

async function refreshData() {
  isRefreshing.value = true;
  try {
    await loadDashboard();
    showToast("Dashboard refreshed.", "info", 2200);
  } finally {
    isRefreshing.value = false;
  }
}

const filteredDrives = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  return drives.value.filter((d) => {
    const statusMatch =
      driveFilter.value === "All" ||
      (driveFilter.value === "Pending" && d.status === "Pending") ||
      (driveFilter.value === "Rejected" && d.status === "Rejected") ||
      (driveFilter.value === "Open" && d.status === "Approved" && d.drive_status === "Open") ||
      (driveFilter.value === "Closed" && d.status === "Approved" && d.drive_status === "Closed");

    const searchMatch =
      !q ||
      (d.title && d.title.toLowerCase().includes(q)) ||
      (d.location && d.location.toLowerCase().includes(q));

    return statusMatch && searchMatch;
  });
});

const searchedApplicants = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  return applicants.value.filter((a) => {
    const statusMatch =
      applicantStatusFilter.value === "All" || a.status === applicantStatusFilter.value;

    const searchMatch =
      !q ||
      (a.student_name && a.student_name.toLowerCase().includes(q)) ||
      (a.branch && a.branch.toLowerCase().includes(q)) ||
      (a.drive_title && a.drive_title.toLowerCase().includes(q));

    return statusMatch && searchMatch;
  });
});

function getOriginRect(event) {
  return event?.currentTarget?.getBoundingClientRect ? event.currentTarget.getBoundingClientRect() : null;
}

function openApplicantDetails(applicant, event) {
  studentOriginRect.value = getOriginRect(event);
  selectedApplicant.value = applicant;
  showStudentModal.value = true;
}

function filterApplicantsByDrive(driveId, event) {
  applicantsOriginRect.value = getOriginRect(event);
  selectedDriveId.value = driveId;
  showApplicantsModal.value = true;
}

const filteredApplicants = computed(() => {
  if (!selectedDriveId.value) return applicants.value;
  return applicants.value.filter(
    (applicant) => applicant.drive_id === selectedDriveId.value || applicant.drive?.id === selectedDriveId.value
  );
});

async function shortlistApplicant() {
  const response = await updateApplicationStatus(selectedApplicant.value.application_id, "Shortlisted");
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
    selectedApplicant.value.status = "Shortlisted";
  }
}

async function rejectApplicant() {
  const response = await updateApplicationStatus(selectedApplicant.value.application_id, "Rejected");
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
    selectedApplicant.value.status = "Rejected";
  }
}

async function selectApplicant() {
  const response = await updateApplicationStatus(selectedApplicant.value.application_id, "Selected");
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
    selectedApplicant.value.status = "Selected";
  }
}

async function scheduleApplicantInterview() {
  const response = await scheduleInterview(selectedApplicant.value.application_id, interviewForm);
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
    selectedApplicant.value.status = "Interview Scheduled";
  }
}

function openResume() {
  if (selectedApplicant.value?.student_id) {
    viewResume(selectedApplicant.value.student_id);
  }
}

const applicantStatus = computed(() => selectedApplicant.value?.status);

function resetDriveForm() {
  editingDriveId.value = null;
  Object.assign(driveForm, {
    title: "",
    description: "",
    package: "",
    location: "",
    eligible_branch: "",
    eligible_cgpa: "",
    eligible_age: "",
    application_deadline: "",
  });
}

function openCreateDrive(event) {
  createOriginRect.value = getOriginRect(event);
  resetDriveForm();
  showCreateModal.value = true;
}

async function saveDrive() {
  const response = editingDriveId.value
    ? await editDrive(editingDriveId.value, driveForm)
    : await createDrive(driveForm);

  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    resetDriveForm();
    showCreateModal.value = false;
    await loadDashboard();
  }
}

async function closeDriveHandler(drive, event) {
  const ok = await confirmAction({
    target: event?.currentTarget,
    title: "Close Placement Drive",
    message: `Close "${drive.title}"? No further applications will be accepted.`,
    confirmText: "Close Drive",
    variant: "danger",
  });
  if (!ok) {
    showToast("Cancelled closing drive.", "info", 2000);
    return;
  }

  const response = await closeDrive(drive.id);
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
  }
}

function openEditDrive(drive, event) {
  createOriginRect.value = getOriginRect(event);
  editingDriveId.value = drive.id;
  Object.assign(driveForm, {
    title: drive.title,
    description: drive.description,
    package: drive.package,
    location: drive.location,
    eligible_branch: drive.eligible_branch,
    eligible_cgpa: drive.eligible_cgpa,
    eligible_age: drive.eligible_age,
    application_deadline: drive.application_deadline,
  });
  showCreateModal.value = true;
}

const router = useRouter();
function handleLogout() {
  logout(router);
  router.push("/");
}

onMounted(() => {
  loadDashboard();
});
</script>

<style scoped>
.company-avatar-hero {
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

.drive-row-card {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
  transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

.drive-row-card:hover {
  border-color: rgba(148, 163, 184, 0.45);
  background: rgba(255, 255, 255, 0.72);
}

.candidate-rail-item {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
}

.spin-icon {
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>
