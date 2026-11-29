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
