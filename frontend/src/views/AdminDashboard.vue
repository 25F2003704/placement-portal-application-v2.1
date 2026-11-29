<template>
    <div class="bg-light min-vh-100 pb-4">
        <!-- NAVBAR -->
        <nav class="navbar navbar-dark bg-dark px-3 mb-3 d-flex flex-wrap gap-2 align-items-center">
            <span class="navbar-brand fw-bold me-auto">Placement Portal - Admin</span>
            <input type="text" class="form-control form-control-sm w-auto flex-grow-1 max-w-sm"
                placeholder="Search student email, company, drive..." v-model="searchQuery" />
            <button class="btn btn-outline-light btn-sm ms-auto" @click="handleLogout">Logout</button>
        </nav>

        <div class="container-fluid px-3">
            <!-- ADMIN INFO AND STATS -->
            <div class="row g-2 mb-3">
                <div class="col-12 col-md-4">
                    <div class="card p-2 shadow-sm h-100">
                        <small class="text-secondary fw-bold">Admin Profile</small>
                        <p class="mb-0 small"><strong>Email:</strong> {{ admin.email || "N/A" }}</p>
                    </div>
                </div>

                <div class="col-12 col-md-8">
                    <div class="row text-center g-2">
                        <div class="col-6 col-sm-3">
                            <div class="card p-2 shadow-sm"><small class="text-muted">Students</small>
                                <h5 class="text-primary fw-bold mb-0">{{ stats.total_students || 0 }}</h5>
                            </div>
                        </div>
                        <div class="col-6 col-sm-3">
                            <div class="card p-2 shadow-sm"><small class="text-muted">Companies</small>
                                <h5 class="text-warning fw-bold mb-0">{{ stats.total_companies || 0 }}</h5>
                            </div>
                        </div>
                        <div class="col-6 col-sm-3">
                            <div class="card p-2 shadow-sm"><small class="text-muted">Drives</small>
                                <h5 class="text-success fw-bold mb-0">{{ stats.total_drives || 0 }}</h5>
                            </div>
                        </div>
                        <div class="col-6 col-sm-3">
                            <div class="card p-2 shadow-sm"><small class="text-muted">Applications</small>
                                <h5 class="text-danger fw-bold mb-0">{{ stats.total_applications || 0 }}</h5>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- COMPANIES TABLE -->
            <div class="card p-3 shadow-sm mb-3">
                <h6 class="fw-bold mb-2">Companies</h6>
                <div class="table-responsive">
                    <table class="table table-bordered table-sm align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th>#</th>
                                <th>Company Name</th>
                                <th>Email</th>
                                <th>HR Name</th>
                                <th>Website</th>
                                <th>Status</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(company, index) in filteredCompanies" :key="company.id">
                                <td>{{ index + 1 }}</td>
                                <td>{{ company.company_name }}</td>
                                <td>{{ company.email }}</td>
                                <td>{{ company.hr_name }}</td>
                                <td><a :href="company.website" target="_blank" v-if="company.website">{{ company.website
                                        }}</a><span v-else>-</span></td>
                                <td>
                                    <span class="badge" :class="{
                                        'bg-warning text-dark': company.approval_status === 'Pending' && !company.is_blacklisted,
                                        'bg-success': company.approval_status === 'Approved' && !company.is_blacklisted,
                                        'bg-dark': company.is_blacklisted,
                                        'bg-danger': company.approval_status === 'Rejected' && !company.is_blacklisted
                                    }">{{ company.is_blacklisted ? "Blocked" : company.approval_status }}</span>
                                </td>
                                <td>
                                    <template v-if="company.approval_status === 'Pending'">
                                        <button class="btn btn-success btn-sm py-0 me-1"
                                            @click="approve(company.id)">Approve</button>
                                        <button class="btn btn-danger btn-sm py-0"
                                            @click="reject(company.id)">Reject</button>
                                    </template>
                                    <button v-else-if="company.approval_status === 'Approved'" class="btn btn-sm py-0"
                                        :class="company.is_blacklisted ? 'btn-secondary' : 'btn-warning'"
                                        @click="blockCompany(company.id)">
                                        {{ company.is_blacklisted ? "Unblock" : "Block" }}
                                    </button>
                                    <small v-else class="text-muted">No Action</small>
                                </td>
                            </tr>
                            <tr v-if="filteredCompanies.length === 0">
                                <td colspan="7" class="text-center text-muted">No companies found</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- STUDENTS TABLE -->
            <div class="card p-3 shadow-sm mb-3">
                <h6 class="fw-bold mb-2">Students</h6>
                <div class="table-responsive">
                    <table class="table table-bordered table-sm align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th>#</th>
                                <th>Name</th>
                                <th>Email</th>
                                <th>Phone</th>
                                <th>Branch</th>
                                <th>CGPA</th>
                                <th>Status</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(student, index) in filteredStudents" :key="student.id">
                                <td>{{ index + 1 }}</td>
                                <td>{{ student.name }}</td>
                                <td>{{ student.email }}</td>
                                <td>{{ student.phone }}</td>
                                <td>{{ student.branch }}</td>
                                <td>{{ student.cgpa }}</td>
                                <td><span class="badge" :class="student.is_blacklisted ? 'bg-dark' : 'bg-success'">{{
                                    student.is_blacklisted ? "Blocked" : "Active" }}</span></td>
                                <td>
                                    <button class="btn btn-sm py-0"
                                        :class="student.is_blacklisted ? 'btn-secondary' : 'btn-warning'"
                                        @click="blockStudent(student.id)">
                                        {{ student.is_blacklisted ? "Unblock" : "Block" }}
                                    </button>
                                </td>
                            </tr>
                            <tr v-if="filteredStudents.length === 0">
                                <td colspan="8" class="text-center text-muted">No students found</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- DRIVES TABLE -->
            <div class="card p-3 shadow-sm mb-3">
                <h6 class="fw-bold mb-2">Placement Drives</h6>
                <div class="table-responsive">
                    <table class="table table-bordered table-sm align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th>#</th>
                                <th>Company</th>
                                <th>Job Title</th>
                                <th>Package</th>
                                <th>Approval</th>
                                <th>Drive Status</th>
                                <th>View</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(item, index) in filteredDrives" :key="item.drive.id">
                                <td>{{ index + 1 }}</td>
                                <td>{{ item.company.company_name }}</td>
                                <td>{{ item.drive.title }}</td>
                                <td>{{ item.drive.package }}</td>
                                <td><span class="badge"
                                        :class="{ 'bg-warning text-dark': item.drive.status === 'Pending',
                                         'bg-success': item.drive.status === 'Approved', 'bg-danger': item.drive.status === 'Rejected' }">
                                        {{item.drive.status }}</span></td>
                                <td><span class="badge"
                                        :class="item.drive.drive_status === 'Closed' ? 'bg-danger' : 'bg-primary'">{{
                                        item.drive.drive_status }}</span></td>
                                <td><button class="btn btn-outline-primary btn-sm py-0"
                                        @click="openDriveDetails(item)">View</button></td>
                                <td>
                                    <template v-if="item.drive.status === 'Pending'">
                                        <button class="btn btn-success btn-sm py-0 me-1"
                                            @click="approveDriveAction(item.drive.id)">Approve</button>
                                        <button class="btn btn-danger btn-sm py-0"
                                            @click="rejectDriveAction(item.drive.id)">Reject</button>
                                    </template>
                                    <button
                                        v-else-if="item.drive.status === 'Approved' && item.drive.drive_status === 'Open'"
                                        class="btn btn-warning btn-sm py-0"
                                        @click="closeDriveAction(item.drive.id)">Close
                                        Drive</button>
                                    <button
                                        v-else-if="item.drive.status === 'Approved' && item.drive.drive_status === 'Closed'"
                                        class="btn btn-secondary btn-sm py-0" disabled>Closed</button>
                                    <button v-else class="btn btn-danger btn-sm py-0" disabled>Rejected</button>
                                </td>
                            </tr>
                            <tr v-if="filteredDrives.length === 0">
                                <td colspan="8" class="text-center text-muted">No drives found</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- APPLICANTS TABLE -->
            <div class="card p-3 shadow-sm mb-3">
                <h6 class="fw-bold mb-2">Applications</h6>
                <div class="table-responsive">
                    <table class="table table-bordered table-sm align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th>#</th>
                                <th>Student Name</th>
                                <th>Student Email</th>
                                <th>Drive Title</th>
                                <th>Company</th>
                                <th>Status</th>
                                <th>Applied Date</th>
                                <th>View</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="(app, index) in filteredApplicants" :key="app.id">
                                <td>{{ index + 1 }}</td>
                                <td>{{ app.student.name }}</td>
                                <td>{{ app.student.email }}</td>
                                <td>{{ app.drive.title }}</td>
                                <td>{{ app.company.company_name }}</td>
                                <td><span class="badge bg-info text-dark">{{ app.application.status }}</span></td>
                                <td>{{ app.application.applied_date }}</td>
                                <td><button class="btn btn-outline-primary btn-sm py-0"
                                        @click="openApplicationDetails(app)">View</button></td>
                            </tr>
                            <tr v-if="filteredApplicants.length === 0">
                                <td colspan="8" class="text-center text-muted">No applications found</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <ApplicationDetailsModal :show="showAppModal" :applicationData="selectedApplication"
            @close="showAppModal = false" @download-resume="downloadResume" />
            
        <DriveDetailsModal :show="showDriveModal" :driveData="selectedDrive" @close="showDriveModal = false" />
    </div>
</template>

<script setup>
import DriveDetailsModal from "../components/modals/adminDashboard/DriveDetailsModal.vue"
import ApplicationDetailsModal from "../components/modals/adminDashboard/ApplicationDetailsModal.vue"
import { ref, onMounted, computed } from "vue";
import { useRouter } from "vue-router";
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
    viewResume
} from "../services/admin";


const admin = ref({});
const stats = ref({});
const companies = ref([]);
const students = ref([]);
const drives = ref([]);
const applications = ref([]);
const searchQuery = ref("");
const selectedDrive = ref(null);
const showDriveModal = ref(false);
const selectedApplication = ref(null)
const showAppModal = ref(false)

const router = useRouter();

async function loadDashboard() {
    const [
        dashboard,
        companyResponse,
        studentResponse,
        driveResponse,
        applicationResponse
    ] = await Promise.all([
        getAdminDashboard(),
        getCompanies(),
        getStudents(),
        getDrives(),
        getApplications()
    ]);

    if (dashboard?.success) {
        admin.value = dashboard.admin;
        stats.value = dashboard.stats;
    }

    if (companyResponse?.success) {
        companies.value = companyResponse.companies;
    }

    if (studentResponse?.success) {
        students.value = studentResponse.students;
    }

    if (driveResponse?.success) {
        drives.value = driveResponse.drives;
    }

    if (applicationResponse?.success) {
        applications.value = applicationResponse.applications;
    }
}


// Action Handlers...............................

async function approve(id) {
    const response = await approveCompany(id);
    alert(response.message);
    await loadDashboard();
}

async function reject(id) {
    const response = await rejectCompany(id);
    alert(response.message);
    await loadDashboard();
}

async function blockCompany(id) {
    const response = await toggleCompanyBlock(id);
    alert(response.message);
    await loadDashboard();
}

async function blockStudent(id) {
    const response = await toggleStudentBlock(id);
    alert(response.message);
    await loadDashboard();
}

async function approveDriveAction(id) {
    const response = await approveDrive(id);
    alert(response.message);
    await loadDashboard();
}

async function rejectDriveAction(id) {
    const response = await rejectDrive(id);
    alert(response.message);
    await loadDashboard();
}
async function closeDriveAction(id) {

    if (!confirm("Close this placement drive?")) { return }
    const response = await closeDriveAdmin(id)
    alert(response.message)
    if (response.success) {
        await loadDashboard()
    }

}

function handleLogout() {
    logout(router);
}
function openDriveDetails(driveItem) {
    selectedDrive.value = driveItem;
    showDriveModal.value = true;
}

function openApplicationDetails(application) {
    selectedApplication.value = application
    showAppModal.value = true

}

async function downloadResume(studentId) {
    await viewResume(studentId)

}

// Computed Filters for Search...........................
const filteredCompanies = computed(() => {
    const q = searchQuery.value.toLowerCase().trim();
    if (!q) return companies.value;

    return companies.value.filter(
        (c) =>
            (c.company_name && c.company_name.toLowerCase().includes(q)) ||
            (c.email && c.email.toLowerCase().includes(q)) ||
            (c.hr_name && c.hr_name.toLowerCase().includes(q))
    );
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
    if (!q) return drives.value;

    return drives.value.filter(
        (item) =>
            (item.drive.title && item.drive.title.toLowerCase().includes(q)) ||
            (item.company.company_name && item.company.company_name.toLowerCase().includes(q)) ||
            (item.company.email && item.company.email.toLowerCase().includes(q))
    );
});

const filteredApplicants = computed(() => {
    const q = searchQuery.value.toLowerCase().trim();
    if (!q) return applications.value;

    return applications.value.filter(
        (app) =>
            (app.student.name && app.student.name.toLowerCase().includes(q)) ||
            (app.student.email && app.student.email.toLowerCase().includes(q)) ||
            (app.company.company_name && app.company.company_name.toLowerCase().includes(q)) ||
            (app.company.email && app.company.email.toLowerCase().includes(q)) ||
            (app.drive.title && app.drive.title.toLowerCase().includes(q))
    );
});

onMounted(() => {
    loadDashboard();
});
</script>
