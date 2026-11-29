import { createRouter, createWebHistory } from "vue-router"

import LoginView from "../views/LoginView.vue"
import StudentRegisterView from "../views/StudentRegisterView.vue"
import CompanyRegisterView from "../views/CompanyRegisterView.vue"
import StudentDashboard from "../views/StudentDashboard.vue"
import CompanyDashboard from "../views/CompanyDashboard.vue"
import AdminDashboard from "../views/AdminDashboard.vue"
const routes = [

  {
    path: "/",
    redirect: "/login"
  },

  {
    path: "/login",
    name: "Login",
    component: LoginView
  },

  {
    path: "/student-register",
    name: "StudentRegister",
    component: StudentRegisterView
  },

  {
    path: "/company-register",
    name: "CompanyRegister",
    component: CompanyRegisterView
  },
  {
    path: "/student-dashboard",
    name: "StudentDashboard",
    component: StudentDashboard
  },
  {
    path: "/company-dashboard",
    name: "CompanyDashboard",
    component: CompanyDashboard
  },
  {
    path: "/admin-dashboard",
    name: "AdminDashboard",
    component: AdminDashboard
  },
  

]
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

export default router
