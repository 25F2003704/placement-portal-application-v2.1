<template>
    <div class="modal fade show d-block" tabindex="-1" style="background-color: rgba(0, 0, 0, 0.5);" v-if="show">
        <div class="modal-dialog modal-lg">
            <div class="modal-content" v-if="applicationData">
                <div class="modal-header">
                    <h5 class="modal-title">Placement Application Details</h5>
                    <button type="button" class="btn-close" @click="$emit('close')"></button>
                </div>

                <div class="modal-body">
                    <!-- Student Information -->
                    <h6 class="fw-bold">Student Information</h6>
                    <hr />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Name:</strong> {{ applicationData.student?.name || 'N/A' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Email:</strong> {{ applicationData.student?.email || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Phone:</strong> {{ applicationData.student?.phone || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Age:</strong> {{ applicationData.student?.age || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Branch:</strong> {{ applicationData.student?.branch || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>CGPA:</strong> {{ applicationData.student?.cgpa || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Resume Status:</strong>
                            <span class="ms-1">
                                {{ applicationData.student?.resume_uploaded ? 'Uploaded' : 'Not Uploaded' }}
                            </span>
                        </div>
                        <div class="col-md-6 mt-2" v-if="applicationData.student?.resume_uploaded">
                            <button class="btn btn-primary btn-sm"
                                @click="$emit('download-resume', applicationData.student.id)">
                                Download Resume
                            </button>
                        </div>
                    </div>

                    <!-- Company Information -->
                    <h6 class="fw-bold">Company Information</h6>
                    <hr />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Company Name:</strong> {{ applicationData.company?.company_name || 'N/A' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Website:</strong> {{ applicationData.company?.website || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>HR Name:</strong> {{ applicationData.company?.hr_name || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Email:</strong> {{ applicationData.company?.email || 'N/A' }}
                        </div>
                    </div>

                    <!-- Drive Information -->
                    <h6 class="fw-bold">Drive Information</h6>
                    <hr />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Job Title:</strong> {{ applicationData.drive?.title || 'N/A' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Package:</strong> {{ applicationData.drive?.package || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Location:</strong> {{ applicationData.drive?.location || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Approval Status:</strong> {{ applicationData.drive?.status || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Drive Status:</strong> {{ applicationData.drive?.drive_status || 'N/A' }}
                        </div>
                    </div>

                    <!-- Application Information -->
                    <h6 class="fw-bold">Application Information</h6>
                    <hr />
                    <div class="row mb-2">
                        <div class="col-md-6">
                            <strong>Applied Date:</strong> {{ applicationData.application?.applied_date || 'N/A' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Current Status:</strong> {{ applicationData.application?.status || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Interview Date:</strong> {{ applicationData.application?.interview_date || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Interview Time:</strong> {{ applicationData.application?.interview_time || 'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Interview Location:</strong> {{ applicationData.application?.interview_location ||
                                'N/A' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Meeting Link:</strong>
                            <a v-if="applicationData.application?.meet_link"
                                :href="applicationData.application.meet_link" target="_blank" class="ms-1">
                                Join Meeting
                            </a>
                            <span v-else class="ms-1">N/A</span>
                        </div>
                    </div>
                </div>

                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary btn-sm" @click="$emit('close')">
                        Close
                    </button>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
defineProps({
    show: Boolean,
    applicationData: Object
});

defineEmits(["close","download-resume"]);
</script>