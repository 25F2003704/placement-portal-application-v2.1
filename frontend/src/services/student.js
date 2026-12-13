const BASE_URL = "http://localhost:5000/api/student";

function getHeaders() {

    const token = localStorage.getItem("token");

    return {

        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json"

    };

}



//  STUDENT DASHBOARD  

export async function getStudentDashboard() {

    const response = await fetch(`${BASE_URL}/dashboard`,

        {method: "GET",
        headers: getHeaders()}

    );

    return response.json();

}

//  STUDENT DRIVES  

export async function getStudentDrives(){

    const response = await fetch(`${BASE_URL}/drives`,

        {
            method:"GET",
            headers:getHeaders()
        }
    )

    return response.json()

}

//  STUDENT APPLICATIONS  

export async function getStudentApplications(){

    const response = await fetch(`${BASE_URL}/applications`,

        {
            method:"GET",
            headers:getHeaders()
        }

    )
    return response.json()

}
//  APPLY  

export async function applyDrive(driveId){

    const response = await fetch(`${BASE_URL}/apply`,

        

        {
            method:"POST",
            headers:getHeaders(),
            body:JSON.stringify({drive_id:driveId})
        
        }

    )

    return response.json()

}
//  UPLOAD RESUME  

export async function uploadResume(file){

    const formData = new FormData()

    formData.append("resume", file)
    const token = localStorage.getItem("token")
    const response = await fetch(`${BASE_URL}/upload_resume`,

        {
            method:"POST",
            headers:{ Authorization:`Bearer ${token}`},
            body:formData

        }
    )

    return response.json()

}

//  UPDATE PROFILE  

export async function updateStudentProfile(profileData){

    const response = await fetch(`${BASE_URL}/profile`,

        {
            method:"PUT",
            headers:getHeaders(),
            body:JSON.stringify(profileData)


        }
    )

    return response.json()

}
//  EXPORT CSV  

export async function exportCSV() {

    const response = await fetch(`${BASE_URL}/export`, {

        method: "POST",

        headers: getHeaders()

    });

    return response.json();

}
//  EXPORT CSV getting 
export async function checkExportStatus(taskId){

    const response = await fetch(

        `${BASE_URL}/export/status/${taskId}`,

        {

            method:"GET",

            headers:getHeaders()

        }

    )

    return response.json()

}
//downloading csv
export async function downloadCSV(filename) {

    const response = await fetch(

        `${BASE_URL}/download/${filename}`,

        {

            method: "GET",

            headers: getHeaders()

        }

    )

    if (!response.ok) {
        throw new Error("Failed to download CSV file")
    }

    return response.blob()

}

// NOTIFICATIONS
export async function getStudentNotifications() {
    try {
        const response = await fetch(`${BASE_URL}/notifications`, {
            method: "GET",
            headers: getHeaders(),
        });
        if (!response.ok) return { success: false, notifications: [] };
        return await response.json();
    } catch {
        return { success: false, notifications: [] };
    }
}

export async function markNotificationRead(notifId) {
    try {
        const response = await fetch(`${BASE_URL}/notifications/${notifId}/read`, {
            method: "PATCH",
            headers: getHeaders(),
        });
        if (!response.ok) return { success: false };
        return await response.json();
    } catch {
        return { success: false };
    }
}

export async function markAllNotificationsRead() {
    try {
        const response = await fetch(`${BASE_URL}/notifications/read-all`, {
            method: "PATCH",
            headers: getHeaders(),
        });
        if (!response.ok) return { success: false };
        return await response.json();
    } catch {
        return { success: false };
    }
}

// #49: SERVER-SYNCED CELEBRATION STATE
export async function markCelebrationSeen(appId) {
    try {
        const response = await fetch(`${BASE_URL}/applications/${appId}/celebration-seen`, {
            method: "PATCH",
            headers: getHeaders(),
        });
        if (!response.ok) return { success: false };
        return await response.json();
    } catch {
        return { success: false };
    }
}

// #53: STUDENT RESUME INLINE PREVIEW
export async function previewStudentResume() {
    try {
        const token = localStorage.getItem("token");
        const response = await fetch(`${BASE_URL}/resume`, {
            method: "GET",
            headers: { Authorization: `Bearer ${token}` },
        });
        if (!response.ok) return { success: false };
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        window.open(url, "_blank", "noopener");
        setTimeout(() => window.URL.revokeObjectURL(url), 60000);
        return { success: true };
    } catch {
        return { success: false };
    }
}