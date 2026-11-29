
const BASE_URL = "http://localhost:5000/api/admin";

function getHeaders() {

    const token = localStorage.getItem("token");

    return {
        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json"
    };

}


//ADMIN DASHBOARD 

export async function getAdminDashboard() {

    const response = await fetch(`${BASE_URL}/dashboard`, {

        method: "GET",
        headers: getHeaders()

    });

    return response.json();

}


//COMPANIES 

export async function getCompanies() {

    const response = await fetch(`${BASE_URL}/companies`, {

        method: "GET",
        headers: getHeaders()

    });

    return response.json();

}


//STUDENTS 

export async function getStudents() {

    const response = await fetch(`${BASE_URL}/students`, {

        method: "GET",
        headers: getHeaders()

    });

    return response.json();

}

//DRIVES 

export async function getDrives() {

    const response = await fetch(`${BASE_URL}/drives`, {

        method: "GET",
        headers: getHeaders()

    });

    return response.json();

}


//APPLICATIONS 

export async function getApplications() {

    const response = await fetch(`${BASE_URL}/applications`, {

        method: "GET",
        headers: getHeaders()

    });

    return response.json();

}

//APPROVE COMPANY 

export async function approveCompany(id){

    const response = await fetch(`${BASE_URL}/company/${id}/approve`,{

        method:"PUT",
        headers:getHeaders()

    })

    return response.json()

}



//REJECT COMPANY 

export async function rejectCompany(id){

    const response = await fetch(`${BASE_URL}/company/${id}/reject`,{

        method:"PUT",
        headers:getHeaders()

    })

    return response.json()

}



//BLOCK COMPANY 

export async function toggleCompanyBlock(id){

    const response = await fetch(`${BASE_URL}/company/${id}/toggle-block`,{

        method:"PUT",
        headers:getHeaders()

    })

    return response.json()

}

//STUDENT BLOCK 

export async function toggleStudentBlock(id){

    const response = await fetch(`${BASE_URL}/student/${id}/toggle-block`,{

        method:"PUT",

        headers:getHeaders()

    })

    return response.json()

}

//APPROVE DRIVE 

export async function approveDrive(id){

    const response = await fetch(`${BASE_URL}/drive/${id}/approve`,{

        method:"PUT",

        headers:getHeaders()

    })

    return response.json()

}



//REJECT DRIVE 

export async function rejectDrive(id){

    const response = await fetch(`${BASE_URL}/drive/${id}/reject`,{

        method:"PUT",

        headers:getHeaders()

    })

    return response.json()

}
//close DRIVE 
export async function closeDriveAdmin(id){

    const response = await fetch(

        `${BASE_URL}/drive/${id}/close`,

        {

            method: "PATCH",
            headers: getHeaders()

        }

    )

    return response.json()

}
//-------------------------- view resume 
export async function viewResume(studentId){

    const response = await fetch(

        `${BASE_URL}/resume/${studentId}`,

        {
            headers: getHeaders()

        }

    )

    if(!response.ok){
        alert("Resume not found")
        return

    }

    const blob = await response.blob()

    const url = window.URL.createObjectURL(blob)

    window.open(url)
    setTimeout(() => window.URL.revokeObjectURL(url), 60000)

}