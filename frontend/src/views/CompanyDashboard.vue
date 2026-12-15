<template>
  <DashboardShell
    role-label="Company"
    :page-title="currentPageTitle"
    :nav-items="navItems"
    :active-nav="activeSection"
    :user-name="company.company_name || 'Company'"
    :user-subtitle="company.hr_name ? `HR · ${company.hr_name}` : 'Recruiter Workspace'"
    :user-avatar="avatarSrc"
    :searchable="true"
    v-model:search-value="searchQuery"
    :search-groups="searchGroups"
    :search-placeholder="activeSection === 'applicants' ? 'Search applicants by name, branch, drive...' : 'Search drives or candidates...'"
    @select-search-item="handleSearchSelect"
    @update:active-nav="switchSection"
    @logout="handleLogout"
  >
    <input type="file" ref="avatarInput" class="d-none" accept="image/*" @change="handleAvatarUpload" />

    <Transition name="gooey-tab" mode="out-in">
      <!-- OVERVIEW & DRIVES: Cadre Pro Recruiter Workspace -->
      <div v-if="activeSection === 'drives'" key="drives">
        <!-- Cadre Pro Header -->
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-3 stagger-item" style="--stagger-i: 0;">
          <div class="d-flex flex-wrap align-items-center gap-3 min-w-0">
            <ProfileAvatar
              :src="avatarSrc"
              :name="company.company_name || 'Company'"
              :size="50"
              :needs-photo="!avatarSrc"
            />
            <h3 class="bento-greeting-title mb-0 text-truncate">{{ company.company_name || "Recruiter Workspace" }}</h3>
            <span v-if="company.industry" class="badge bg-light text-secondary border portal-badge">
              {{ company.industry }}
            </span>
            <button
              type="button"
              class="btn btn-outline-ink btn-sm"
              @click="triggerAvatarUpload"
            >
              {{ avatarSrc ? "Change Photo" : "Upload Photo *" }}
            </button>
          </div>
          <div class="d-flex flex-wrap align-items-center gap-2 flex-shrink-0">
            <span class="badge portal-badge" style="background: rgba(16, 185, 129, 0.14); color: #047857;">
              ● Active
            </span>
            <span class="badge bg-coral-soft portal-badge">
              {{ openDrivesCount }} Open {{ openDrivesCount === 1 ? "Drive" : "Drives" }}
            </span>
            <button type="button" class="btn-pill-circle is-coral ms-1" @click="openCreateDrive($event)">
              <span class="pill-body"><Plus :size="13" /> Create Drive</span>
              <span class="pill-orb"><ChevronRight :size="14" /></span>
            </button>
          </div>
        </div>

        <!-- Cadre Pro Underline Section Tabs -->
        <div class="cadre-underline-tabs mb-4 stagger-item" style="--stagger-i: 0;">
          <button
            type="button"
            class="cadre-underline-tab"
            :class="{ active: cadreView === 'overview' }"
            @click="cadreView = 'overview'"
          >
            <Briefcase :size="14" />
            <span>Drive &amp; Pipeline Overview</span>
          </button>
          <button
            type="button"
            class="cadre-underline-tab"
            :class="{ active: cadreView === 'candidates' }"
            @click="cadreView = 'candidates'"
          >
            <Users :size="14" />
            <span>Candidate Grid ({{ applicants.length }})</span>
          </button>
        </div>

        <!-- Initial Skeleton Placeholder -->
        <div v-if="isInitialLoading" class="d-flex flex-column gap-4 mb-4">
          <div class="portal-card p-4 skeleton-card" style="height: 156px;"></div>
          <div class="row g-4">
            <div class="col-12 col-lg-8">
              <div class="portal-card p-4 skeleton-card" style="height: 300px;"></div>
            </div>
            <div class="col-12 col-lg-4">
              <div class="portal-card p-4 skeleton-card" style="height: 300px;"></div>
            </div>
          </div>
        </div>

        <template v-else>
        <!-- Cadre Pro Unified 5-Column Summary Strip + Metadata Footer -->
        <div class="portal-card p-3 p-md-4 mb-4 stagger-item" style="--stagger-i: 1;">
          <div class="cadre-summary-cols mb-3">
            <div class="cadre-summary-cell">
              <div class="bento-subtile-val">{{ drives.length }}</div>
              <div class="bento-subtile-label text-uppercase fw-semibold" style="font-size: 0.66rem; letter-spacing: 0.05em;">
                Total Drives
              </div>
            </div>
            <div class="cadre-summary-cell">
              <div class="bento-subtile-val text-success">{{ openDrivesCount }}</div>
              <div class="bento-subtile-label text-uppercase fw-semibold" style="font-size: 0.66rem; letter-spacing: 0.05em;">
                Open Drives
              </div>
            </div>
            <div class="cadre-summary-cell">
              <div class="bento-subtile-val">{{ applicants.length }}</div>
              <div class="bento-subtile-label text-uppercase fw-semibold" style="font-size: 0.66rem; letter-spacing: 0.05em;">
                Applicants
              </div>
            </div>
            <div class="cadre-summary-cell">
              <div class="bento-subtile-val text-coral">{{ shortlistedCount }}</div>
              <div class="bento-subtile-label text-uppercase fw-semibold" style="font-size: 0.66rem; letter-spacing: 0.05em;">
                Shortlisted
              </div>
            </div>
            <div class="cadre-summary-cell">
              <div class="bento-subtile-val">{{ selectedCount }}</div>
              <div class="bento-subtile-label text-uppercase fw-semibold" style="font-size: 0.66rem; letter-spacing: 0.05em;">
                Selected
              </div>
            </div>
          </div>

          <div class="row g-3 small px-1">
            <div class="col-6 col-md-3">
              <div class="text-muted text-uppercase fw-bold" style="font-size: 0.64rem; letter-spacing: 0.06em;">HR Contact</div>
              <div class="fw-semibold text-dark text-truncate">{{ company.hr_name || "N/A" }}</div>
            </div>
            <div class="col-6 col-md-3">
              <div class="text-muted text-uppercase fw-bold" style="font-size: 0.64rem; letter-spacing: 0.06em;">Industry</div>
              <div class="fw-semibold text-dark text-truncate">{{ company.industry || "Campus Partner" }}</div>
            </div>
            <div class="col-6 col-md-3">
              <div class="text-muted text-uppercase fw-bold" style="font-size: 0.64rem; letter-spacing: 0.06em;">Pending Approval</div>
              <div class="fw-semibold text-dark">{{ stats.pending_drives || 0 }} drives</div>
            </div>
            <div class="col-6 col-md-3">
              <div class="text-muted text-uppercase fw-bold" style="font-size: 0.64rem; letter-spacing: 0.06em;">Website</div>
              <a
                v-if="company.website"
                :href="company.website"
                target="_blank"
                class="fw-semibold text-coral text-decoration-none text-truncate d-block"
              >
                {{ company.website }}
              </a>
              <span v-else class="fw-semibold text-muted">Not set</span>
            </div>
          </div>
        </div>

        <!-- Cadre Pro Sub-View: Candidate 3-Column Grid -->
        <div v-if="cadreView === 'candidates'">
          <div class="cadre-count-tabs mb-3">
            <button
              v-for="tab in candidateCountTabs"
              :key="tab.status"
              type="button"
              class="cadre-count-tab"
              :class="{ active: applicantStatusFilter === tab.status }"
              @click="applicantStatusFilter = tab.status"
            >
              <span>{{ tab.label }}</span>
              <span class="cadre-count-badge">{{ tab.count }}</span>
            </button>
          </div>

          <EmptyState
            v-if="searchedApplicants.length === 0"
            title="No candidates in this stage"
            description="Switch filters above or check back once students apply."
            :icon="Users"
          />

          <div v-else class="row g-3">
            <div
              v-for="(applicant, idx) in searchedApplicants"
              :key="`card-${applicant.application_id}`"
              class="col-12 col-md-6 col-xl-4 stagger-item"
              :style="{ '--stagger-i': idx }"
            >
              <div class="portal-card p-3 h-100 d-flex flex-column justify-content-between gap-3">
                <div class="d-flex align-items-center gap-3">
                  <ProfileAvatar
                    :src="applicantAvatarSrc(applicant)"
                    :name="applicant.student_name || 'Student'"
                    :size="42"
                  />
                  <div class="min-w-0 flex-grow-1">
                    <div class="fw-bold text-dark text-truncate">{{ applicant.student_name }}</div>
                    <div class="d-flex align-items-center gap-2 mt-1">
                      <span class="small fw-semibold text-coral">★ CGPA {{ applicant.cgpa }}</span>
                      <StatusBadge :status="applicant.status" />
                    </div>
                  </div>
                </div>

                <div class="row g-2">
                  <div class="col-5">
                    <div class="bento-subtile p-2">
                      <div class="fw-semibold small text-dark text-truncate">{{ applicant.branch }}</div>
                      <div class="text-muted" style="font-size: 0.65rem;">BRANCH</div>
                    </div>
                  </div>
                  <div class="col-7">
                    <div class="bento-subtile p-2">
                      <div class="fw-semibold small text-dark text-truncate">{{ applicant.drive_title }}</div>
                      <div class="text-muted" style="font-size: 0.65rem;">ROLE</div>
                    </div>
                  </div>
                </div>

                <div class="d-flex gap-2">
                  <button
                    type="button"
                    class="btn btn-outline-ink btn-sm flex-fill"
                    @click="switchSection('applicants')"
                  >
                    Directory
                  </button>
                  <button
                    type="button"
                    class="btn btn-primary btn-sm flex-fill"
                    @click="openApplicantDetails(applicant, $event)"
                  >
                    <Eye :size="13" />
                    <span>Review</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Cadre Pro Sub-View: Drives List (Left) + Candidate Screening Rail (Right) -->
        <div v-else class="row g-4 align-items-stretch">
          <div class="col-12 col-lg-8">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column">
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
                      <span
                        v-if="driveFunnel(drive).total > 0"
                        class="d-inline-flex align-items-center gap-1 fw-medium text-dark"
                      >
                        <Users :size="13" class="text-coral" />
                        {{ driveFunnel(drive).total }} Applied · {{ driveFunnel(drive).shortlisted }} Shortlisted · {{ driveFunnel(drive).selected }} Selected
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
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column">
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
                  <div class="d-flex align-items-center gap-3 min-w-0">
                    <ProfileAvatar
                      :src="applicantAvatarSrc(applicant)"
                      :name="applicant.student_name || 'Student'"
                      :size="36"
                    />
                    <div class="min-w-0">
                      <div class="fw-semibold small text-truncate">{{ applicant.student_name }}</div>
                      <div class="text-muted text-truncate" style="font-size: 0.74rem;">
                        {{ applicant.drive_title }} · CGPA {{ applicant.cgpa }}
                      </div>
                      <div class="mt-1">
                        <StatusBadge :status="applicant.status" />
                      </div>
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
        </template>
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

        <template v-else>
          <div
            v-if="selectedApplicantIds.length > 0"
            class="bulk-action-bar d-flex flex-wrap align-items-center justify-content-between gap-2 p-2 px-3 mb-3 rounded"
          >
            <span class="small fw-semibold text-dark">
              {{ selectedApplicantIds.length }} candidate{{ selectedApplicantIds.length === 1 ? "" : "s" }} selected
            </span>
            <div class="d-flex flex-wrap gap-2">
              <button
                type="button"
                class="btn btn-sm btn-primary"
                :disabled="isBulkUpdating"
                @click="bulkUpdateStatus('Shortlisted')"
              >
                Shortlist Selected
              </button>
              <button
                type="button"
                class="btn btn-sm btn-outline-danger"
                :disabled="isBulkUpdating"
                @click="bulkUpdateStatus('Rejected')"
              >
                Reject Selected
              </button>
              <button
                type="button"
                class="btn btn-sm btn-outline-ink"
                :disabled="isBulkUpdating"
                @click="selectedApplicantIds = []"
              >
                Clear
              </button>
            </div>
          </div>

          <div class="table-responsive">
            <table class="table portal-table table-hover align-middle">
              <thead>
                <tr>
                  <th style="width: 36px;">
                    <input
                      type="checkbox"
                      class="form-check-input"
                      aria-label="Select all visible candidates"
                      :checked="allVisibleSelected"
                      @change="toggleSelectAll"
                    />
                  </th>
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
                  <td>
                    <input
                      type="checkbox"
                      class="form-check-input"
                      :aria-label="`Select ${applicant.student_name}`"
                      :checked="selectedApplicantIds.includes(applicant.application_id)"
                      @change="toggleSelectApplicant(applicant.application_id)"
                    />
                  </td>
                  <td class="text-muted">{{ index + 1 }}</td>
                  <td>
                    <div class="d-flex align-items-center gap-2">
                      <ProfileAvatar
                        :src="applicantAvatarSrc(applicant)"
                        :name="applicant.student_name || 'Student'"
                        :size="30"
                      />
                      <span class="fw-semibold">{{ applicant.student_name }}</span>
                    </div>
                  </td>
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
        </template>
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
      @save-notes="saveApplicantNotes"
      @close="showStudentModal = false"
    />

    <AvatarCropModal
      :visible="showCropModal"
      :image-src="pendingAvatarSrc"
      @close="showCropModal = false"
      @save="saveCroppedAvatar"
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
  ChevronRight,
} from "lucide-vue-next";

import DashboardShell from "../components/ui/DashboardShell.vue";
import ProfileAvatar from "../components/ui/ProfileAvatar.vue";
import AvatarCropModal from "../components/ui/AvatarCropModal.vue";
import StatusBadge from "../components/ui/StatusBadge.vue";
import EmptyState from "../components/ui/EmptyState.vue";
import StudentDetailsModal from "../components/modals/companyDashboard/StudentDetailsModal.vue";
import createDriveModal from "../components/modals/companyDashboard/CreateDriveModal.vue";
import ApplicantListModal from "../components/modals/companyDashboard/ViewApplicantsModal.vue";

import { useToast } from "../composables/useToast";
import { useConfirm } from "../composables/useConfirm";
import { getCompanyDemoAvatar, getStudentDemoAvatar } from "../utils/demoAvatars";
import { logout } from "../services/logout";
import {
  getCompanyDashboard,
  createDrive,
  getCompanyDrives,
  getApplicants,
  updateApplicationStatus,
  saveRecruiterNotes,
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
const cadreView = ref("overview"); // 'overview' | 'candidates'
const tabTransition = ref("page-slide-forward");
const searchQuery = ref("");
const driveFilter = ref("All");
const applicantStatusFilter = ref("All");
const isInitialLoading = ref(true);
const isRefreshing = ref(false);
const selectedApplicantIds = ref([]);
const isBulkUpdating = ref(false);
const avatarInput = ref(null);
const localAvatar = ref("");
const showCropModal = ref(false);
const pendingAvatarSrc = ref("");

const avatarStorageKey = computed(() => {
  const uid = company.value?.id || localStorage.getItem("user_id") || "default";
  return `skillbridge_avatar_company_${uid}`;
});

const avatarSrc = computed(
  () =>
    company.value?.profile_picture ||
    company.value?.logo_url ||
    localAvatar.value ||
    getCompanyDemoAvatar(company.value) ||
    ""
);

function applicantAvatarSrc(applicant) {
  if (!applicant) return "";
  return (
    applicant.profile_picture ||
    applicant.avatar_url ||
    applicant.student_profile_picture ||
    (applicant.student_id ? localStorage.getItem(`skillbridge_avatar_student_${applicant.student_id}`) : "") ||
    getStudentDemoAvatar(applicant) ||
    ""
  );
}

function loadStoredAvatar() {
  localAvatar.value = localStorage.getItem(avatarStorageKey.value) || "";
}

function triggerAvatarUpload() {
  avatarInput.value?.click();
}

function handleAvatarUpload(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  if (!file.type.startsWith("image/")) {
    showToast("Please select a valid image file (PNG, JPG, WebP).", "error");
    event.target.value = "";
    return;
  }
  if (file.size > 5 * 1024 * 1024) {
    showToast("Please pick an image under 5 MB.", "error");
    event.target.value = "";
    return;
  }
  const reader = new FileReader();
  reader.onload = () => {
    const dataUrl = typeof reader.result === "string" ? reader.result : "";
    if (!dataUrl) return;
    pendingAvatarSrc.value = dataUrl;
    showCropModal.value = true;
  };
  reader.readAsDataURL(file);
  event.target.value = "";
}

function saveCroppedAvatar(croppedDataUrl) {
  localAvatar.value = croppedDataUrl;
  localStorage.setItem(avatarStorageKey.value, croppedDataUrl);
  showCropModal.value = false;
  pendingAvatarSrc.value = "";
  showToast("Company profile photo updated.", "success");
}

function driveFunnel(drive) {
  const list = applicants.value.filter(
    (a) => a.drive_id === drive.id || a.drive?.id === drive.id || a.drive_title === drive.title
  );
  return {
    total: Math.max(list.length, drive.applicant_count || 0),
    shortlisted: list.filter((a) => a.status === "Shortlisted" || a.status === "Interview Scheduled").length,
    selected: list.filter((a) => a.status === "Selected").length,
  };
}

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

const candidateCountTabs = computed(() => {
  const count = (s) => applicants.value.filter((a) => a.status === s).length;
  return [
    { status: "All", label: "All Candidates", count: applicants.value.length },
    { status: "Applied", label: "Applied", count: count("Applied") },
    { status: "Shortlisted", label: "Shortlisted", count: count("Shortlisted") },
    { status: "Interview Scheduled", label: "Interviews", count: count("Interview Scheduled") },
    { status: "Selected", label: "Selected", count: count("Selected") },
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
  try {
    const [dashboard, driveResponse, applicantResponse] = await Promise.all([
      getCompanyDashboard(),
      getCompanyDrives(),
      getApplicants(),
    ]);

    if (dashboard.success) {
      company.value = dashboard.company;
      stats.value = dashboard.stats;
      loadStoredAvatar();
    }
    if (driveResponse.success) drives.value = driveResponse.drives;
    if (applicantResponse.success) applicants.value = applicantResponse.applicants;
  } finally {
    isInitialLoading.value = false;
  }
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

async function rejectApplicant(reason = "") {
  const extra = reason ? { rejection_reason: reason } : {};
  const response = await updateApplicationStatus(selectedApplicant.value.application_id, "Rejected", extra);
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
    selectedApplicant.value.status = "Rejected";
  }
}

async function saveApplicantNotes(notesText, done) {
  const appId = selectedApplicant.value?.application_id;
  if (!appId) {
    done?.();
    return;
  }
  localStorage.setItem(`skillbridge_recruiter_note_${appId}`, notesText);
  selectedApplicant.value.recruiter_notes = notesText;
  const res = await saveRecruiterNotes(appId, notesText);
  done?.();
  if (res?.success) {
    showToast("Recruiter notes saved.", "success");
  } else {
    showToast("Saved notes locally (syncs once backend /notes route is added).", "info");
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

const allVisibleSelected = computed(
  () =>
    searchedApplicants.value.length > 0 &&
    searchedApplicants.value.every((a) => selectedApplicantIds.value.includes(a.application_id))
);

function toggleSelectAll() {
  if (allVisibleSelected.value) {
    selectedApplicantIds.value = [];
  } else {
    selectedApplicantIds.value = searchedApplicants.value.map((a) => a.application_id);
  }
}

function toggleSelectApplicant(id) {
  if (selectedApplicantIds.value.includes(id)) {
    selectedApplicantIds.value = selectedApplicantIds.value.filter((item) => item !== id);
  } else {
    selectedApplicantIds.value = [...selectedApplicantIds.value, id];
  }
}

async function bulkUpdateStatus(status) {
  if (!selectedApplicantIds.value.length) return;
  isBulkUpdating.value = true;
  try {
    const results = await Promise.all(
      selectedApplicantIds.value.map((id) => updateApplicationStatus(id, status))
    );
    const okCount = results.filter((r) => r?.success).length;
    showToast(
      `Updated ${okCount} of ${results.length} candidate(s) to ${status}.`,
      okCount > 0 ? "success" : "error"
    );
    selectedApplicantIds.value = [];
    if (okCount > 0) await loadDashboard();
  } finally {
    isBulkUpdating.value = false;
  }
}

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

.cadre-avatar {
  width: 42px;
  height: 42px;
  border-radius: 999px;
  background: linear-gradient(135deg, #252b3b 0%, #4f5d75 100%);
  color: #ffffff;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  font-size: 1rem;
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
  border-color: #c8cfd9;
  background: #f9fafb;
}

.candidate-rail-item {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
}

.bulk-action-bar {
  background: rgba(239, 131, 84, 0.09);
  border: 1px solid rgba(239, 131, 84, 0.28);
}

.spin-icon {
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>
