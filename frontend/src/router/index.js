import { createRouter, createWebHistory } from "vue-router"

import HeroView from "../views/HeroView.vue"
import LoginView from "../views/LoginView.vue"
import StudentRegisterView from "../views/StudentRegisterView.vue"
import CompanyRegisterView from "../views/CompanyRegisterView.vue"
import StudentDashboard from "../views/StudentDashboard.vue"
import CompanyDashboard from "../views/CompanyDashboard.vue"
import AdminDashboard from "../views/AdminDashboard.vue"
const routes = [

  {
    path: "/",
    name: "Home",
    component: HeroView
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
    component: StudentDashboard,
    meta: { requiresAuth: true, role: "student" }
  },
  {
    path: "/company-dashboard",
    name: "CompanyDashboard",
    component: CompanyDashboard,
    meta: { requiresAuth: true, role: "company" }
  },
  {
    path: "/admin-dashboard",
    name: "AdminDashboard",
    component: AdminDashboard,
    meta: { requiresAuth: true, role: "admin" }
  },
  

]
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

router.beforeEach((to) => {
  const token = localStorage.getItem("token")
  const role = localStorage.getItem("role")

  if (to.meta.requiresAuth) {
    if (!token) {
      return "/login"
    }
    if (to.meta.role && role && role !== to.meta.role) {
      if (role === "student") return "/student-dashboard"
      if (role === "company") return "/company-dashboard"
      if (role === "admin") return "/admin-dashboard"
      return "/login"
    }
  }
})

export default router
