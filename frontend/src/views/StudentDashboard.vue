<template>
  <DashboardShell
    role-label="Student"
    :page-title="currentPageTitle"
    :nav-items="navItems"
    :active-nav="activeSection"
    :user-name="student.name || 'Student'"
    :user-subtitle="student.branch ? `${student.branch} · CGPA ${student.cgpa ?? '-'}` : student.email"
    :user-avatar="avatarSrc"
    :searchable="true"
    v-model:search-value="searchQuery"
    :search-groups="searchGroups"
    search-placeholder="Search companies, drives, applications..."
    @select-search-item="handleSearchSelect"
    @update:active-nav="switchSection"
    @logout="handleLogout"
  >
    <template #topbar-actions>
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
    <input type="file" ref="avatarInput" class="d-none" accept="image/*" @change="handleAvatarUpload" />

    <Transition name="gooey-tab" mode="out-in">
      <!-- OVERVIEW: Finexy + Jobie Student Workspace -->
      <div v-if="activeSection === 'overview'" key="overview">
        <!-- Greeting Header -->
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4 stagger-item" style="--stagger-i: 0;">
          <div class="d-flex align-items-center gap-3 min-w-0">
            <ProfileAvatar
              :src="avatarSrc"
              :name="student.name || 'Student'"
              :size="56"
              :needs-photo="!avatarSrc"
            />
            <div class="min-w-0">
              <div class="d-flex align-items-center gap-2 flex-wrap">
                <h3 class="bento-greeting-title mb-1">{{ greetingPrefix }}, {{ student.name || "Student" }}</h3>
                <span
                  v-if="!avatarSrc"
                  class="badge portal-badge"
                  style="background: rgba(239, 131, 84, 0.16); color: #bf4520;"
                >
                  Photo Required
                </span>
              </div>
              <p class="bento-greeting-sub mb-0">
                Stay on top of your applications, monitor interview progress, and discover drives.
              </p>
            </div>
          </div>
          <div class="d-flex flex-wrap align-items-center gap-3 flex-shrink-0 me-md-4 pe-md-2">
            <button type="button" class="btn-pill-circle" @click="openEditProfile($event)">
              <span class="pill-body"><Pencil :size="13" /> Edit Profile</span>
              <span class="pill-orb"><ChevronRight :size="14" /></span>
            </button>
            <button type="button" class="btn-pill-circle is-coral" @click="triggerResumeUpload">
              <span class="pill-body">
                <Upload :size="13" />
                {{ student.resume_uploaded ? "Update Resume" : "Upload Resume" }}
              </span>
              <span class="pill-orb"><ChevronRight :size="14" /></span>
            </button>
          </div>
        </div>

        <!-- Right-edge docked notification drawer handle -->
        <Teleport to="body">
          <button
            type="button"
            class="notif-edge-trigger"
            aria-label="Open notifications"
            @click="showNotificationsDrawer = true"
          >
            <Bell :size="16" />
            <span v-if="unreadNotificationsCount > 0" class="notif-edge-badge">
              {{ unreadNotificationsCount > 9 ? "9+" : unreadNotificationsCount }}
            </span>
          </button>
        </Teleport>

        <!-- Initial Skeleton Placeholder -->
        <div v-if="isInitialLoading" class="row g-4 mb-4">
          <div class="col-12 col-lg-4">
            <div class="portal-card p-4 skeleton-card" style="height: 270px;"></div>
          </div>
          <div class="col-12 col-lg-4">
            <div class="kpi-bento-grid" style="height: 270px;">
              <div class="portal-card skeleton-card"></div>
              <div class="portal-card skeleton-card"></div>
              <div class="portal-card skeleton-card"></div>
              <div class="portal-card skeleton-card"></div>
            </div>
          </div>
          <div class="col-12 col-lg-4">
            <div class="portal-card p-4 skeleton-card" style="height: 270px;"></div>
          </div>
        </div>

        <template v-else>
        <!-- First-Login Quickstart Strip (#26) -->
        <Transition name="quickstart-collapse">
          <div
            v-if="applications.length === 0 && !quickstartDismissed"
            class="portal-card px-3 px-md-4 py-2 mb-4 quickstart-strip d-flex flex-wrap align-items-center justify-content-between gap-2 stagger-item"
            style="--stagger-i: 0;"
          >
            <div class="d-flex flex-wrap align-items-center gap-2 gap-md-3">
              <span class="badge bg-coral-soft portal-badge">Quickstart</span>
              <div class="quickstart-steps">
                <button
                  type="button"
                  class="quickstart-step"
                  :class="{ 'is-done': student.resume_uploaded }"
                  @click="triggerResumeUpload"
                >
                  <span class="step-num">
                    <CheckCircle2 v-if="student.resume_uploaded" :size="12" />
                    <span v-else>1</span>
                  </span>
                  <span class="step-label">Upload PDF</span>
                </button>
                <span class="step-divider" aria-hidden="true"></span>
                <button type="button" class="quickstart-step" @click="switchSection('companies')">
                  <span class="step-num">2</span>
                  <span class="step-label">Browse Drives</span>
                </button>
                <span class="step-divider" aria-hidden="true"></span>
                <button type="button" class="quickstart-step" @click="switchSection('applications')">
                  <span class="step-num">3</span>
                  <span class="step-label">Track Stages</span>
                </button>
              </div>
            </div>
            <button
              type="button"
              class="btn btn-sm p-1 text-muted border-0 bg-transparent ms-auto"
              aria-label="Dismiss quickstart"
              @click="dismissQuickstart"
            >
              <X :size="14" />
            </button>
          </div>
        </Transition>

        <!-- Upcoming Interview Strip -->
        <div
          v-if="nextInterview"
          class="portal-card p-3 px-md-4 mb-4 d-flex flex-wrap align-items-center justify-content-between gap-3 interview-strip stagger-item"
          style="--stagger-i: 0;"
        >
          <div class="d-flex align-items-center gap-3 min-w-0">
            <span class="interview-strip-icon flex-shrink-0">
              <Calendar :size="18" />
            </span>
            <div class="min-w-0">
              <div class="d-flex align-items-center gap-2 flex-wrap">
                <span class="badge bg-info-subtle text-info-emphasis portal-badge">Upcoming Interview</span>
                <span class="fw-bold text-dark text-truncate">
                  {{ nextInterview.company?.company_name }} · {{ nextInterview.drive?.title }}
                </span>
              </div>
              <div class="small text-muted d-flex flex-wrap align-items-center gap-3 mt-1">
                <span class="d-inline-flex align-items-center gap-1">
                  <Clock :size="13" />
                  {{ formatDate(nextInterview.application?.interview_date) }}
                  <template v-if="nextInterview.application?.interview_time">
                    · {{ nextInterview.application.interview_time }}
                  </template>
                </span>
                <span v-if="nextInterview.application?.interview_location" class="d-inline-flex align-items-center gap-1">
                  <MapPin :size="13" />
                  {{ nextInterview.application.interview_location }}
                </span>
              </div>
            </div>
          </div>

          <div class="d-flex align-items-center gap-2 flex-shrink-0">
            <a
              v-if="nextInterview.application?.meet_link"
              :href="nextInterview.application.meet_link"
              target="_blank"
              rel="noopener"
              class="btn btn-primary btn-sm px-3"
            >
              <Video :size="14" />
              <span>Join Meet</span>
            </a>
            <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="openApplicationDetails(nextInterview, $event)">
              View Details
            </button>
          </div>
        </div>

        <!-- Finexy Row 1: 3-Column Bento (Student Pass | 2x2 Coral-Accent KPIs | Stage Bar Chart) -->
        <div class="row g-4 mb-4 align-items-stretch">
          <!-- Col 1: Student Pass & Mini Info Tiles -->
          <div class="col-12 col-lg-4 stagger-item" style="--stagger-i: 1;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between gap-3">
              <div class="d-flex align-items-start justify-content-between gap-2">
                <div>
                  <span class="stat-label mb-1">Total Applications</span>
                  <div class="bento-big-stat">{{ stats.total || 0 }}</div>
                </div>
                <button
                  type="button"
                  class="badge portal-badge border-0"
                  :class="student.resume_uploaded ? 'resume-ok-hero cursor-pointer' : 'resume-missing-hero'"
                  :title="student.resume_uploaded ? 'Click to preview uploaded PDF resume' : 'Upload a PDF resume'"
                  @click="student.resume_uploaded ? handlePreviewResume() : triggerResumeUpload()"
                >
                  <FileCheck2 v-if="student.resume_uploaded" :size="12" />
                  <AlertCircle v-else :size="12" />
                  <span>{{ student.resume_uploaded ? "PDF Ready · View" : "No PDF" }}</span>
                </button>
              </div>

              <div class="d-flex gap-2">
                <button type="button" class="btn btn-ink btn-sm flex-fill" @click="switchSection('companies')">
                  Browse Drives
                </button>
                <button type="button" class="btn btn-outline-ink btn-sm flex-fill" @click="switchSection('applications')">
                  Track All
                </button>
              </div>

              <div class="row g-2">
                <div class="col-4 d-flex">
                  <div class="bento-subtile p-2 h-100 w-100">
                    <div class="bento-subtile-label mt-0 mb-1">Branch</div>
                    <div class="fw-bold small text-dark">{{ student.branch || "N/A" }}</div>
                  </div>
                </div>
                <div class="col-3 d-flex">
                  <div class="bento-subtile p-2 h-100 w-100">
                    <div class="bento-subtile-label mt-0 mb-1">CGPA</div>
                    <div class="fw-bold small text-dark">{{ student.cgpa ?? "N/A" }}</div>
                  </div>
                </div>
                <div class="col-5 d-flex">
                  <div class="bento-subtile p-2 h-100 w-100">
                    <div class="bento-subtile-label mt-0 mb-1">Phone</div>
                    <div class="fw-bold text-dark text-nowrap" style="font-size: 0.78rem; font-variant-numeric: tabular-nums;">
                      {{ student.contact || "N/A" }}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Col 2: 2x2 Asymmetric KPI Grid -->
          <div class="col-12 col-lg-4">
            <div class="kpi-bento-grid h-100">
              <div class="d-flex stagger-item" style="--stagger-i: 2;">
                <StatCard class="kpi-coral-hero w-100 h-100" label="Companies" :value="companies.length" :icon="Building2" />
              </div>
              <div class="d-flex stagger-item" style="--stagger-i: 3;">
                <StatCard class="w-100 h-100" label="Pending" :value="stats.pending || 0" :icon="Clock" tone="warning" />
              </div>
              <div class="d-flex stagger-item" style="--stagger-i: 4;">
                <StatCard class="w-100 h-100" label="Shortlisted" :value="stats.shortlisted || 0" :icon="Sparkles" tone="coral" />
              </div>
              <div class="d-flex stagger-item" style="--stagger-i: 5;">
                <StatCard class="w-100 h-100" label="Selected" :value="stats.selected || 0" :icon="CheckCircle2" tone="success" />
              </div>
            </div>
          </div>

          <!-- Col 3: Interactive Circular Donut Chart -->
          <div class="col-12 col-lg-4 stagger-item" style="--stagger-i: 3;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between gap-2">
              <div class="d-flex justify-content-between align-items-center">
                <div>
                  <h6 class="section-title mb-0">Application Stages</h6>
                  <span class="text-muted" style="font-size: 0.72rem;">Hover a slice for details</span>
                </div>
                <span class="badge bg-light text-secondary border portal-badge">{{ applications.length }} Total</span>
              </div>

              <div class="d-flex align-items-center gap-3 my-1">
                <svg
                  width="116"
                  height="116"
                  viewBox="0 0 100 100"
                  class="flex-shrink-0 stage-donut-svg"
                  @mouseleave="hoveredStage = null"
                >
                  <circle
                    cx="50"
                    cy="50"
                    r="36"
                    fill="none"
                    :stroke="applications.length === 0 ? '#cbd5e1' : '#dfe3ea'"
                    :stroke-width="applications.length === 0 ? 7 : 10"
                    :stroke-dasharray="applications.length === 0 ? '4 4' : undefined"
                  />
                  <!-- Visible animated arcs (pointer-events: none so stroke-width change never jitters hit-testing) -->
                  <circle
                    v-for="seg in donutSegments"
                    :key="`arc-${seg.label}`"
                    cx="50"
                    cy="50"
                    r="36"
                    fill="none"
                    :stroke="seg.color"
                    :stroke-width="hoveredStage === seg.label ? 13 : 10"
                    stroke-linecap="butt"
                    :stroke-dasharray="`${seg.dash} ${226.19 - seg.dash}`"
                    :stroke-dashoffset="seg.offset"
                    transform="rotate(-90 50 50)"
                    class="stage-donut-arc"
                    :style="{ opacity: hoveredStage && hoveredStage !== seg.label ? 0.35 : 1 }"
                  />
                  <!-- Fixed-size invisible hit targets for rock-solid smooth hover -->
                  <circle
                    v-for="seg in donutSegments"
                    :key="`hit-${seg.label}`"
                    cx="50"
                    cy="50"
                    r="36"
                    fill="none"
                    stroke="transparent"
                    stroke-width="18"
                    stroke-linecap="butt"
                    :stroke-dasharray="`${seg.dash} ${226.19 - seg.dash}`"
                    :stroke-dashoffset="seg.offset"
                    transform="rotate(-90 50 50)"
                    class="stage-donut-hit"
                    @mouseenter="hoveredStage = seg.label"
                    @click="inspectStage(seg.status)"
                  />
                  <template v-if="applications.length === 0">
                    <text
                      x="50"
                      y="47"
                      text-anchor="middle"
                      fill="#64748b"
                      font-size="7"
                      font-weight="600"
                      style="pointer-events: none;"
                    >
                      No applications
                    </text>
                    <text
                      x="50"
                      y="57"
                      text-anchor="middle"
                      fill="#64748b"
                      font-size="7"
                      font-weight="600"
                      style="pointer-events: none;"
                    >
                      yet
                    </text>
                  </template>
                  <template v-else>
                    <text
                      x="50"
                      y="48"
                      text-anchor="middle"
                      fill="#1E293B"
                      font-size="17"
                      font-weight="800"
                      style="pointer-events: none;"
                    >
                      {{ activeStageInfo ? activeStageInfo.count : applications.length }}
                    </text>
                    <text
                      x="50"
                      y="61"
                      text-anchor="middle"
                      fill="#64748B"
                      font-size="7.5"
                      font-weight="600"
                      style="pointer-events: none;"
                    >
                      {{ activeStageInfo ? activeStageInfo.label : "Total" }}
                    </text>
                  </template>
                </svg>

                <div class="d-flex flex-column gap-1 flex-grow-1 min-w-0">
                  <button
                    v-for="stage in studentStageBreakdown"
                    :key="`leg-${stage.label}`"
                    type="button"
                    class="stage-legend-row"
                    :class="{ 'is-active': hoveredStage === stage.label }"
                    @mouseenter="hoveredStage = stage.label"
                    @mouseleave="hoveredStage = null"
                    @click="inspectStage(stage.status)"
                  >
                    <span class="d-inline-flex align-items-center gap-2 min-w-0">
                      <span class="bento-dot" :style="{ backgroundColor: stage.color }"></span>
                      <span class="text-truncate">{{ stage.label }}</span>
                    </span>
                    <span class="fw-bold ms-2 flex-shrink-0">{{ stage.count }}</span>
                  </button>
                </div>
              </div>

              <div class="stage-hover-tip">
                <span v-if="activeStageInfo" class="text-truncate d-block w-100">
                  <strong class="text-dark">{{ activeStageInfo.label }} ({{ activeStageInfo.pct }}%):</strong>
                  <span class="ms-1">{{ activeStageInfo.detail }}</span>
                </span>
                <span v-else class="text-truncate d-block w-100">
                  Hover any segment or label for stage details.
                </span>
              </div>
            </div>
          </div>
        </div>

        <!-- Finexy + Jobie Row 2: Featured Companies (Left) + Recent Applications Table (Right) -->
        <div class="row g-4 align-items-stretch">
          <div class="col-12 col-lg-5">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column stagger-item" style="--stagger-i: 4;">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Featured Companies</h6>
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

              <div v-else class="row g-3 flex-grow-1">
                <div
                  v-for="(companyItem, idx) in filteredCompanies.slice(0, 2)"
                  :key="companyItem.company?.id || companyItem.company?.company_name"
                  class="d-flex stagger-item"
                  :class="filteredCompanies.length === 1 ? 'col-12' : 'col-12 col-sm-6'"
                  :style="{ '--stagger-i': idx + 2 }"
                >
                  <CompanyOrganicCard class="w-100" :company-item="companyItem" @open="openCompanyDrives" />
                </div>
              </div>
            </div>
          </div>

          <div class="col-12 col-lg-7">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column stagger-item" style="--stagger-i: 5;">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Recent Applications</h6>
                <button type="button" class="btn btn-outline-ink btn-sm" @click="switchSection('applications')">
                  View All ({{ applications.length }})
                </button>
              </div>
              <div v-if="applications.length === 0" class="text-muted small py-4 text-center">
                No applications yet. Open any company to apply.
              </div>
              <div v-else class="table-responsive">
                <table class="table portal-table table-hover align-middle">
                  <thead>
                    <tr>
                      <th>Role</th>
                      <th>Company</th>
                      <th>Status</th>
                      <th>Applied</th>
                      <th class="text-end">View</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="app in applications.slice(0, 4)" :key="`mini-app-${app.id}`">
                      <td class="fw-semibold">{{ app.drive?.title || "N/A" }}</td>
                      <td class="text-muted">{{ app.company?.company_name || "N/A" }}</td>
                      <td><StatusBadge :status="app.application?.status" /></td>
                      <td class="text-muted small">{{ formatDate(app.application?.applied_date) }}</td>
                      <td class="text-end">
                        <button @click="openApplicationDetails(app, $event)" class="btn btn-sm btn-outline-ink">
                          <Eye :size="13" />
                        </button>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
        </template>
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
      :avatar-src="avatarSrc"
      :origin-rect="editOriginRect"
      @close="showEditModal = false"
      @save="saveProfile"
      @upload-avatar="triggerAvatarUpload"
    />

    <ApplicationDetailsModal
      :visible="showAppModal"
      :origin-rect="appOriginRect"
      :selectedApp="selectedApp"
      @close="showAppModal = false"
    />

    <PixelChatbot />

    <CelebrationModal
      :visible="showCelebration"
      :status="celebrationTarget?.status || 'Shortlisted'"
      :company-name="celebrationTarget?.companyName || ''"
      :drive-title="celebrationTarget?.driveTitle || ''"
      @close="showCelebration = false"
      @inspect="inspectCelebratedApp"
    />

    <AvatarCropModal
      :visible="showCropModal"
      :image-src="pendingAvatarSrc"
      @close="showCropModal = false"
      @save="saveCroppedAvatar"
    />

    <NotificationDrawer
      :visible="showNotificationsDrawer"
      :notifications="notifications"
      @close="showNotificationsDrawer = false"
      @select="handleNotificationSelect"
      @mark-all-read="handleMarkAllNotificationsRead"
    />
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
  Clock,
  Sparkles,
  CheckCircle2,
  Building2,
  Eye,
  ChevronRight,
  Calendar,
  MapPin,
  Video,
  X,
  Bell,
} from "lucide-vue-next";

import DashboardShell from "../components/ui/DashboardShell.vue";
import ProfileAvatar from "../components/ui/ProfileAvatar.vue";
import AvatarCropModal from "../components/ui/AvatarCropModal.vue";
import StatCard from "../components/ui/StatCard.vue";
import StatusBadge from "../components/ui/StatusBadge.vue";
import EmptyState from "../components/ui/EmptyState.vue";
import CompanyOrganicCard from "../components/ui/CompanyOrganicCard.vue";
import PixelChatbot from "../components/ui/PixelChatbot.vue";
import CelebrationModal from "../components/ui/CelebrationModal.vue";
import CompanyDrivesModal from "../components/modals/studentDashboard/CompanyDrivesModal.vue";
import EditProfileModal from "../components/modals/studentDashboard/EditProfileModal.vue";
import ApplicationDetailsModal from "../components/modals/studentDashboard/ApplicationDetailsModal.vue";
import NotificationDrawer from "../components/modals/studentDashboard/NotificationDrawer.vue";

import { useToast } from "../composables/useToast";
import { getStudentDemoAvatar } from "../utils/demoAvatars";
import { logout } from "../services/logout";
import {
  getStudentDashboard,
  getStudentDrives,
  getStudentApplications,
  getStudentNotifications,
  markNotificationRead,
  markAllNotificationsRead,
  markCelebrationSeen,
  previewStudentResume,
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
const notifications = ref([]);
const showNotificationsDrawer = ref(false);
const unreadNotificationsCount = computed(() => notifications.value.filter((n) => !n.is_read).length);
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

const hoveredStage = ref(null);

const studentStageBreakdown = computed(() => {
  const total = applications.value.length || 1;
  const byStatus = (status) => applications.value.filter((a) => a.application?.status === status);
  const summarize = (list, fallback) => {
    if (!list.length) return fallback;
    const names = list.slice(0, 2).map((a) => a.company?.company_name || a.drive?.title).filter(Boolean);
    return list.length > 2 ? `${names.join(", ")} +${list.length - 2} more` : names.join(", ");
  };

  const pendingList = byStatus("Applied");
  const shortlistedList = byStatus("Shortlisted");
  const interviewList = byStatus("Interview Scheduled");
  const selectedList = byStatus("Selected");

  const items = [
    { label: "Pending", status: "Applied", list: pendingList, color: "#FBBF24", empty: "Awaiting initial review" },
    { label: "Shortlisted", status: "Shortlisted", list: shortlistedList, color: "#EF8354", empty: "None shortlisted yet" },
    { label: "Interview", status: "Interview Scheduled", list: interviewList, color: "#38BDF8", empty: "No interviews scheduled" },
    { label: "Selected", status: "Selected", list: selectedList, color: "#34D399", empty: "No offers yet" },
  ];

  return items.map((item) => ({
    label: item.label,
    status: item.status,
    count: item.list.length,
    pct: applications.value.length ? Math.round((item.list.length / total) * 100) : 0,
    color: item.color,
    detail: summarize(item.list, item.empty),
  }));
});

const donutSegments = computed(() => {
  const circ = 226.19;
  const totalCount = studentStageBreakdown.value.reduce((acc, s) => acc + s.count, 0);
  if (!totalCount) return [];
  let accumulated = 0;
  return studentStageBreakdown.value
    .filter((s) => s.count > 0)
    .map((s) => {
      const dash = (s.count / totalCount) * circ;
      const offset = -accumulated;
      accumulated += dash;
      return { ...s, dash, offset };
    });
});

const activeStageInfo = computed(
  () => studentStageBreakdown.value.find((s) => s.label === hoveredStage.value) || null
);

function inspectStage(status) {
  appStatusFilter.value = status;
  switchSection("applications");
}
const appStatusFilter = ref("All");
const isInitialLoading = ref(true);
const isRefreshing = ref(false);
const avatarInput = ref(null);
const localAvatar = ref("");
const showCropModal = ref(false);
const pendingAvatarSrc = ref("");

const avatarStorageKey = computed(() => {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  return `skillbridge_avatar_student_${uid}`;
});

const avatarSrc = computed(
  () =>
    student.value?.profile_picture ||
    student.value?.avatar_url ||
    localAvatar.value ||
    getStudentDemoAvatar(student.value) ||
    ""
);

const quickstartDismissed = ref(false);

function loadQuickstartState() {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  quickstartDismissed.value = localStorage.getItem(`skillbridge_quickstart_dismissed_${uid}`) === "1";
}

function dismissQuickstart() {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  quickstartDismissed.value = true;
  localStorage.setItem(`skillbridge_quickstart_dismissed_${uid}`, "1");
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
  showToast("Profile photo updated.", "success");
}

const nextInterview = computed(() => {
  const scheduled = applications.value.filter(
    (a) => a.application?.status === "Interview Scheduled" && a.application?.interview_date
  );
  if (!scheduled.length) return null;
  return [...scheduled].sort(
    (a, b) => new Date(a.application.interview_date) - new Date(b.application.interview_date)
  )[0];
});
const resumeInput = ref(null);
const selectedApp = ref(null);
const showEditModal = ref(false);
const editOriginRect = ref(null);
const showCompanyModal = ref(false);
const companyOriginRect = ref(null);
const showAppModal = ref(false);
const appOriginRect = ref(null);
const showCelebration = ref(false);
const celebrationTarget = ref(null);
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
  try {
    const [dashboard, drives, applicationResponse, notifResponse] = await Promise.all([
      getStudentDashboard(),
      getStudentDrives(),
      getStudentApplications(),
      getStudentNotifications(),
    ]);

    if (dashboard?.success) {
      student.value = dashboard.student || {};
      stats.value = dashboard.stats || {};
      loadStoredAvatar();
      loadQuickstartState();
    }
    if (drives?.success) companies.value = drives.companies || [];
    if (applicationResponse?.success) {
      applications.value = applicationResponse.applications || [];
      checkCelebrationMilestone();
    }
    if (notifResponse?.success && Array.isArray(notifResponse.notifications)) {
      notifications.value = notifResponse.notifications;
    } else {
      notifications.value = buildFallbackNotifications();
    }
  } finally {
    isInitialLoading.value = false;
  }
}

function getFallbackReadSet() {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  try {
    const raw = JSON.parse(localStorage.getItem(`skillbridge_notif_read_${uid}`) || "[]");
    return new Set(Array.isArray(raw) ? raw : []);
  } catch {
    return new Set();
  }
}

function saveFallbackReadSet(set) {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  localStorage.setItem(`skillbridge_notif_read_${uid}`, JSON.stringify([...set]));
}

function buildFallbackNotifications() {
  const readSet = getFallbackReadSet();
  const list = [];

  if (student.value && student.value.resume_uploaded === false) {
    const id = "sys-resume";
    list.push({
      id,
      title: "Resume Required",
      message: "Upload your PDF resume to unlock applications for campus drives.",
      category: "system",
      reference_type: "resume",
      reference_id: null,
      is_read: readSet.has(id),
      created_at: new Date().toISOString(),
    });
  }

  for (const app of applications.value) {
    const status = app.application?.status;
    const company = app.company?.company_name || "Company";
    const role = app.drive?.title || "Placement Drive";
    if (status === "Interview Scheduled") {
      const id = `app-interview-${app.id}`;
      list.push({
        id,
        title: "Interview Scheduled",
        message: `${company} · ${role} on ${formatDate(app.application?.interview_date)}${app.application?.interview_time ? ` at ${app.application.interview_time}` : ""}`,
        category: "interview",
        reference_type: "application",
        reference_id: app.id,
        is_read: readSet.has(id),
        created_at: app.application?.applied_date || new Date().toISOString(),
      });
    } else if (["Shortlisted", "Selected", "Rejected"].includes(status)) {
      const id = `app-status-${app.id}-${status}`;
      list.push({
        id,
        title: `Application ${status}`,
        message: `${company} · ${role}`,
        category: "status",
        reference_type: "application",
        reference_id: app.id,
        is_read: readSet.has(id),
        created_at: app.application?.applied_date || new Date().toISOString(),
      });
    }
  }

  for (const c of companies.value) {
    for (const d of c.drives || []) {
      const alreadyApplied = applications.value.some((a) => a.drive?.id === d.id);
      if (!alreadyApplied && d.is_eligible !== false) {
        const id = `drive-open-${d.id}`;
        list.push({
          id,
          title: "Open Eligible Drive",
          message: `${c.company?.company_name || "Company"} · ${d.title} (${d.package} LPA)`,
          category: "drive",
          reference_type: "drive",
          reference_id: c.company?.id || d.id,
          is_read: readSet.has(id),
          created_at: d.application_deadline || new Date().toISOString(),
        });
      }
    }
  }

  return list;
}

async function handleNotificationSelect(item) {
  if (!item.is_read) {
    item.is_read = true;
    if (typeof item.id === "number") {
      await markNotificationRead(item.id);
    } else {
      const set = getFallbackReadSet();
      set.add(item.id);
      saveFallbackReadSet(set);
    }
  }

  showNotificationsDrawer.value = false;

  if (item.reference_type === "resume") {
    triggerResumeUpload();
  } else if (item.reference_type === "application" && item.reference_id) {
    const match = applications.value.find((a) => a.id === item.reference_id || a.application?.id === item.reference_id);
    if (match) openApplicationDetails(match);
  } else if (item.reference_type === "drive" && item.reference_id) {
    const match = companies.value.find(
      (c) => c.company?.id === item.reference_id || (c.drives || []).some((d) => d.id === item.reference_id)
    );
    if (match) openCompanyDrives(match);
  }
}

async function handleMarkAllNotificationsRead() {
  const hasServerItems = notifications.value.some((n) => typeof n.id === "number");
  notifications.value.forEach((n) => {
    n.is_read = true;
  });
  if (hasServerItems) {
    await markAllNotificationsRead();
  } else {
    const set = getFallbackReadSet();
    notifications.value.forEach((n) => set.add(n.id));
    saveFallbackReadSet(set);
  }
}

function checkCelebrationMilestone() {
  const uid = student.value?.id || localStorage.getItem("user_id") || "default";
  const storageKey = `skillbridge_celebrated_${uid}`;
  let seen = [];
  try {
    seen = JSON.parse(localStorage.getItem(storageKey) || "[]");
    if (!Array.isArray(seen)) seen = [];
  } catch {
    seen = [];
  }

  const milestones = applications.value
    .filter((a) => ["Selected", "Shortlisted"].includes(a.application?.status))
    .sort((a, b) => (a.application?.status === "Selected" ? -1 : 1) - (b.application?.status === "Selected" ? -1 : 1));

  const nextNew = milestones.find((a) => {
    if (typeof a.application?.celebration_seen === "boolean") {
      return !a.application.celebration_seen;
    }
    const key = `${a.id}:${a.application?.status}`;
    return !seen.includes(key);
  });

  if (nextNew) {
    const updated = new Set(seen);
    milestones.forEach((a) => updated.add(`${a.id}:${a.application?.status}`));
    localStorage.setItem(storageKey, JSON.stringify([...updated]));

    if (typeof nextNew.application?.celebration_seen === "boolean") {
      nextNew.application.celebration_seen = true;
      markCelebrationSeen(nextNew.id);
    }

    celebrationTarget.value = {
      app: nextNew,
      status: nextNew.application?.status,
      companyName: nextNew.company?.company_name || "A company",
      driveTitle: nextNew.drive?.title || "Placement Drive",
    };
    showCelebration.value = true;
  }
}

async function handlePreviewResume() {
  const res = await previewStudentResume();
  if (!res?.success) {
    showToast("Resume preview endpoint not available yet on server.", "info");
  }
}

function inspectCelebratedApp() {
  const targetApp = celebrationTarget.value?.app;
  showCelebration.value = false;
  if (targetApp) {
    selectedApp.value = targetApp;
    appOriginRect.value = null;
    showAppModal.value = true;
  }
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
.stage-donut-arc {
  pointer-events: none;
  transition: stroke-width 0.22s ease-out, opacity 0.2s ease;
}

.stage-donut-hit {
  cursor: pointer;
  pointer-events: stroke;
}

.stage-legend-row {
  width: 100%;
  border: 1px solid transparent;
  background: transparent;
  color: #475569;
  font-size: 0.76rem;
  padding: 0.28rem 0.5rem;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  cursor: pointer;
  transition: background-color 0.16s ease, border-color 0.16s ease, color 0.16s ease;
}

.stage-legend-row:hover,
.stage-legend-row.is-active {
  background: #ebedf2;
  border-color: #d5dbe4;
  color: #1e293b;
}

.kpi-bento-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  grid-template-rows: repeat(2, minmax(0, 1fr));
  gap: 1rem;
}

.interview-strip {
  border-left: 3px solid #38BDF8;
}

.quickstart-steps {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.45rem;
}

.quickstart-step {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.28rem 0.68rem;
  border-radius: 999px;
  border: 1px solid rgba(30, 41, 59, 0.1);
  background: rgba(255, 255, 255, 0.3);
  color: #1e293b;
  font-size: 0.76rem;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.16s ease, border-color 0.16s ease;
}

.quickstart-step:hover {
  transform: translateY(-1px);
  background: rgba(255, 255, 255, 0.65);
  border-color: rgba(239, 131, 84, 0.45);
}

.quickstart-step.is-done {
  border-color: rgba(16, 185, 129, 0.35);
  background: rgba(16, 185, 129, 0.12);
  color: #065f46;
}

.step-num {
  width: 17px;
  height: 17px;
  border-radius: 999px;
  background: rgba(30, 41, 59, 0.08);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.68rem;
  font-weight: 700;
}

.step-divider {
  width: 16px;
  height: 1px;
  background: rgba(100, 116, 139, 0.35);
}

.quickstart-collapse-enter-active,
.quickstart-collapse-leave-active {
  transition: opacity 0.24s ease, transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
}

.quickstart-collapse-enter-from,
.quickstart-collapse-leave-to {
  opacity: 0;
  transform: translateY(-8px) scale(0.985);
}

.interview-strip-icon {
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background: rgba(56, 189, 248, 0.14);
  color: #0284C7;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.skeleton-card {
  position: relative;
  overflow: hidden;
  background: rgba(255, 255, 255, 0.72);
}

.skeleton-card::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.65), transparent);
  transform: translateX(-100%);
  animation: skeletonShimmer 1.3s ease-in-out infinite;
}

@keyframes skeletonShimmer {
  100% {
    transform: translateX(100%);
  }
}

.stage-hover-tip {
  font-size: 0.73rem;
  color: #5b677a;
  background: #ebedf2;
  border: 1px solid #dde1e8;
  border-radius: 8px;
  padding: 0 0.65rem;
  height: 34px;
  display: flex;
  align-items: center;
  overflow: hidden;
}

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
  background-color: rgba(16, 185, 129, 0.18);
  color: #6EE7B7;
  border: 1px solid rgba(16, 185, 129, 0.32);
}

.resume-missing-hero {
  background-color: rgba(245, 158, 11, 0.18);
  color: #FCD34D;
  border: 1px solid rgba(245, 158, 11, 0.32);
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
