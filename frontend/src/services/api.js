const BASE_URL = "http://localhost:5000/api/auth";


// LOGIN 

export async function login(loginData) {

    const response = await fetch(`${BASE_URL}/login`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        credentials: "include",

        body: JSON.stringify(loginData)

    });

    return response.json();

}


// STUDENT REGISTER 

export async function registerStudent(studentData) {

    const response = await fetch(`${BASE_URL}/student/register`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        credentials: "include",

        body: JSON.stringify(studentData)

    });

    return response.json();

}


// COMPANY REGISTER 

export async function registerCompany(companyData) {

    const response = await fetch(`${BASE_URL}/company/register`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        credentials: "include",

        body: JSON.stringify(companyData)

    });

    return response.json();

}


// #59: CHANGE & FORGOT PASSWORD

export async function changePassword(payload) {
    try {
        const token = localStorage.getItem("token");
        const response = await fetch(`${BASE_URL}/change-password`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify(payload),
        });
        return await response.json();
    } catch {
        return { success: false, message: "Change password endpoint not reachable." };
    }
}

export async function forgotPassword(email) {
    try {
        const response = await fetch(`${BASE_URL}/forgot-password`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email }),
        });
        return await response.json();
    } catch {
        return { success: false, message: "Forgot password endpoint not reachable." };
    }
}

export async function resetPassword(payload) {
    try {
        const response = await fetch(`${BASE_URL}/reset-password`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });
        return await response.json();
    } catch {
        return { success: false, message: "Reset password endpoint not reachable." };
    }
}
