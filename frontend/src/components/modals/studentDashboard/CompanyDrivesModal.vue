<template>
  <EmergingDialog
    :visible="visible"
    :origin-rect="originRect"
    max-width="680px"
    theme="glass-light"
    @close="$emit('close')"
  >
    <!-- Minimal Light Header -->
    <div class="drives-modal-header d-flex align-items-center justify-content-between">
      <div class="d-flex align-items-center gap-3 min-w-0">
        <ProfileAvatar
          :src="companyAvatarSrc"
          :name="selectedCompany?.company?.company_name || 'Company'"
          :size="40"
          ring-offset="#ffffff"
        />
        <div class="min-w-0">
          <h5 class="drives-modal-title text-truncate mb-0">
            {{ selectedCompany?.company?.company_name }}
          </h5>
          <p class="drives-modal-subtitle mb-0">
            {{ driveCountLabel }}
            <template v-if="selectedCompany?.company?.website">
              <span class="mx-1">·</span>
              <a
                :href="selectedCompany.company.website"
                target="_blank"
                rel="noopener"
                class="drives-website-link"
              >
                Website
              </a>
            </template>
          </p>
        </div>
      </div>
      <button
        type="button"
        class="drives-close-btn"
        aria-label="Close"
        @click="$emit('close')"
      >
        <X :size="18" />
      </button>
    </div>

    <!-- Body -->
    <div class="drives-modal-body overflow-y-auto">
      <div v-if="!student?.resume_uploaded" class="drives-resume-notice mb-3">
        <FileWarning :size="16" class="flex-shrink-0" />
        <span>Upload your PDF resume from your profile card before applying to placement drives.</span>
      </div>

      <div
        v-if="!selectedCompany?.drives || selectedCompany.drives.length === 0"
        class="drives-empty-state text-center py-5"
      >
        No placement drives listed for this company yet.
      </div>

      <div v-else class="d-flex flex-column gap-3">
        <div
          v-for="drive in selectedCompany.drives"
          :key="drive.id"
          class="drive-card"
        >
          <div class="d-flex justify-content-between align-items-start gap-3">
            <div class="min-w-0">
              <div class="d-flex flex-wrap align-items-center gap-2 mb-1">
                <h6 class="drive-title mb-0">{{ drive.title }}</h6>
                <span
                  class="drive-pill"
                  :class="drive.is_eligible === false ? 'is-ineligible' : 'is-eligible'"
                >
                  {{ drive.is_eligible === false ? "Criteria Not Met" : "Eligible" }}
                </span>
                <span
                  v-if="getDeadlineUrgency(drive.application_deadline)"
                  class="drive-pill"
                  :class="
                    getDeadlineUrgency(drive.application_deadline).level === 'danger'
                      ? 'is-urgent'
                      : 'is-soon'
                  "
                >
                  {{ getDeadlineUrgency(drive.application_deadline).label }}
                </span>
              </div>

              <div class="drive-meta-line">
                <span v-if="drive.location" class="d-inline-flex align-items-center gap-1">
                  <MapPin :size="13" class="meta-icon" />
                  {{ drive.location }}
                </span>
                <span v-if="drive.location && drive.package" class="meta-dot">·</span>
                <span v-if="drive.package" class="drive-ctc">
                  {{ drive.package }} LPA
                </span>
              </div>
            </div>

            <button
              type="button"
              class="btn btn-sm flex-shrink-0 drive-apply-btn"
              :class="
                isApplied(drive.id)
                  ? 'is-applied'
                  : drive.is_eligible === false || !student?.resume_uploaded
                    ? 'is-disabled'
                    : 'btn-coral'
              "
              :disabled="isApplied(drive.id) || !student?.resume_uploaded || drive.is_eligible === false"
              @click="$emit('apply', drive)"
            >
              <Check v-if="isApplied(drive.id)" :size="14" />
              <span v-if="isApplied(drive.id)">Applied</span>
              <span v-else-if="drive.is_eligible === false">Ineligible</span>
              <span v-else>Apply Now</span>
            </button>
          </div>

          <p v-if="drive.description" class="drive-description mb-0 mt-2">
            {{ drive.description }}
          </p>

          <div class="drive-criteria-row mt-3">
            <div class="criteria-item">
              <span class="criteria-label">Min CGPA</span>
              <span class="criteria-value">{{ drive.eligible_cgpa ?? "—" }}</span>
            </div>
            <div class="criteria-item">
              <span class="criteria-label">Branch</span>
              <span class="criteria-value">{{ drive.eligible_branch || "All" }}</span>
            </div>
            <div class="criteria-item">
              <span class="criteria-label">Max Age</span>
              <span class="criteria-value">
                {{ drive.eligible_age ? `${drive.eligible_age} yrs` : "—" }}
              </span>
            </div>
            <div class="criteria-item">
              <span class="criteria-label">Deadline</span>
              <span class="criteria-value">{{ formatDate(drive.application_deadline) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Minimal Footer -->
    <div class="drives-modal-footer d-flex justify-content-end">
      <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">
        Close
      </button>
    </div>
  </EmergingDialog>
</template>

<script setup>
import { computed } from "vue";
import { X, MapPin, FileWarning, Check } from "lucide-vue-next";
import EmergingDialog from "../../ui/EmergingDialog.vue";
import ProfileAvatar from "../../ui/ProfileAvatar.vue";
import { getDeadlineUrgency } from "../../../utils/dateUtils";
import { getCompanyDemoAvatar } from "../../../utils/demoAvatars";

const props = defineProps({
  visible: { type: Boolean, default: false },
  originRect: { type: Object, default: null },
  selectedCompany: Object,
  student: Object,
  applications: { type: Array, default: () => [] },
});

defineEmits(["apply", "close"]);

const driveCountLabel = computed(() => {
  const count = props.selectedCompany?.drives?.length || 0;
  return `${count} ${count === 1 ? "Open Drive" : "Open Drives"}`;
});

const companyAvatarSrc = computed(() => {
  const c = props.selectedCompany?.company || {};
  return (
    c.profile_picture ||
    c.logo_url ||
    c.avatar_url ||
    (c.id ? localStorage.getItem(`skillbridge_avatar_company_${c.id}`) : "") ||
    getCompanyDemoAvatar(c) ||
    ""
  );
});

const isApplied = (driveId) => props.applications?.some((app) => app.drive?.id === driveId);
const formatDate = (dateStr) =>
  dateStr ? new Date(dateStr).toLocaleDateString("en-US", { year: "numeric", month: "short", day: "numeric" }) : "N/A";
</script>

<style scoped>
.drives-modal-header {
  padding: 1.1rem 1.4rem;
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.drives-modal-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.drives-modal-subtitle {
  font-size: 0.78rem;
  color: var(--sunset-slate, #4f5d75);
  margin-top: 1px;
}

.drives-website-link {
  color: var(--sunset-coral-hover, #e06d3b);
  text-decoration: none;
  font-weight: 500;
}

.drives-website-link:hover {
  text-decoration: underline;
}

.drives-close-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid transparent;
  background: transparent;
  color: #64748b;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  outline: none;
  transition: background-color 0.15s ease, color 0.15s ease;
  flex-shrink: 0;
}

.drives-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.drives-close-btn:focus-visible {
  box-shadow: 0 0 0 2px rgba(239, 131, 84, 0.45);
}

.drives-modal-body {
  padding: 1.25rem 1.4rem;
  background: transparent;
  max-height: calc(100vh - 11rem);
}

.drives-resume-notice {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.65rem 0.9rem;
  border-radius: 10px;
  background: rgba(239, 131, 84, 0.09);
  border: 1px solid rgba(239, 131, 84, 0.25);
  color: #9a3412;
  font-size: 0.81rem;
  font-weight: 500;
}

.drives-empty-state {
  font-size: 0.88rem;
  color: #64748b;
}

.drive-card {
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(15, 23, 42, 0.07);
  border-radius: 12px;
  padding: 1.1rem 1.2rem;
  box-shadow: 0 2px 8px -2px rgba(15, 23, 42, 0.05);
  transition: background-color 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}

.drive-card:hover {
  background: rgba(255, 255, 255, 0.90);
  border-color: rgba(239, 131, 84, 0.4);
  box-shadow: 0 6px 18px -6px rgba(15, 23, 42, 0.1);
}

.drive-title {
  font-size: 0.98rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.015em;
}

.drive-pill {
  font-size: 0.69rem;
  font-weight: 600;
  padding: 0.16rem 0.5rem;
  border-radius: 999px;
  line-height: 1.3;
  letter-spacing: 0.01em;
}

.drive-pill.is-eligible {
  background: #ecfdf5;
  color: #047857;
}

.drive-pill.is-ineligible {
  background: #fffbeb;
  color: #b45309;
}

.drive-pill.is-urgent {
  background: #fff1f2;
  color: #be123c;
}

.drive-pill.is-soon {
  background: #fff7ed;
  color: #c2410c;
}

.drive-meta-line {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.8rem;
  color: #64748b;
  margin-top: 0.2rem;
}

.meta-icon {
  color: #94a3b8;
}

.meta-dot {
  color: #cbd5e1;
}

.drive-ctc {
  font-weight: 600;
  color: var(--sunset-ink, #2d3142);
}

.drive-apply-btn {
  padding: 0.42rem 0.95rem;
  font-size: 0.8rem;
  font-weight: 600;
  border-radius: 8px;
}

.drive-apply-btn.is-applied {
  background: #ecfdf5;
  border-color: #a7f3d0;
  color: #047857;
  opacity: 1;
}

.drive-apply-btn.is-disabled {
  background: #f1f5f9;
  border-color: #e2e8f0;
  color: #94a3b8;
  opacity: 1;
}

.drive-description {
  font-size: 0.83rem;
  line-height: 1.5;
  color: var(--sunset-slate, #4f5d75);
}

.drive-criteria-row {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.75rem;
  padding-top: 0.8rem;
  border-top: 1px solid rgba(15, 23, 42, 0.06);
}

@media (max-width: 575.98px) {
  .drive-criteria-row {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

.criteria-item {
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
  min-width: 0;
}

.criteria-label {
  font-size: 0.67rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: #94a3b8;
}

.criteria-value {
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--sunset-ink, #2d3142);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.drives-modal-footer {
  padding: 0.8rem 1.4rem;
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}

.drives-modal-footer .btn-outline-ink {
  background: rgba(255, 255, 255, 0.75);
  border-color: rgba(15, 23, 42, 0.12);
}
</style>
