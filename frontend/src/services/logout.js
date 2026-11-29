export function logout(router){

    localStorage.removeItem("token")
    localStorage.removeItem("role")
    localStorage.removeItem("user_id")

    router.push("/login")

}