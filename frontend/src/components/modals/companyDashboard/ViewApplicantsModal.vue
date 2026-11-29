<!-- View Applicants Modal -->
 <template>
    <div class="modal fade" id="applicantModal" tabindex="-1" aria-hidden="true">
      <div class="modal-dialog modal-xl">
        <div class="modal-content">
          <div class="modal-header bg-primary text-white">
            <h5 class="modal-title">
              Applicants List {{ selectedDriveId ? `(Drive ID: ${selectedDriveId})` : '(All)' }}
            </h5>
            <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div class="table-responsive">
              <table class="table table-bordered align-middle">
                <thead class="table-light">
                  <tr>
                    <th>Student Name</th>
                    <th>Branch</th>
                    <th>CGPA</th>
                    <th>Current Status</th>
                    <th>Applied Date</th>
                    <th>Action</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-if="filteredApplicants.length === 0">
                    <td colspan="6" class="text-center text-muted">No applicants found for this drive.</td>
                  </tr>
                  <tr v-for="applicant in filteredApplicants" :key="applicant.application_id">
                    <td><strong>{{ applicant.student_name }}</strong></td>
                    <td>{{ applicant.branch }}</td>
                    <td>{{ applicant.cgpa }}</td>
                    <td>
                      <span class="badge" :class="{
                        'bg-warning text-dark': applicant.status === 'Applied',
                        'bg-info text-dark': applicant.status === 'Shortlisted',
                        'bg-primary': applicant.status === 'Interview Scheduled',
                        'bg-success': applicant.status === 'Selected',
                        'bg-danger': applicant.status === 'Rejected'
                      }">
                        {{ applicant.status }}
                      </span>
                    </td>
                    <td>{{ applicant.applied_date || 'N/A' }}</td>
                    <td>
                      <button class="btn btn-sm btn-outline-primary" data-bs-toggle="modal" data-bs-target="#studentDetailsModal" @click="emit('viewApplicant',applicant)">
                        View Details
                      </button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
</template>
<script setup>
const {
    selectedDriveId,
    filteredApplicants
} = defineProps({

    selectedDriveId: Number,
    filteredApplicants: Array

})

const emit = defineEmits([

    "viewApplicant"

])




</script>