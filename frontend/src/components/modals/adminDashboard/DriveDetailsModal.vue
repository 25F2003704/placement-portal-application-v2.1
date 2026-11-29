<template>
    <div class="modal fade show d-block" tabindex="-1" style="background-color: rgba(0, 0, 0, 0.5);" v-if="show">
        <div class="modal-dialog modal-lg">
            <div class="modal-content" v-if="driveData">
                <!-- Header -->
                <div class="modal-header">
                    <h5 class="modal-title">Drive Details</h5>
                    <button type="button" class="btn-close" @click="$emit('close')"></button>
                </div>

                <!-- Body -->
                <div class="modal-body">
                    <!-- Company Information -->
                    <h6>Company Information</h6>
                    <hr class="my-2" />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Company Name:</strong> {{ driveData.company?.company_name || '-' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Website:</strong> {{ driveData.company?.website || '-' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>HR Name:</strong> {{ driveData.company?.hr_name || '-' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Email:</strong> {{ driveData.company?.email || '-' }}
                        </div>
                    </div>

                    <!-- Drive Information -->
                    <h6>Drive Information</h6>
                    <hr class="my-2" />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Role / Title:</strong> {{ driveData.drive?.title || '-' }}
                        </div>
                        <div class="col-md-6">
                            <strong>Package:</strong> {{ driveData.drive?.package || '-' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Location:</strong> {{ driveData.drive?.location || '-' }}
                        </div>
                        <div class="col-md-6 mt-2">
                            <strong>Deadline:</strong> {{ driveData.drive?.deadline || '-' }}
                        </div>
                        <div class="col-md-4 mt-2">
                            <strong>Eligible Branch:</strong> {{ driveData.drive?.eligible_branch || '-' }}
                        </div>
                        <div class="col-md-4 mt-2">
                            <strong>Min CGPA:</strong> {{ driveData.drive?.eligible_cgpa || '-' }}
                        </div>
                        <div class="col-md-4 mt-2">
                            <strong>Max Age:</strong> {{ driveData.drive?.eligible_age || '-' }}
                        </div>
                        <div class="col-12 mt-2">
                            <strong>Description:</strong>
                            <p class="mb-0 text-muted">{{ driveData.drive?.description || 'No description provided.' }}
                            </p>
                        </div>
                    </div>

                    <!-- Current Status -->
                    <h6>Current Status</h6>
                    <hr class="my-2" />
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <strong>Approval Status:</strong>
                            <span class="badge ms-2" :class="{
                                'bg-warning text-dark': driveData.drive?.status === 'Pending',
                                'bg-success': driveData.drive?.status === 'Approved',
                                'bg-danger': driveData.drive?.status === 'Rejected'
                            }">
                                {{ driveData.drive?.status }}
                            </span>
                        </div>
                        <div class="col-md-6">
                            <strong>Drive Status:</strong>
                            <span class="badge ms-2" :class="{
                                'bg-primary': driveData.drive?.drive_status === 'Open',
                                'bg-secondary': driveData.drive?.drive_status === 'Closed'
                            }">
                                {{ driveData.drive?.drive_status }}
                            </span>
                        </div>
                    </div>

                    <!-- Statistics -->
                    <h6>Statistics</h6>
                    <hr class="my-2" />
                    <div class="row text-center my-2">
                        <div class="col-3">
                            <div class="border p-2 rounded">
                                <small class="text-muted d-block">Applicants</small>
                                <strong class="fs-5">{{ driveData.drive?.applicant_count || 0 }}</strong>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="border p-2 rounded">
                                <small class="text-muted d-block">Shortlisted</small>
                                <strong class="fs-5 text-warning">{{ driveData.drive?.shortlisted_count || 0 }}</strong>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="border p-2 rounded">
                                <small class="text-muted d-block">Selected</small>
                                <strong class="fs-5 text-success">{{ driveData.drive?.selected_count || 0 }}</strong>
                            </div>
                        </div>
                        <div class="col-3">
                            <div class="border p-2 rounded">
                                <small class="text-muted d-block">Rejected</small>
                                <strong class="fs-5 text-danger">{{ driveData.drive?.rejected_count || 0 }}</strong>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Footer Actions -->
                <div class="modal-footer">
                    <button class="btn btn-secondary" @click="$emit('close')">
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
    driveData: Object
});

defineEmits(["close"]);
</script>