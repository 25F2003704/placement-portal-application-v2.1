<template>
  <div class="dashboard-shell d-flex min-vh-100 position-relative">
    <!-- Soft Frosted Blur Background -->
    <div class="dashboard-frosted-bg" aria-hidden="true"></div>

    <!-- Mobile Sidebar Backdrop -->
    <div
      v-if="mobileOpen"
      class="sidebar-backdrop d-lg-none"
      @click="mobileOpen = false"
    ></div>

    <!-- Left Floating Collapsible Sidebar -->
    <aside
      class="portal-sidebar d-flex flex-column justify-content-between"
      :class="{ 'is-open': mobileOpen, 'is-collapsed': isCollapsed }"
    >
      <div>
        <!-- Brand Header + Desktop Collapse Toggle -->
        <div class="sidebar-brand d-flex align-items-center justify-content-between px-3 py-3">
          <PlacePathLogo
            v-if="!isCollapsed"
            :size="36"
            :show-tagline="true"
            :show-version="true"
          />
          <PlacePathLogo
            v-else
            :size="34"
            :show-tagline="false"
            :show-version="false"
            :icon-only="true"
            class="mx-auto"
          />

          <button
            type="button"
            class="btn-collapse d-none d-lg-inline-flex"
            :aria-label="isCollapsed ? 'Expand sidebar' : 'Collapse sidebar'"
            :title="isCollapsed ? 'Expand sidebar' : 'Collapse sidebar'"
            @click="isCollapsed = !isCollapsed"
          >
            <PanelLeftOpen v-if="isCollapsed" :size="16" />
            <PanelLeftClose v-else :size="16" />
          </button>

          <button
            type="button"
            class="btn-close btn-close-white d-lg-none"
            aria-label="Close navigation"
            @click="mobileOpen = false"
          ></button>
        </div>

        <!-- Role Indicator -->
        <div v-if="!isCollapsed" class="px-3 pt-2 pb-3">
          <div class="role-workspace-pill d-flex align-items-center justify-content-between">
            <span class="text-uppercase fw-bold" style="font-size: 0.65rem; letter-spacing: 0.08em; color: rgba(255,255,255,0.6);">
              Workspace
            </span>
            <span class="role-badge">{{ roleLabel }}</span>
          </div>
        </div>

        <!-- Primary Navigation -->
        <nav class="px-2 pt-2 d-flex flex-column gap-1" aria-label="Dashboard navigation">
          <button
            v-for="item in navItems"
            :key="item.id"
            type="button"
            class="sidebar-nav-item"
            :class="{ active: activeNav === item.id, 'justify-content-center px-0': isCollapsed }"
            :title="isCollapsed ? item.label : undefined"
            @click="selectNav(item.id)"
          >
            <span class="d-flex align-items-center gap-2 min-w-0">
              <component :is="item.icon" :size="18" class="flex-shrink-0" />
              <span v-if="!isCollapsed" class="text-truncate">{{ item.label }}</span>
            </span>
            <span v-if="!isCollapsed && item.badge !== undefined && item.badge !== null" class="nav-count-badge">
              {{ item.badge }}
            </span>
          </button>
        </nav>

        <!-- Optional Sidebar CTA Slot -->
        <div v-if="!isCollapsed && $slots['sidebar-cta']" class="px-3 mt-4">
          <slot name="sidebar-cta" />
        </div>
      </div>

      <!-- Bottom User Card & Logout -->
      <div class="sidebar-footer p-3" :class="{ 'px-2': isCollapsed }">
        <div
          class="user-mini-card d-flex align-items-center gap-2 mb-2"
          :class="{ 'justify-content-center px-0': isCollapsed }"
          :title="isCollapsed ? (userName || roleLabel) : undefined"
        >
          <div class="user-mini-avatar">
            {{ (userName || roleLabel || "U").charAt(0).toUpperCase() }}
          </div>
          <div v-if="!isCollapsed" class="min-w-0 flex-grow-1">
            <div class="small fw-semibold text-white text-truncate">{{ userName || roleLabel }}</div>
            <div class="text-truncate" style="font-size: 0.7rem; color: rgba(255,255,255,0.58);">
              {{ userSubtitle || "Active session" }}
            </div>
          </div>
        </div>
        <button
          type="button"
          class="btn btn-sidebar-logout btn-sm w-100"
          :title="isCollapsed ? 'Sign Out' : undefined"
          @click="$emit('logout')"
        >
          <LogOut :size="14" />
          <span v-if="!isCollapsed">Sign Out</span>
        </button>
      </div>
    </aside>

    <!-- Main Workspace Area -->
    <div class="workspace-main flex-grow-1 d-flex flex-column min-w-0">
      <!-- Floating Top Command Bar -->
      <div class="floating-topbar-wrap sticky-top px-3 px-md-4 pt-3">
        <header class="workspace-topbar px-3 py-2 d-flex flex-wrap align-items-center justify-content-between gap-2">
          <!-- Left: Menu + Title -->
          <div class="topbar-left d-flex align-items-center gap-2 min-w-0">
            <button
              type="button"
              class="btn btn-outline-ink btn-sm d-lg-none px-2 flex-shrink-0"
              aria-label="Open navigation"
              @click="mobileOpen = true"
            >
              <Menu :size="18" />
            </button>
            <div class="d-flex align-items-center gap-2 min-w-0">
              <span class="topbar-breadcrumb d-none d-xl-inline">{{ roleLabel }}</span>
              <span class="topbar-sep d-none d-xl-inline">/</span>
              <h6 class="fw-bold mb-0 text-dark text-truncate">{{ pageTitle }}</h6>
            </div>
          </div>

          <!-- Dead-Centre Categorized Search -->
          <div v-if="searchable" class="topbar-center d-flex justify-content-center">
            <SearchAutocomplete
              :model-value="searchValue"
              :placeholder="searchPlaceholder"
              :groups="searchGroups"
              @update:model-value="$emit('update:searchValue', $event)"
              @select="$emit('selectSearchItem', $event)"
            />
          </div>

          <!-- Right: Actions -->
          <div class="topbar-right d-flex align-items-center justify-content-end gap-2 flex-wrap flex-lg-nowrap">
            <slot name="topbar-actions" />
          </div>
        </header>
      </div>

      <!-- Main Content -->
      <main class="workspace-content flex-grow-1 p-3 p-md-4">
        <div class="container-fluid px-0 mx-auto" style="max-width: 1280px;">
          <slot />
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { Menu, LogOut, PanelLeftClose, PanelLeftOpen } from "lucide-vue-next";
import PlacePathLogo from "./PlacePathLogo.vue";
import SearchAutocomplete from "./SearchAutocomplete.vue";

defineProps({
  roleLabel: { type: String, required: true },
  pageTitle: { type: String, default: "Overview" },
  navItems: { type: Array, default: () => [] },
  activeNav: { type: String, default: "" },
  userName: { type: String, default: "" },
  userSubtitle: { type: String, default: "" },
  searchable: { type: Boolean, default: false },
  searchValue: { type: String, default: "" },
  searchPlaceholder: { type: String, default: "Search..." },
  searchGroups: { type: Array, default: () => [] },
});

const emit = defineEmits(["update:activeNav", "update:searchValue", "selectSearchItem", "logout"]);

const mobileOpen = ref(false);
const isCollapsed = ref(false);

function selectNav(id) {
  emit("update:activeNav", id);
  mobileOpen.value = false;
}
</script>

<style scoped>
.dashboard-shell {
  background: #0B0F17;
}

.dashboard-frosted-bg {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background:
    radial-gradient(circle at 14% 18%, rgba(164, 184, 212, 0.45) 0%, rgba(164, 184, 212, 0) 48%),
    radial-gradient(circle at 86% 82%, rgba(232, 189, 168, 0.36) 0%, rgba(232, 189, 168, 0) 50%),
    linear-gradient(135deg, #dde3ec 0%, #e5e9f0 50%, #dce3ec 100%);
}

.dashboard-frosted-bg::after {
  content: "";
  position: absolute;
  inset: 0;
  backdrop-filter: blur(40px);
  -webkit-backdrop-filter: blur(40px);
  background: rgba(235, 239, 245, 0.28);
}

.workspace-main {
  position: relative;
}

.portal-sidebar {
  width: 256px;
  flex-shrink: 0;
  background: rgba(16, 21, 33, 0.56);
  backdrop-filter: blur(22px) saturate(135%);
  -webkit-backdrop-filter: blur(22px) saturate(135%);
  color: #FFFFFF;
  border: 1px solid rgba(255, 255, 255, 0.11);
  border-radius: 14px;
  margin: 12px 0 12px 12px;
  position: sticky;
  top: 12px;
  height: calc(100vh - 24px);
  z-index: 1030;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.08),
    0 12px 32px -18px rgba(0, 0, 0, 0.6);
  transition: width 0.24s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.26s cubic-bezier(0.22, 1, 0.36, 1);
  overflow: hidden;
}

.portal-sidebar.is-collapsed {
  width: 74px;
}

.sidebar-brand {
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  gap: 0.4rem;
}

.portal-sidebar.is-collapsed .sidebar-brand {
  flex-direction: column;
  gap: 0.5rem;
  padding-left: 0.5rem !important;
  padding-right: 0.5rem !important;
}

.btn-collapse {
  width: 28px;
  height: 28px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(255, 255, 255, 0.06);
  color: rgba(255, 255, 255, 0.78);
  border-radius: 7px;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  flex-shrink: 0;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.btn-collapse:hover {
  background: rgba(239, 131, 84, 0.24);
  color: #FFFFFF;
}

.role-workspace-pill {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: var(--radius-md, 8px);
  padding: 0.42rem 0.7rem;
}

.role-badge {
  background: rgba(239, 131, 84, 0.2);
  color: #FFBA9B;
  font-size: 0.68rem;
  font-weight: 700;
  padding: 0.14rem 0.5rem;
  border-radius: 6px;
}

.sidebar-nav-item {
  width: 100%;
  border: none;
  background: transparent;
  color: rgba(255, 255, 255, 0.72);
  font-size: 0.87rem;
  font-weight: 600;
  padding: 0.64rem 0.85rem;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  cursor: pointer;
  position: relative;
  transition: background-color 0.22s ease,
    color 0.22s ease,
    transform 0.36s cubic-bezier(0.34, 1.56, 0.64, 1),
    border-radius 0.28s ease;
}

.sidebar-nav-item:hover {
  background: rgba(255, 255, 255, 0.08);
  color: #FFFFFF;
  transform: translateX(3px) scale(1.01, 0.99);
}

.sidebar-nav-item:active {
  transform: scale(0.96, 1.03);
}

.portal-sidebar.is-collapsed .sidebar-nav-item:hover {
  transform: scale(1.06);
}

.sidebar-nav-item.active {
  background: rgba(239, 131, 84, 0.18);
  color: #FFFFFF;
  border-radius: 14px 4px 4px 14px;
  animation: gooeyNavMorph 0.44s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.portal-sidebar.is-collapsed .sidebar-nav-item.active {
  border-radius: 12px;
}

.sidebar-nav-item.active::before {
  content: "";
  position: absolute;
  left: 0;
  top: 16%;
  bottom: 16%;
  width: 4px;
  border-radius: 0 6px 6px 0;
  background: #EF8354;
}

@keyframes gooeyNavMorph {
  0% {
    transform: scaleX(0.93) scaleY(1.06);
  }
  55% {
    transform: scaleX(1.03) scaleY(0.97);
  }
  100% {
    transform: scaleX(1) scaleY(1);
  }
}

.nav-count-badge {
  font-family: var(--font-mono, monospace);
  font-size: 0.7rem;
  font-weight: 700;
  background: rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.85);
  padding: 0.12rem 0.45rem;
  border-radius: 6px;
}

.sidebar-nav-item.active .nav-count-badge {
  background: #EF8354;
  color: #FFFFFF;
}

.sidebar-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.user-mini-card {
  background: rgba(255, 255, 255, 0.05);
  border-radius: var(--radius-md, 8px);
  padding: 0.55rem 0.65rem;
}

.user-mini-avatar {
  width: 34px;
  height: 34px;
  border-radius: 8px;
  background: #EF8354;
  color: #FFFFFF;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.btn-sidebar-logout {
  background: rgba(255, 255, 255, 0.07);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: rgba(255, 255, 255, 0.85);
}

.btn-sidebar-logout:hover {
  background: rgba(220, 38, 38, 0.22);
  border-color: rgba(220, 38, 38, 0.45);
  color: #FFFFFF;
}

/* Floating Top Command Bar */
.floating-topbar-wrap {
  z-index: 1020;
  pointer-events: none;
}

.workspace-topbar {
  pointer-events: auto;
  background: rgba(255, 255, 255, 0.62);
  backdrop-filter: blur(22px) saturate(140%);
  -webkit-backdrop-filter: blur(22px) saturate(140%);
  border: 1px solid rgba(255, 255, 255, 0.78);
  border-radius: 12px;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.7),
    0 8px 24px -14px rgba(30, 41, 59, 0.14);
  min-height: 58px;
}

@media (min-width: 992px) {
  .workspace-topbar {
    display: grid !important;
    grid-template-columns: minmax(0, 1fr) minmax(260px, 420px) minmax(0, 1fr);
    align-items: center;
    gap: 0.75rem;
  }

  .topbar-center {
    width: 100%;
  }
}

@media (max-width: 991.98px) {
  .topbar-center {
    order: 3;
    width: 100%;
  }
}

.topbar-breadcrumb {
  font-size: 0.78rem;
  font-weight: 600;
  color: #64748b;
}

.topbar-sep {
  color: #94a3b8;
  font-size: 0.8rem;
}

.sidebar-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.45);
  z-index: 1035;
}

@media (max-width: 991.98px) {
  .portal-sidebar {
    position: fixed;
    left: 0;
    top: 0;
    margin: 0;
    width: 256px !important;
    height: 100vh;
    border-radius: 0 14px 14px 0;
    transform: translateX(-100%);
  }

  .portal-sidebar.is-open {
    transform: translateX(0);
  }
}
</style>
