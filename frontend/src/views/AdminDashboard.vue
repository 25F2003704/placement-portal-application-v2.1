<template>
  <DashboardShell
    role-label="Admin"
    :page-title="currentPageTitle"
    :nav-items="navItems"
    :active-nav="activeTab"
    :user-name="'Administrator'"
    :user-subtitle="admin.email || 'admin@skillbridge'"
    :searchable="true"
    v-model:search-value="searchQuery"
    :search-groups="searchGroups"
    search-placeholder="Search companies, students, drives..."
    @select-search-item="handleSearchSelect"
    @update:active-nav="switchTab"
    @logout="handleLogout"
  >
    <template #topbar-actions>
      <button type="button" class="btn btn-primary btn-sm text-nowrap" :disabled="exportingSummary" @click="handleExportSummary">
        <FileSpreadsheet :size="14" />
        <span>{{ exportingSummary ? "Exporting..." : "Export Summary CSV" }}</span>
      </button>
      <button v-if="summaryDownloadFile" type="button" class="btn btn-success btn-sm fw-semibold text-nowrap" @click="handleDownloadSummary">
        <Download :size="14" />
        <span>Download CSV</span>
      </button>
    </template>

    <Transition name="gooey-tab" mode="out-in">
      <!-- OVERVIEW: DigiAssetTrack + Dark Analytics + Finexy Bento -->
      <div v-if="activeTab === 'overview'" key="overview">
        <!-- Greeting Header -->
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4 stagger-item" style="--stagger-i: 0;">
          <div class="min-w-0">
            <h3 class="bento-greeting-title mb-1">Placement Cell Command</h3>
            <p class="bento-greeting-sub mb-0">
              {{ admin.email || "admin@skillbridge" }} ·
              <span class="text-coral fw-semibold">{{ pendingCompanies.length + pendingDrives.length }} pending approvals</span>
            </p>
          </div>
          <div class="d-flex flex-wrap gap-2 flex-shrink-0">
            <button type="button" class="btn btn-primary btn-sm px-3 py-2 text-nowrap" @click="switchTab('companies')">
              <Building2 :size="14" />
              <span>Companies ({{ pendingCompanies.length }})</span>
            </button>
            <button type="button" class="btn btn-outline-ink btn-sm px-3 py-2 text-nowrap" @click="switchTab('drives')">
              <Briefcase :size="14" />
              <span>Drives ({{ pendingDrives.length }})</span>
            </button>
          </div>
        </div>

        <!-- Initial Skeleton Placeholder -->
        <div v-if="isInitialLoading" class="d-flex flex-column gap-4 mb-4">
          <div class="row g-4">
            <div class="col-12 col-lg-7">
              <div class="portal-card p-4 skeleton-card" style="height: 250px;"></div>
            </div>
            <div class="col-12 col-lg-5">
              <div class="portal-card p-4 skeleton-card" style="height: 250px;"></div>
            </div>
          </div>
          <div class="row g-4">
            <div class="col-12 col-md-6">
              <div class="portal-card p-4 skeleton-card" style="height: 112px;"></div>
            </div>
            <div class="col-12 col-md-6">
              <div class="portal-card p-4 skeleton-card" style="height: 112px;"></div>
            </div>
          </div>
        </div>

        <template v-else>
        <!-- Bento Row 1: Portal Hub (Left) + Needs Attention Queue (Right) -->
        <div class="row g-4 mb-4 align-items-stretch">
          <div class="col-12 col-lg-7 stagger-item" style="--stagger-i: 1;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column justify-content-between gap-3">
              <div class="d-flex flex-wrap align-items-start justify-content-between gap-3">
                <div>
                  <span class="stat-label mb-1">Application Register</span>
                  <div class="d-flex align-items-baseline gap-2">
                    <span class="bento-big-stat">{{ stats.total_applications || 0 }}</span>
                    <span class="small text-muted">total applications tracked</span>
                  </div>
                </div>
                <div class="d-flex gap-4 text-end">
                  <div>
                    <div class="fw-bold text-dark">{{ stats.total_drives || 0 }}</div>
                    <div class="text-muted" style="font-size: 0.72rem;">drives</div>
                  </div>
                  <div>
                    <div class="fw-bold text-dark">{{ conversionRate }}%</div>
                    <div class="text-muted" style="font-size: 0.72rem;">progressed</div>
                  </div>
                </div>
              </div>

              <div class="bento-subtile-grid">
                <div class="bento-subtile" role="button" tabindex="0" @click="switchTab('students')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ stats.total_students || 0 }}</span>
                    <span class="bento-dot" style="background-color: #94A3B8;"></span>
                  </div>
                  <div class="bento-subtile-label">Students</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="switchTab('companies')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ stats.total_companies || 0 }}</span>
                    <span class="bento-dot" style="background-color: #EF8354;"></span>
                  </div>
                  <div class="bento-subtile-label">Companies</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="switchTab('drives')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ stats.total_drives || 0 }}</span>
                    <span class="bento-dot" style="background-color: #34D399;"></span>
                  </div>
                  <div class="bento-subtile-label">Drives</div>
                </div>
                <div class="bento-subtile" role="button" tabindex="0" @click="switchTab('companies')">
                  <div class="d-flex align-items-center justify-content-between mb-1">
                    <span class="bento-subtile-val">{{ pendingCompanies.length + pendingDrives.length }}</span>
                    <span class="bento-dot" style="background-color: #FBBF24;"></span>
                  </div>
                  <div class="bento-subtile-label">Pending</div>
                </div>
              </div>

              <div class="bento-multiseg-bar">
                <div
                  v-for="stage in pipelineBreakdown"
                  :key="`seg-${stage.label}`"
                  class="bento-multiseg-fill"
                  :style="{ width: `${stage.pct}%`, backgroundColor: stage.color }"
                ></div>
              </div>
            </div>
          </div>

          <div class="col-12 col-lg-5 stagger-item" style="--stagger-i: 2;">
            <div class="portal-card p-3 p-md-4 h-100 d-flex flex-column">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Needs Attention</h6>
                <span class="badge bg-coral-soft portal-badge">
                  {{ pendingCompanies.length + pendingDrives.length }} Actionable
                </span>
              </div>

              <div v-if="pendingCompanies.length === 0 && pendingDrives.length === 0" class="text-center py-4 my-auto text-muted small">
                <CheckCircle2 :size="24" class="text-success mb-2" />
                <div class="fw-semibold text-dark">All caught up</div>
                <div>No companies or drives waiting for approval right now.</div>
              </div>

              <div v-else class="d-flex flex-column gap-2">
                <div
                  v-for="company in pendingCompanies.slice(0, 3)"
                  :key="`pc-${company.id}`"
                  class="approval-item d-flex align-items-center justify-content-between gap-2"
                >
                  <div class="min-w-0">
                    <div class="d-flex align-items-center gap-2 min-w-0">
                      <span class="badge bg-light text-secondary border flex-shrink-0" style="font-size: 0.68rem;">Company</span>
                      <strong class="small text-truncate">{{ company.company_name }}</strong>
                      <span v-if="company.industry" class="text-muted text-truncate" style="font-size: 0.72rem;">
                        · {{ company.industry }}
                      </span>
                    </div>
                    <div class="d-flex flex-wrap align-items-center gap-2 text-muted" style="font-size: 0.72rem;">
                      <span v-if="company.hr_name">HR: {{ company.hr_name }}</span>
                      <a
                        v-if="company.website"
                        :href="/^https?:\/\//i.test(company.website) ? company.website : `https://${company.website}`"
                        target="_blank"
                        rel="noopener"
                        class="text-coral text-decoration-none fw-medium text-truncate"
                        style="max-width: 190px;"
                      >
                        {{ company.website }}
                      </a>
                      <span v-else-if="company.email" class="text-truncate">{{ company.email }}</span>
                    </div>
                  </div>
                  <div class="d-flex gap-1 flex-shrink-0">
                    <button
                      type="button"
                      class="btn btn-success btn-sm"
                      title="Approve company"
                      :aria-label="`Approve ${company.company_name}`"
                      @click="approve(company.id)"
                    >
                      <Check :size="13" />
                    </button>
                    <button
                      type="button"
                      class="btn btn-outline-danger btn-sm"
                      title="Reject company"
                      :aria-label="`Reject ${company.company_name}`"
                      @click="reject(company.id)"
                    >
                      <X :size="13" />
                    </button>
                  </div>
                </div>

                <div
                  v-for="item in pendingDrives.slice(0, 3)"
                  :key="`pd-${item.drive.id}`"
                  class="approval-item d-flex align-items-center justify-content-between gap-2"
                >
                  <div class="min-w-0">
                    <div class="d-flex align-items-center gap-2 min-w-0">
                      <span class="badge bg-coral-soft flex-shrink-0" style="font-size: 0.68rem;">Drive</span>
                      <strong class="small text-truncate">{{ item.drive.title }}</strong>
                    </div>
                    <div v-if="item.company?.company_name" class="text-muted text-truncate" style="font-size: 0.72rem;">
                      {{ item.company.company_name }}
                    </div>
                  </div>
                  <div class="d-flex gap-1 flex-shrink-0">
                    <button
                      type="button"
                      class="btn btn-success btn-sm"
                      title="Approve drive"
                      :aria-label="`Approve ${item.drive.title}`"
                      @click="approveDriveAction(item.drive.id)"
                    >
                      <Check :size="13" />
                    </button>
                    <button
                      type="button"
                      class="btn btn-outline-danger btn-sm"
                      title="Reject drive"
                      :aria-label="`Reject ${item.drive.title}`"
                      @click="rejectDriveAction(item.drive.id)"
                    >
                      <X :size="13" />
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- DigiAssetTrack Middle Strip: Dual Verification & Portal Health Cards -->
        <div class="row g-4 mb-4 align-items-stretch">
          <div class="col-12 col-md-6 stagger-item" style="--stagger-i: 3;">
            <div class="portal-card p-3 p-md-4 d-flex align-items-center gap-3 h-100">
              <svg width="64" height="64" viewBox="0 0 80 80" class="flex-shrink-0">
                <circle cx="40" cy="40" r="32" fill="none" stroke="#dfe3ea" stroke-width="8" />
                <circle
                  cx="40"
                  cy="40"
                  r="32"
                  fill="none"
                  stroke="#059669"
                  stroke-width="8"
                  stroke-linecap="round"
                  :stroke-dasharray="201.06"
                  :stroke-dashoffset="201.06 * (1 - conversionRate / 100)"
                  transform="rotate(-90 40 40)"
                  style="transition: stroke-dashoffset 0.7s cubic-bezier(0.34, 1.56, 0.64, 1);"
                />
                <text x="40" y="45" text-anchor="middle" fill="#1E293B" font-size="14" font-weight="700">
                  {{ conversionRate }}%
                </text>
              </svg>
              <div class="min-w-0">
                <div class="text-muted small">Placement Conversion</div>
                <div class="fw-bold text-dark">Active Screening &amp; Offers</div>
                <div class="text-muted" style="font-size: 0.76rem;">
                  {{ conversionRate }}% of {{ applications.length }} applications progressed beyond Applied
                </div>
              </div>
            </div>
          </div>

          <div class="col-12 col-md-6 stagger-item" style="--stagger-i: 4;">
            <div class="portal-card p-3 p-md-4 d-flex flex-wrap align-items-center justify-content-between gap-3 h-100">
              <div class="d-flex align-items-center gap-2">
                <span class="badge portal-badge" style="background: rgba(16, 185, 129, 0.14); color: #047857;">
                  <CheckCircle2 :size="13" />
                  <span>{{ pendingCompanies.length + pendingDrives.length === 0 ? "Queue Clear" : "Action Needed" }}</span>
                </span>
                <span class="fw-bold small text-dark">Governance &amp; Audit</span>
              </div>
              <div class="text-muted small">
                {{ stats.total_students || 0 }} students · {{ stats.total_companies || 0 }} companies · {{ stats.total_drives || 0 }} drives
              </div>
            </div>
          </div>
        </div>

        <!-- DigiAssetTrack Bottom 3-Column Analytics Row -->
        <div class="row g-4 align-items-stretch">
          <!-- Col 1: Where Applications Stand (Donut + Legend) -->
          <div class="col-12 col-lg-4 stagger-item" style="--stagger-i: 4;">
            <div class="portal-card p-3 p-md-4 h-100">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Where Applications Stand</h6>
                <span class="small text-muted">{{ applications.length }} Total</span>
              </div>
              <div class="d-flex align-items-center gap-3">
                <svg width="108" height="108" viewBox="0 0 80 80" class="flex-shrink-0">
                  <circle cx="40" cy="40" r="30" fill="none" stroke="#dfe3ea" stroke-width="10" />
                  <circle
                    cx="40"
                    cy="40"
                    r="30"
                    fill="none"
                    stroke="#EF8354"
                    stroke-width="10"
                    stroke-linecap="round"
                    :stroke-dasharray="188.5"
                    :stroke-dashoffset="188.5 * (1 - conversionRate / 100)"
                    transform="rotate(-90 40 40)"
                  />
                  <text x="40" y="38" text-anchor="middle" fill="#1E293B" font-size="13" font-weight="800">
                    {{ applications.length }}
                  </text>
                  <text x="40" y="50" text-anchor="middle" fill="#64748B" font-size="7" font-weight="600">
                    apps
                  </text>
                </svg>
                <div class="d-flex flex-column gap-1 flex-grow-1 min-w-0">
                  <div
                    v-for="stage in pipelineBreakdown"
                    :key="`leg-${stage.label}`"
                    class="d-flex align-items-center justify-content-between small"
                  >
                    <span class="d-inline-flex align-items-center gap-2 text-truncate">
                      <span class="bento-dot" :style="{ backgroundColor: stage.color }"></span>
                      <span class="text-dark text-truncate">{{ stage.label }}</span>
                    </span>
                    <strong class="text-dark ms-2">{{ stage.count }}</strong>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Col 2: By Stage (Horizontal Breakdown Bars) -->
          <div class="col-12 col-lg-4 stagger-item" style="--stagger-i: 5;">
            <div class="portal-card p-3 p-md-4 h-100">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">By Stage</h6>
                <span class="small text-muted">Share %</span>
              </div>
              <div class="d-flex flex-column gap-2">
                <div v-for="stage in pipelineBreakdown" :key="stage.label">
                  <div class="d-flex justify-content-between small mb-1">
                    <span class="fw-semibold text-dark">{{ stage.label }}</span>
                    <span class="text-muted">{{ stage.count }} ({{ stage.pct }}%)</span>
                  </div>
                  <div class="funnel-track">
                    <div
                      class="funnel-fill"
                      :style="{ width: `${stage.pct}%`, backgroundColor: stage.color }"
                    ></div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Col 3: Recent Applications Feed -->
          <div class="col-12 col-lg-4 stagger-item" style="--stagger-i: 6;">
            <div class="portal-card p-3 p-md-4 h-100">
              <div class="d-flex justify-content-between align-items-center mb-3">
                <h6 class="section-title mb-0">Recent Activity</h6>
                <button type="button" class="btn btn-outline-ink btn-sm" @click="switchTab('applications')">
                  All ({{ applications.length }})
                </button>
              </div>
              <div v-if="applications.length === 0" class="text-center text-muted small py-4">
                No applications submitted yet.
              </div>
              <div v-else class="d-flex flex-column gap-2">
                <div
                  v-for="app in applications.slice(0, 4)"
                  :key="`recent-${app.id}`"
                  class="approval-item d-flex flex-wrap align-items-center justify-content-between gap-2"
                >
                  <div class="d-flex align-items-center gap-2 min-w-0 flex-grow-1">
                    <ProfileAvatar
                      :src="studentAvatarSrc(app.student)"
                      :name="app.student?.name || 'Student'"
                      :size="32"
                    />
                    <div class="min-w-0">
                      <div class="fw-semibold small text-truncate text-dark">{{ app.student?.name }}</div>
                      <div class="text-muted text-truncate" style="font-size: 0.72rem;">
                        {{ app.drive?.title }} · {{ app.company?.company_name }}
                      </div>
                    </div>
                  </div>
                  <div class="d-flex align-items-center gap-2 flex-shrink-0 ms-auto">
                    <StatusBadge :status="app.application?.status" />
                    <button class="btn btn-outline-ink btn-sm" @click="openApplicationDetails(app, $event)">
                      <Eye :size="13" />
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        </template>
      </div>

      <!-- COMPANIES TABLE -->
      <div v-else-if="activeTab === 'companies'" key="companies" class="portal-card p-3 p-md-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <div class="d-flex align-items-center gap-2">
            <h6 class="section-title mb-0">Registered Companies</h6>
            <span class="badge bg-light text-secondary border portal-badge">{{ filteredCompanies.length }} Shown</span>
          </div>
          <div class="d-flex flex-wrap gap-2">
            <button
              v-for="status in ['All', 'Pending', 'Approved', 'Blocked', 'Rejected']"
              :key="status"
              type="button"
              class="portal-pill-btn"
              :class="{ active: companyFilter === status }"
              @click="companyFilter = status"
            >
              {{ status }}
            </button>
          </div>
        </div>

        <EmptyState
          v-if="filteredCompanies.length === 0"
          title="No companies match your filter"
          description="Try clearing the search bar or switching the status filter."
          :icon="Building2"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>#</th>
                <th>Company Name</th>
                <th>Email</th>
                <th>HR Name</th>
                <th>Website</th>
                <th>Status</th>
                <th class="text-end">Action</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(company, index) in filteredCompanies" :key="company.id">
                <td class="text-muted">{{ index + 1 }}</td>
                <td>
                  <div class="d-flex align-items-center gap-2">
                    <ProfileAvatar
                      :src="companyAvatarSrc(company)"
                      :name="company.company_name || 'Company'"
                      :size="30"
                    />
                    <span class="fw-semibold">{{ company.company_name }}</span>
                  </div>
                </td>
                <td class="text-muted">{{ company.email }}</td>
                <td>{{ company.hr_name }}</td>
                <td>
                  <a v-if="company.website" :href="company.website" target="_blank" class="text-decoration-none text-coral">
                    {{ company.website }}
                  </a>
                  <span v-else class="text-muted">-</span>
                </td>
                <td>
                  <StatusBadge :status="company.is_blacklisted ? 'Blocked' : company.approval_status" />
                </td>
                <td class="text-end text-nowrap">
                  <template v-if="company.approval_status === 'Pending'">
                    <button class="btn btn-success btn-sm me-1" @click="approve(company.id)">
                      <Check :size="14" />
                      <span>Approve</span>
                    </button>
                    <button class="btn btn-outline-danger btn-sm" @click="reject(company.id)">
                      <X :size="14" />
                      <span>Reject</span>
                    </button>
                  </template>
                  <button
                    v-else-if="company.approval_status === 'Approved'"
                    class="btn btn-sm"
                    :class="company.is_blacklisted ? 'btn-outline-ink' : 'btn-outline-warning text-dark'"
                    @click="blockCompany(company.id)"
                  >
                    {{ company.is_blacklisted ? "Unblock" : "Block" }}
                  </button>
                  <small v-else class="text-muted">No Action</small>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- STUDENTS TABLE -->
      <div v-else-if="activeTab === 'students'" key="students" class="portal-card p-3 p-md-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h6 class="section-title mb-0">Registered Students</h6>
          <span class="badge bg-light text-secondary border portal-badge">{{ filteredStudents.length }} Shown</span>
        </div>

        <EmptyState
          v-if="filteredStudents.length === 0"
          title="No students found"
          description="No student accounts match your current search query."
          :icon="Users"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>#</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Branch</th>
                <th>CGPA</th>
                <th>Status</th>
                <th class="text-end">Action</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(student, index) in filteredStudents" :key="student.id">
                <td class="text-muted">{{ index + 1 }}</td>
                <td>
                  <div class="d-flex align-items-center gap-2">
                    <ProfileAvatar
                      :src="studentAvatarSrc(student)"
                      :name="student.name || 'Student'"
                      :size="30"
                    />
                    <span class="fw-semibold">{{ student.name }}</span>
                  </div>
                </td>
                <td class="text-muted">{{ student.email }}</td>
                <td>{{ student.phone }}</td>
                <td><span class="badge bg-light text-dark border">{{ student.branch }}</span></td>
                <td class="fw-semibold">{{ student.cgpa }}</td>
                <td><StatusBadge :status="student.is_blacklisted ? 'Blocked' : 'Active'" /></td>
                <td class="text-end">
                  <button
                    class="btn btn-sm"
                    :class="student.is_blacklisted ? 'btn-outline-ink' : 'btn-outline-warning text-dark'"
                    @click="blockStudent(student.id)"
                  >
                    {{ student.is_blacklisted ? "Unblock" : "Block" }}
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- DRIVES TABLE -->
      <div v-else-if="activeTab === 'drives'" key="drives" class="portal-card p-3 p-md-4">
        <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
          <div class="d-flex align-items-center gap-2">
            <h6 class="section-title mb-0">Placement Drives</h6>
            <span class="badge bg-light text-secondary border portal-badge">{{ filteredDrives.length }} Shown</span>
          </div>
          <div class="d-flex flex-wrap gap-2">
            <button
              v-for="status in ['All', 'Pending', 'Open', 'Closed', 'Rejected']"
              :key="status"
              type="button"
              class="portal-pill-btn"
              :class="{ active: driveFilter === status }"
              @click="driveFilter = status"
            >
              {{ status }}
            </button>
          </div>
        </div>

        <EmptyState
          v-if="filteredDrives.length === 0"
          title="No placement drives found"
          description="Try adjusting your search or drive status filter."
          :icon="Briefcase"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>#</th>
                <th>Company</th>
                <th>Job Title</th>
                <th>Package</th>
                <th>Approval</th>
                <th>Drive Status</th>
                <th>Details</th>
                <th class="text-end">Action</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(item, index) in filteredDrives" :key="item.drive.id">
                <td class="text-muted">{{ index + 1 }}</td>
                <td class="fw-semibold">{{ item.company.company_name }}</td>
                <td>{{ item.drive.title }}</td>
                <td>{{ item.drive.package }}</td>
                <td><StatusBadge :status="item.drive.status" /></td>
                <td><StatusBadge :status="item.drive.drive_status" /></td>
                <td>
                  <button class="btn btn-outline-ink btn-sm" @click="openDriveDetails(item, $event)">
                    <Eye :size="14" />
                    <span>View</span>
                  </button>
                </td>
                <td class="text-end text-nowrap">
                  <template v-if="item.drive.status === 'Pending'">
                    <button class="btn btn-success btn-sm me-1" @click="approveDriveAction(item.drive.id)">
                      <Check :size="14" />
                      <span>Approve</span>
                    </button>
                    <button class="btn btn-outline-danger btn-sm" @click="rejectDriveAction(item.drive.id)">
                      <X :size="14" />
                      <span>Reject</span>
                    </button>
                  </template>
                  <button
                    v-else-if="item.drive.status === 'Approved' && item.drive.drive_status === 'Open'"
                    class="btn btn-outline-warning text-dark btn-sm"
                    @click="closeDriveAction(item.drive.id, $event)"
                  >
                    Close Drive
                  </button>
                  <button
                    v-else-if="item.drive.status === 'Approved' && item.drive.drive_status === 'Closed'"
                    class="btn btn-light border btn-sm text-muted"
                    disabled
                  >
                    Closed
                  </button>
                  <button v-else class="btn btn-light border btn-sm text-danger" disabled>Rejected</button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- APPLICANTS TABLE -->
      <div v-else-if="activeTab === 'applications'" key="applications" class="portal-card p-3 p-md-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h6 class="section-title mb-0">Applications</h6>
          <span class="badge bg-light text-secondary border portal-badge">{{ filteredApplicants.length }} Shown</span>
        </div>

        <EmptyState
          v-if="filteredApplicants.length === 0"
          title="No applications found"
          description="No student applications match your current search."
          :icon="FileCheck2"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>#</th>
                <th>Student Name</th>
                <th>Student Email</th>
                <th>Drive Title</th>
                <th>Company</th>
                <th>Status</th>
                <th>Applied Date</th>
                <th class="text-end">View</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(app, index) in filteredApplicants" :key="app.id">
                <td class="text-muted">{{ index + 1 }}</td>
                <td class="fw-semibold">{{ app.student.name }}</td>
                <td class="text-muted">{{ app.student.email }}</td>
                <td>{{ app.drive.title }}</td>
                <td>{{ app.company.company_name }}</td>
                <td><StatusBadge :status="app.application.status" /></td>
                <td class="text-muted">{{ app.application.applied_date }}</td>
                <td class="text-end">
                  <button class="btn btn-outline-ink btn-sm" @click="openApplicationDetails(app, $event)">
                    <Eye :size="14" />
                    <span>View</span>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- ACTIVITY LOG TAB (#60) -->
      <div v-else key="audit" class="portal-card p-3 p-md-4">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <div>
            <h6 class="section-title mb-0">Activity Log</h6>
            <span class="text-muted" style="font-size: 0.74rem;">Audit trail of approvals, rejections, and account blocks</span>
          </div>
          <span class="badge bg-light text-secondary border portal-badge">{{ filteredAuditLogs.length }} Events</span>
        </div>

        <EmptyState
          v-if="filteredAuditLogs.length === 0"
          title="No activity logged yet"
          description="Admin approvals, rejections, drive closures, and block actions will appear here."
          :icon="ClipboardList"
        />

        <div v-else class="table-responsive">
          <table class="table portal-table table-hover align-middle">
            <thead>
              <tr>
                <th>Action</th>
                <th>Target</th>
                <th>Details</th>
                <th>Timestamp</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="log in filteredAuditLogs" :key="log.id">
                <td class="fw-semibold">{{ log.action }}</td>
                <td>
                  <span class="badge bg-light text-dark border portal-badge">
                    {{ log.target_type }} #{{ log.target_id }}
                  </span>
                </td>
                <td class="text-muted small">{{ log.details || "—" }}</td>
                <td class="text-muted small">{{ formatAuditDate(log.created_at) }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </Transition>

    <ApplicationDetailsModal
      :show="showAppModal"
      :origin-rect="appOriginRect"
      :applicationData="selectedApplication"
      @close="showAppModal = false"
      @download-resume="downloadResume"
    />

    <DriveDetailsModal
      :show="showDriveModal"
      :origin-rect="driveOriginRect"
      :driveData="selectedDrive"
      @close="showDriveModal = false"
    />
  </DashboardShell>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
import {
  LayoutDashboard,
  Users,
  Building2,
  Briefcase,
  FileCheck2,
  RefreshCw,
  Check,
  CheckCircle2,
  X,
  Eye,
  FileSpreadsheet,
  Download,
  ClipboardList,
} from "lucide-vue-next";

import DashboardShell from "../components/ui/DashboardShell.vue";
import ProfileAvatar from "../components/ui/ProfileAvatar.vue";
import StatCard from "../components/ui/StatCard.vue";
import StatusBadge from "../components/ui/StatusBadge.vue";
import EmptyState from "../components/ui/EmptyState.vue";
import DriveDetailsModal from "../components/modals/adminDashboard/DriveDetailsModal.vue";
import ApplicationDetailsModal from "../components/modals/adminDashboard/ApplicationDetailsModal.vue";

import { useToast } from "../composables/useToast";
import { useConfirm } from "../composables/useConfirm";
import { getCompanyDemoAvatar, getStudentDemoAvatar } from "../utils/demoAvatars";
import { logout } from "../services/logout";
import {
  getAdminDashboard,
  getCompanies,
  getStudents,
  getDrives,
  getApplications,
  approveCompany,
  rejectCompany,
  toggleCompanyBlock,
  toggleStudentBlock,
  approveDrive,
  rejectDrive,
  closeDriveAdmin,
  viewResume,
  getAuditLogs,
  exportAdminSummary,
  checkAdminSummaryStatus,
  downloadAdminSummaryCSV,
} from "../services/admin";

const { showToast } = useToast();
const { confirmAction } = useConfirm();

const admin = ref({});
const stats = ref({});
const companies = ref([]);
const students = ref([]);
const drives = ref([]);
const applications = ref([]);
const auditLogs = ref([]);
const exportingSummary = ref(false);
const summaryDownloadFile = ref("");
const searchQuery = ref("");
const activeTab = ref("overview");
const tabTransition = ref("page-slide-forward");
const TAB_ORDER = { overview: 0, companies: 1, students: 2, drives: 3, applications: 4, audit: 5 };

const companyFilter = ref("All");
const driveFilter = ref("All");
const isInitialLoading = ref(true);
const isRefreshing = ref(false);

function companyAvatarSrc(company) {
  if (!company) return "";
  return (
    company.profile_picture ||
    company.logo_url ||
    company.avatar_url ||
    (company.id ? localStorage.getItem(`skillbridge_avatar_company_${company.id}`) : "") ||
    getCompanyDemoAvatar(company) ||
    ""
  );
}

function studentAvatarSrc(student) {
  if (!student) return "";
  return (
    student.profile_picture ||
    student.avatar_url ||
    (student.id ? localStorage.getItem(`skillbridge_avatar_student_${student.id}`) : "") ||
    getStudentDemoAvatar(student) ||
    ""
  );
}

const selectedDrive = ref(null);
const showDriveModal = ref(false);
const driveOriginRect = ref(null);
const selectedApplication = ref(null);
const showAppModal = ref(false);
const appOriginRect = ref(null);

const router = useRouter();

const navItems = computed(() => [
  { id: "overview", label: "Overview", icon: LayoutDashboard },
  { id: "companies", label: "Companies", icon: Building2, badge: companies.value.length },
  { id: "students", label: "Students", icon: Users, badge: students.value.length },
  { id: "drives", label: "Drives", icon: Briefcase, badge: drives.value.length },
  { id: "applications", label: "Applications", icon: FileCheck2, badge: applications.value.length },
  { id: "audit", label: "Activity Log", icon: ClipboardList, badge: auditLogs.value.length || null },
]);

const searchGroups = computed(() => [
  {
    category: "Companies",
    items: companies.value.map((c) => ({
      id: c.id,
      label: c.company_name,
      sub: c.email,
      meta: c.is_blacklisted ? "Blocked" : c.approval_status,
      tab: "companies",
    })),
  },
  {
    category: "Students",
    items: students.value.map((s) => ({
      id: s.id,
      label: s.name,
      sub: `${s.branch} · CGPA ${s.cgpa}`,
      meta: s.is_blacklisted ? "Blocked" : "Active",
      tab: "students",
    })),
  },
  {
    category: "Drives",
    items: drives.value.map((item) => ({
      id: item.drive?.id,
      label: item.drive?.title,
      sub: item.company?.company_name,
      meta: item.drive?.drive_status,
      tab: "drives",
      raw: item,
    })),
  },
  {
    category: "Applications",
    items: applications.value.map((app) => ({
      id: app.id,
      label: `${app.student?.name} — ${app.drive?.title}`,
      sub: app.company?.company_name,
      meta: app.application?.status,
      tab: "applications",
      queryValue: app.student?.name,
    })),
  },
]);

function handleSearchSelect(item) {
  if (item?.tab) switchTab(item.tab);
}

const currentPageTitle = computed(() => {
  const match = navItems.value.find((i) => i.id === activeTab.value);
  return match ? match.label : "Overview";
});

function switchTab(nextTab) {
  if (nextTab === activeTab.value) return;
  tabTransition.value = TAB_ORDER[nextTab] > TAB_ORDER[activeTab.value] ? "page-slide-forward" : "page-slide-back";
  activeTab.value = nextTab;
}

async function loadDashboard() {
  try {
    const [dashboard, companyResponse, studentResponse, driveResponse, applicationResponse, auditResponse] = await Promise.all([
      getAdminDashboard(),
      getCompanies(),
      getStudents(),
      getDrives(),
      getApplications(),
      getAuditLogs(),
    ]);

    if (dashboard?.success) {
      admin.value = dashboard.admin;
      stats.value = dashboard.stats;
    }
    if (companyResponse?.success) companies.value = companyResponse.companies;
    if (studentResponse?.success) students.value = studentResponse.students;
    if (driveResponse?.success) drives.value = driveResponse.drives;
    if (applicationResponse?.success) applications.value = applicationResponse.applications;
    if (auditResponse?.success && Array.isArray(auditResponse.logs)) auditLogs.value = auditResponse.logs;
  } finally {
    isInitialLoading.value = false;
  }
}

const filteredAuditLogs = computed(() => {
  const q = searchQuery.value.trim().toLowerCase();
  if (!q) return auditLogs.value;
  return auditLogs.value.filter(
    (l) =>
      (l.action || "").toLowerCase().includes(q) ||
      (l.target_type || "").toLowerCase().includes(q) ||
      (l.details || "").toLowerCase().includes(q)
  );
});

function formatAuditDate(iso) {
  if (!iso) return "—";
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso : d.toLocaleString("en-US", { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" });
}

async function handleExportSummary() {
  exportingSummary.value = true;
  summaryDownloadFile.value = "";
  try {
    const res = await exportAdminSummary();
    if (!res?.success || !res?.task_id) {
      exportingSummary.value = false;
      showToast(res?.message || "Failed to start summary export.", "info");
      return;
    }
    const taskId = res.task_id;
    const timer = setInterval(async () => {
      const statusRes = await checkAdminSummaryStatus(taskId);
      if (statusRes?.status === "SUCCESS" && statusRes?.file) {
        clearInterval(timer);
        exportingSummary.value = false;
        summaryDownloadFile.value = statusRes.file;
        showToast("Placement summary CSV is ready!", "success");
      } else if (statusRes?.status === "FAILURE") {
        clearInterval(timer);
        exportingSummary.value = false;
        showToast("Summary export failed.", "error");
      }
    }, 1500);
  } catch {
    exportingSummary.value = false;
    showToast("Could not start summary export.", "error");
  }
}

async function handleDownloadSummary() {
  if (!summaryDownloadFile.value) return;
  try {
    const blob = await downloadAdminSummaryCSV(summaryDownloadFile.value);
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = summaryDownloadFile.value;
    a.click();
    window.URL.revokeObjectURL(url);
  } catch {
    showToast("Failed to download summary CSV.", "error");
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

const pendingCompanies = computed(() =>
  companies.value.filter((c) => c.approval_status === "Pending" && !c.is_blacklisted)
);

const pendingDrives = computed(() =>
  drives.value.filter((d) => d.drive?.status === "Pending")
);

const pipelineBreakdown = computed(() => {
  const total = applications.value.length || 1;
  const countStatus = (name) =>
    applications.value.filter((a) => a.application?.status === name).length;

  const stages = [
    { label: "Applied", count: countStatus("Applied"), color: "#EF8354" },
    { label: "Shortlisted", count: countStatus("Shortlisted"), color: "#FBBF24" },
    { label: "Interview Scheduled", count: countStatus("Interview Scheduled"), color: "#38BDF8" },
    { label: "Selected", count: countStatus("Selected"), color: "#34D399" },
    { label: "Rejected", count: countStatus("Rejected"), color: "#F87171" },
  ];

  return stages.map((s) => ({
    ...s,
    pct: applications.value.length ? Math.round((s.count / total) * 100) : 0,
  }));
});

const conversionRate = computed(() => {
  if (!applications.value.length) return 0;
  const progressed = applications.value.filter((a) =>
    ["Shortlisted", "Interview Scheduled", "Selected"].includes(a.application?.status)
  ).length;
  return Math.round((progressed / applications.value.length) * 100);
});

async function approve(id) {
  const response = await approveCompany(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function reject(id) {
  const response = await rejectCompany(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function blockCompany(id) {
  const response = await toggleCompanyBlock(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function blockStudent(id) {
  const response = await toggleStudentBlock(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function approveDriveAction(id) {
  const response = await approveDrive(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function rejectDriveAction(id) {
  const response = await rejectDrive(id);
  showToast(response.message, response.success ? "success" : "error");
  await loadDashboard();
}

async function closeDriveAction(id, event) {
  const ok = await confirmAction({
    target: event?.currentTarget,
    title: "Close Placement Drive",
    message: "Close this placement drive? Students will no longer be able to apply.",
    confirmText: "Close Drive",
    variant: "warning",
  });
  if (!ok) {
    showToast("Cancelled closing drive.", "info", 2000);
    return;
  }

  const response = await closeDriveAdmin(id);
  showToast(response.message, response.success ? "success" : "error");
  if (response.success) {
    await loadDashboard();
  }
}

function handleLogout() {
  logout(router);
  router.push("/");
}

function openDriveDetails(driveItem, event) {
  driveOriginRect.value = event?.currentTarget?.getBoundingClientRect
    ? event.currentTarget.getBoundingClientRect()
    : null;
  selectedDrive.value = driveItem;
  showDriveModal.value = true;
}

function openApplicationDetails(application, event) {
  appOriginRect.value = event?.currentTarget?.getBoundingClientRect
    ? event.currentTarget.getBoundingClientRect()
    : null;
  selectedApplication.value = application;
  showAppModal.value = true;
}

async function downloadResume(studentId) {
  await viewResume(studentId);
}

const filteredCompanies = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  return companies.value.filter((c) => {
    const statusMatch =
      companyFilter.value === "All" ||
      (companyFilter.value === "Blocked" && c.is_blacklisted) ||
      (companyFilter.value !== "Blocked" && !c.is_blacklisted && c.approval_status === companyFilter.value);

    const searchMatch =
      !q ||
      (c.company_name && c.company_name.toLowerCase().includes(q)) ||
      (c.email && c.email.toLowerCase().includes(q)) ||
      (c.hr_name && c.hr_name.toLowerCase().includes(q));

    return statusMatch && searchMatch;
  });
});

const filteredStudents = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  if (!q) return students.value;

  return students.value.filter(
    (s) =>
      (s.name && s.name.toLowerCase().includes(q)) ||
      (s.email && s.email.toLowerCase().includes(q)) ||
      (s.branch && s.branch.toLowerCase().includes(q))
  );
});

const filteredDrives = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  return drives.value.filter((item) => {
    const d = item.drive || {};
    const statusMatch =
      driveFilter.value === "All" ||
      (driveFilter.value === "Pending" && d.status === "Pending") ||
      (driveFilter.value === "Rejected" && d.status === "Rejected") ||
      (driveFilter.value === "Open" && d.status === "Approved" && d.drive_status === "Open") ||
      (driveFilter.value === "Closed" && d.status === "Approved" && d.drive_status === "Closed");

    const searchMatch =
      !q ||
      (d.title && d.title.toLowerCase().includes(q)) ||
      (item.company?.company_name && item.company.company_name.toLowerCase().includes(q)) ||
      (item.company?.email && item.company.email.toLowerCase().includes(q));

    return statusMatch && searchMatch;
  });
});

const filteredApplicants = computed(() => {
  const q = searchQuery.value.toLowerCase().trim();
  if (!q) return applications.value;

  return applications.value.filter(
    (app) =>
      (app.student?.name && app.student.name.toLowerCase().includes(q)) ||
      (app.student?.email && app.student.email.toLowerCase().includes(q)) ||
      (app.company?.company_name && app.company.company_name.toLowerCase().includes(q)) ||
      (app.company?.email && app.company.email.toLowerCase().includes(q)) ||
      (app.drive?.title && app.drive.title.toLowerCase().includes(q))
  );
});

onMounted(() => {
  loadDashboard();
});
</script>

<style scoped>
.approval-item {
  background: var(--portal-surface-subtle);
  border: 1px solid var(--portal-border);
  border-radius: var(--radius-md);
  padding: 0.65rem 0.85rem;
}

.funnel-track {
  height: 8px;
  background: #dfe3ea;
  border-radius: 999px;
  overflow: hidden;
}

.funnel-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}

.spin-icon {
  animation: spin 0.9s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
</style>
