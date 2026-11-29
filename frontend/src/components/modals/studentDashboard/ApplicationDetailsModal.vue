<template>
  <div class="modal fade" id="applicationDetailsModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-lg">
      <div v-if="selectedApp" class="modal-content">
        <div class="modal-header bg-primary text-white">
          <h5 class="modal-title mb-0">{{ selectedApp.company?.company_name }} — {{ selectedApp.drive?.title }}</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
        </div>

        <div class="modal-body">
          <div v-if="selectedApp.application?.status === 'Applied'" class="alert alert-info py-2">
            <strong>Application Under Review:</strong> Your application is currently being evaluated.
          </div>
          <div v-else-if="selectedApp.application?.status === 'Shortlisted'" class="alert alert-warning py-2">
            <strong>Shortlisted:</strong> Waiting for interview schedule.
          </div>
          <div v-else-if="selectedApp.application?.status === 'Interview Scheduled'" class="alert alert-primary py-2">
            <strong>Interview Scheduled:</strong> Check details below.
          </div>
          <div v-else-if="selectedApp.application?.status === 'Selected'" class="alert alert-success py-2">
            <strong>Congratulations!</strong> You have been selected.
          </div>
          <div v-else-if="selectedApp.application?.status === 'Rejected'" class="alert alert-danger py-2">
            <strong>Application Rejected</strong>
          </div>

          <div class="p-3 mb-3 border bg-light rounded">
            <h6 class="fw-bold mb-2">Application Progress</h6>
            <ul class="list-unstyled mb-0 small">
              <li class="mb-1" :class="{ 'fw-bold text-primary': isStagePassed(selectedApp.application?.status, 'Applied') }">
                Applied - Submitted on {{ formatDate(selectedApp.application?.applied_date) }}
              </li>
              <li class="mb-1" :class="{ 'fw-bold text-primary': isStagePassed(selectedApp.application?.status, 'Shortlisted') }">
                Shortlisted - Profile Screening
              </li>
              <li class="mb-1" :class="{ 'fw-bold text-primary': isStagePassed(selectedApp.application?.status, 'Interview Scheduled') }">
                Interview Round
              </li>
              <li :class="{ 'fw-bold text-success': selectedApp.application?.status === 'Selected', 'text-danger': selectedApp.application?.status === 'Rejected' }">
                Final Outcome: {{ selectedApp.application?.status }}
              </li>
            </ul>
          </div>

          <div class="p-3 mb-3 border rounded">
            <h6 class="fw-bold mb-1">Interview Details</h6>
            <div v-if="!selectedApp.application?.interview_date" class="text-muted small">
              No interview scheduled yet.
            </div>
            <div v-else class="small">
              <p class="mb-1"><strong>Date:</strong> {{ formatDate(selectedApp.application?.interview_date) }}</p>
              <p class="mb-1"><strong>Time:</strong> {{ selectedApp.application?.interview_time }}</p>
              <p class="mb-0">
                <strong>Location / Link:</strong>
                <span v-if="selectedApp.application?.interview_location" class="ms-1">{{ selectedApp.application?.interview_location }}</span>
                <a v-if="selectedApp.application?.meet_link" :href="selectedApp.application?.meet_link" target="_blank" class="ms-1">Join Meeting</a>
              </p>
            </div>
          </div>

          <div class="p-3 border rounded">
            <h6 class="fw-bold mb-1">Company Information</h6>
            <p class="mb-1 small"><strong>HR Contact:</strong> {{ selectedApp.company?.hr_contact || 'N/A' }}</p>
            <p class="mb-1 small"><strong>Email:</strong> {{ selectedApp.company?.email || 'N/A' }}</p>
            <p class="mb-0 small" v-if="selectedApp.company?.website">
              <strong>Website:</strong> <a :href="selectedApp.company?.website" target="_blank">{{ selectedApp.company?.website }}</a>
            </p>
          </div>
        </div>

        <div class="modal-footer">
          <button type="button" class="btn btn-secondary btn-sm" data-bs-dismiss="modal">Close</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({ selectedApp: Object });

const isStagePassed = (currentStatus, stage) => {
  const stages = ['Applied', 'Shortlisted', 'Interview Scheduled', 'Selected'];
  const currentIndex = stages.indexOf(currentStatus);
  const targetIndex = stages.indexOf(stage);
  if (currentIndex === -1 && currentStatus === 'Rejected') return targetIndex <= 1;
  return currentIndex >= targetIndex;
};

const formatDate = (dateStr) => dateStr ? new Date(dateStr).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' }) : 'N/A';
</script>