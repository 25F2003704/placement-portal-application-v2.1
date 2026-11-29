<template>
  <div class="modal fade" id="companyDrivesModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-lg">
      <div class="modal-content">
        <div class="modal-header bg-primary text-white">
          <h5 class="modal-title mb-0">{{ selectedCompany?.company?.company_name }} — Drives</h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
        </div>
        <div class="modal-body">
          <div v-if="!selectedCompany?.drives || selectedCompany.drives.length === 0" class="text-center text-muted py-3">
            No placement drives listed for this company yet.
          </div>

          <div v-else class="d-flex flex-column gap-3">
            <div v-for="drive in selectedCompany.drives" :key="drive.id" class="border rounded p-3">
              <div class="d-flex justify-content-between align-items-start mb-2 flex-wrap gap-2">
                <div>
                  <h6 class="fw-bold mb-1">{{ drive.title }}</h6>
                  <span class="badge bg-secondary me-1">{{ drive.location }}</span>
                  <span class="badge bg-info text-dark">CTC: {{ drive.package }} LPA</span>
                </div>
                <button 
                  @click="$emit('apply', drive)" 
                  class="btn btn-primary btn-sm"
                  :disabled="isApplied(drive.id) || !student.resume_uploaded || drive.is_eligible === false"
                >
                  <span v-if="isApplied(drive.id)">Applied</span>
                  <span v-else-if="drive.is_eligible === false">Ineligible</span>
                  <span v-else>Apply Now</span>
                </button>
              </div>

              <p class="small text-secondary mb-2" v-if="drive.description">{{ drive.description }}</p>

              <div class="row g-2 small bg-light p-2 rounded text-muted">
                <div class="col-6 col-sm-3"><strong>Min CGPA:</strong> {{ drive.eligible_cgpa }}</div>
                <div class="col-6 col-sm-3"><strong>Branch:</strong> {{ drive.eligible_branch }}</div>
                <div class="col-6 col-sm-3"><strong>Max Age:</strong> {{ drive.eligible_age }} yrs</div>
                <div class="col-6 col-sm-3"><strong>Deadline:</strong> {{ formatDate(drive.application_deadline) }}</div>
              </div>
            </div>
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
const props = defineProps({
  selectedCompany: Object,
  student: Object,
  applications: Array
});

defineEmits(['apply']);

const isApplied = (driveId) => props.applications.some(app => app.drive?.id === driveId);
const formatDate = (dateStr) => dateStr ? new Date(dateStr).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' }) : 'N/A';
</script>