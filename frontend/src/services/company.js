const BASE_URL="http://localhost:5000/api/company"

function getHeaders(){

    const token=localStorage.getItem("token")

    return{

        "Authorization":`Bearer ${token}`,
        "Content-Type":"application/json"

    }

}



// DASHBOARD 

export async function getCompanyDashboard(){

    const response=await fetch(`${BASE_URL}/dashboard`,

        {
            method:"GET",
            headers:getHeaders()
        }

    )
    return response.json()
}

// CREATE DRIVE 

export async function createDrive(driveData){

    const response = await fetch(`${BASE_URL}/drive`,
        {
            method:"POST",
            headers:getHeaders(),
            body:JSON.stringify(driveData)
        }

    )
    return response.json()

}

// COMPANY DRIVES 

export async function getCompanyDrives() {

    const response = await fetch(`${BASE_URL}/drives`,
        {

            method: "GET",
            headers: getHeaders()

        }

    )
    return response.json()

}

// FETCH APPLICANTS 

export async function getApplicants(){

    const response = await fetch(`${BASE_URL}/applicants`,

        {
            method:"GET",
            headers:getHeaders()
        }

    )

    return response.json()

}

// UPDATE APPLICATION STATUS 

export async function updateApplicationStatus(applicationId, status, extra = {}) {
    const response = await fetch(`${BASE_URL}/application/${applicationId}`, {
        method: "PUT",
        headers: getHeaders(),
        body: JSON.stringify({ status, ...extra }),
    });
    return response.json();
}

// #55: RECRUITER NOTES
export async function saveRecruiterNotes(applicationId, recruiterNotes) {
    try {
        const response = await fetch(`${BASE_URL}/application/${applicationId}/notes`, {
            method: "PATCH",
            headers: getHeaders(),
            body: JSON.stringify({ recruiter_notes: recruiterNotes }),
        });
        if (!response.ok) return { success: false };
        return await response.json();
    } catch {
        return { success: false };
    }
}


// VIEW RESUME 

export async function viewResume(studentId){

    const response = await fetch(`${BASE_URL}/resume/${studentId}`,{headers:getHeaders()})

        if(!response.ok){

        alert("Resume not found")

        return

    }

    const blob = await response.blob()

    const url = window.URL.createObjectURL(blob)

    window.open(url)
    setTimeout(() => window.URL.revokeObjectURL(url), 60000)

}   


// SCHEDULE INTERVIEW 

export async function scheduleInterview(

    applicationId,

    interviewData

){

    const response = await fetch(

        `${BASE_URL}/interview/${applicationId}`,

        {

            method:"PUT",

            headers:getHeaders(),

            body:JSON.stringify(interviewData)

        }

    )

    return response.json()

}
// close drive


export async function closeDrive(id){

    const response = await fetch(

        `${BASE_URL}/drive/${id}/close`,

        {

            method: "PATCH",

            headers: getHeaders()

        }

    )

    return response.json()

}
// edit drive   

export async function editDrive(id, data){
    const response = await fetch(
        `${BASE_URL}/drive/${id}`,
    {
        method:"PUT",

        headers:getHeaders(),

        body:JSON.stringify(data)


    }
)
    return response.json()

}


    

    

    