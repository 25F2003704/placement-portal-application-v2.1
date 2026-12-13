<template>
  <div class="dashboard-shell d-flex min-vh-100 position-relative">
    <!-- 80% Opacity GhostFibers Frame (visible through transparent sidebar & 3 outer edges) -->
    <div class="dashboard-frosted-bg" aria-hidden="true">
      <div class="dashboard-fibers-layer">
        <GhostFibers
          glow-color="#C85D32"
          line-color="#EF8354"
          secondary-color="#364156"
          gradient="depth"
          fiber-style="lines"
          hover-effect="none"
          :mouse-interaction="false"
          :pulse-on-click="false"
          :intro="false"
          :light-mode="false"
          :spread="2.2"
          :volume="1.6"
          :vignette="0.12"
          :glow="0.85"
          :brightness="0.9"
          :dpr="1"
          :max-fps="30"
          :particles="0.35"
        />
      </div>
    </div>

    <!-- Mobile Sidebar Backdrop -->
    <div
      v-if="mobileOpen"
      class="sidebar-backdrop d-lg-none"
      @click="mobileOpen = false"
    ></div>

    <!-- Left Frosted Sidebar -->
    <aside
      class="portal-sidebar d-flex flex-column justify-content-between"
      :class="{ 'is-open': mobileOpen }"
    >
      <div>
        <!-- Minimalist Brand Header + Mobile Close -->
        <div class="d-flex align-items-center justify-content-between px-3 pt-3 pb-2">
          <SkillBridgeLogo :size="26" :show-tagline="false" :show-version="false" />
          <button
            type="button"
            class="btn-close btn-close-white d-lg-none"
            aria-label="Close navigation"
            @click="mobileOpen = false"
          ></button>
        </div>

        <!-- Role Indicator -->
        <div class="px-3 pt-2 pb-3">
          <div class="role-workspace-pill d-flex align-items-center justify-content-between">
            <span class="text-uppercase fw-bold" style="font-size: 0.65rem; letter-spacing: 0.08em; color: rgba(255,255,255,0.6);">
              Workspace
            </span>
            <span class="role-badge">{{ roleLabel }}</span>
          </div>
        </div>

        <!-- Primary Navigation -->
        <nav class="px-2 pt-1 d-flex flex-column gap-1" aria-label="Dashboard navigation">
          <button
            v-for="item in navItems"
            :key="item.id"
            type="button"
            class="sidebar-nav-item"
            :class="{ active: activeNav === item.id }"
            @click="selectNav(item.id)"
          >
            <span class="d-flex align-items-center gap-2 min-w-0">
              <component :is="item.icon" :size="18" class="flex-shrink-0" />
              <span class="text-truncate">{{ item.label }}</span>
            </span>
            <span v-if="item.badge !== undefined && item.badge !== null" class="nav-count-badge">
              {{ item.badge }}
            </span>
          </button>
        </nav>

        <!-- Optional Sidebar CTA Slot -->
        <div v-if="$slots['sidebar-cta']" class="px-3 mt-4">
          <slot name="sidebar-cta" />
        </div>
      </div>

      <!-- Bottom User Card & Logout -->
      <div class="sidebar-footer p-3">
        <div class="user-mini-card d-flex align-items-center gap-3 mb-2">
          <ProfileAvatar
            :src="userAvatar"
            :name="userName || roleLabel"
            :size="36"
            ring-offset="#0b0f19"
          />
          <div class="min-w-0 flex-grow-1">
            <div class="small fw-semibold text-white text-truncate">{{ userName || roleLabel }}</div>
            <div class="text-truncate" style="font-size: 0.7rem; color: rgba(255,255,255,0.58);">
              {{ userSubtitle || "Active session" }}
            </div>
          </div>
        </div>
        <button
          type="button"
          class="btn btn-sidebar-password btn-sm w-100 mb-2"
          @click="showChangePassword = true"
        >
          <KeyRound :size="14" />
          <span>Change Password</span>
        </button>
        <button
          type="button"
          class="btn btn-sidebar-logout btn-sm w-100"
          @click="$emit('logout')"
        >
          <LogOut :size="14" />
          <span>Sign Out</span>
        </button>
      </div>
    </aside>

    <ChangePasswordModal :visible="showChangePassword" @close="showChangePassword = false" />

    <!-- Main Workspace Area -->
    <div class="workspace-main flex-grow-1 d-flex flex-column min-w-0">
      <div class="workspace-doodle-sticky" aria-hidden="true">
        <div class="workspace-doodle-pattern"></div>
      </div>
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

          <!-- Dead-Centre Spotlight Search Trigger -->
          <div v-if="searchable" class="topbar-center d-flex justify-content-center">
            <div class="topbar-search-trigger-wrap">
              <button
                ref="searchTriggerRef"
                type="button"
                class="topbar-search-trigger"
                @click="openSearchSpotlight"
              >
                <Search :size="14" class="text-muted flex-shrink-0" />
                <span class="text-truncate flex-grow-1 text-start" :class="searchValue ? 'text-dark fw-medium' : 'text-muted'">
                  {{ searchValue || searchPlaceholder }}
                </span>
                <kbd class="search-kbd d-none d-sm-inline-flex">Ctrl K</kbd>
              </button>
              <button
                v-if="searchValue"
                type="button"
                class="topbar-search-clear"
                aria-label="Clear search"
                @click="$emit('update:searchValue', '')"
              >
                <X :size="13" />
              </button>
            </div>
          </div>

          <!-- Centered Blurred Spotlight Search Overlay -->
          <Teleport to="body">
            <Transition name="spotlight-fade">
              <div
                v-if="searchable && searchSpotlightOpen"
                class="spotlight-backdrop"
                @click.self="closeSearchSpotlight"
              >
                <div class="spotlight-card" role="dialog" aria-modal="true" aria-label="Dashboard search">
                  <SearchAutocomplete
                    ref="spotlightSearchRef"
                    :spotlight="true"
                    :model-value="searchValue"
                    :placeholder="searchPlaceholder"
                    :groups="searchGroups"
                    @update:model-value="$emit('update:searchValue', $event)"
                    @select="onSpotlightSelect"
                    @close="closeSearchSpotlight"
                  />
                </div>
              </div>
            </Transition>
          </Teleport>

          <!-- Right: Actions -->
          <div class="topbar-right d-flex align-items-center justify-content-end gap-2 flex-wrap flex-lg-nowrap">
            <slot name="topbar-actions" />
            <LiquidGlassToggle storage-key="skillbridge_theme" default-theme="light" />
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
import { ref, nextTick, onMounted, onBeforeUnmount } from "vue";
import { Menu, LogOut, Search, X, KeyRound } from "lucide-vue-next";
import SkillBridgeLogo from "./SkillBridgeLogo.vue";
import GhostFibers from "./GhostFibers.vue";
import SearchAutocomplete from "./SearchAutocomplete.vue";
import ProfileAvatar from "./ProfileAvatar.vue";
import LiquidGlassToggle from "./LiquidGlassToggle.vue";
import ChangePasswordModal from "./ChangePasswordModal.vue";

defineProps({
  roleLabel: { type: String, required: true },
  pageTitle: { type: String, default: "Overview" },
  navItems: { type: Array, default: () => [] },
  activeNav: { type: String, default: "" },
  userName: { type: String, default: "" },
  userSubtitle: { type: String, default: "" },
  userAvatar: { type: String, default: "" },
  searchable: { type: Boolean, default: false },
  searchValue: { type: String, default: "" },
  searchPlaceholder: { type: String, default: "Search..." },
  searchGroups: { type: Array, default: () => [] },
});

const emit = defineEmits(["update:activeNav", "update:searchValue", "selectSearchItem", "logout"]);

const mobileOpen = ref(false);
const showChangePassword = ref(false);
const searchSpotlightOpen = ref(false);
const spotlightSearchRef = ref(null);
const searchTriggerRef = ref(null);

function selectNav(id) {
  emit("update:activeNav", id);
  mobileOpen.value = false;
}

async function openSearchSpotlight() {
  if (!searchSpotlightOpen.value) {
    searchSpotlightOpen.value = true;
    await nextTick();
  }
  spotlightSearchRef.value?.focusInput?.();
}

function closeSearchSpotlight() {
  searchSpotlightOpen.value = false;
  nextTick(() => {
    searchTriggerRef.value?.focus?.({ preventScroll: true });
  });
}

function onSpotlightSelect(item) {
  emit("selectSearchItem", item);
  closeSearchSpotlight();
}

function onGlobalKeydown(e) {
  if (e.key === "Escape" && searchSpotlightOpen.value) {
    closeSearchSpotlight();
    return;
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    if (searchSpotlightOpen.value) closeSearchSpotlight();
    else openSearchSpotlight();
    return;
  }
  if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey) {
    const tag = (document.activeElement?.tagName || "").toLowerCase();
    const isEditable = tag === "input" || tag === "textarea" || tag === "select" || document.activeElement?.isContentEditable;
    if (!isEditable) {
      e.preventDefault();
      openSearchSpotlight();
    }
  }
}

onMounted(() => {
  document.addEventListener("keydown", onGlobalKeydown);
});

onBeforeUnmount(() => {
  document.removeEventListener("keydown", onGlobalKeydown);
});
</script>

<style scoped>
.dashboard-shell {
  background: transparent;
}

.dashboard-frosted-bg {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background: #06080e;
}

.dashboard-fibers-layer {
  position: absolute;
  inset: 0;
  opacity: 1;
}

.workspace-main {
  position: relative;
  z-index: 1;
  background-color: #e5e8ef;
  background-image: url("../../assets/doodle-bg.jpg");
  background-repeat: repeat;
  background-size: 680px auto;
  background-blend-mode: multiply;
  color: #1e293b;
  min-height: 100vh;
}

.workspace-doodle-sticky {
  display: none;
  position: sticky;
  top: 0;
  height: 0;
  overflow: visible;
  pointer-events: none;
  z-index: 0;
}

.workspace-doodle-pattern {
  width: 100%;
  height: 100vh;
  background-image: url("../../assets/doodle-bg.jpg");
  background-repeat: repeat;
  background-size: 680px auto;
  filter: invert(1);
  mix-blend-mode: screen;
  opacity: 0.35;
}

.workspace-content {
  position: relative;
  z-index: 1;
}

@media (min-width: 992px) {
  .dashboard-shell {
    padding: 10px 10px 10px 0;
    height: 100vh;
    overflow: hidden;
  }

  .workspace-main {
    min-height: 0;
    height: calc(100vh - 20px);
    overflow-y: auto;
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.45);
    box-shadow: 0 20px 50px -20px rgba(0, 0, 0, 0.55);
  }
}

.portal-sidebar {
  width: 240px;
  flex-shrink: 0;
  background: transparent;
  backdrop-filter: none;
  -webkit-backdrop-filter: none;
  color: #FFFFFF;
  border: none;
  margin: 0 6px 0 8px;
  position: sticky;
  top: 0;
  height: calc(100vh - 20px);
  z-index: 1030;
  transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1);
  overflow: hidden;
  view-transition-name: portal-sidebar;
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

.btn-sidebar-password {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.8);
}

.btn-sidebar-password:hover {
  background: rgba(239, 131, 84, 0.16);
  border-color: rgba(239, 131, 84, 0.4);
  color: #FFFFFF;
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
  background: rgba(244, 245, 248, 0.92);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid rgba(148, 163, 184, 0.24);
  border-radius: 12px;
  box-shadow: 0 4px 14px -8px rgba(15, 23, 42, 0.12);
  min-height: 56px;
  transform: translateZ(0);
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
    background: rgba(20, 26, 40, 0.92);
    backdrop-filter: blur(22px);
    border-radius: 0 14px 14px 0;
    transform: translateX(-100%);
  }

  .portal-sidebar.is-open {
    transform: translateX(0);
  }
}

.topbar-search-trigger-wrap {
  position: relative;
  width: 100%;
  max-width: 420px;
  display: flex;
  align-items: center;
}

.topbar-search-trigger {
  width: 100%;
  height: 36px;
  padding: 0 0.75rem;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.45);
  border: 1px solid rgba(30, 41, 59, 0.12);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.83rem;
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.topbar-search-trigger:hover {
  background: rgba(255, 255, 255, 0.78);
  border-color: rgba(239, 131, 84, 0.45);
}

.topbar-search-clear {
  position: absolute;
  right: 3.85rem;
  background: transparent;
  border: none;
  color: #64748b;
  padding: 0.2rem;
  display: inline-flex;
  align-items: center;
  cursor: pointer;
}

.topbar-search-clear:hover {
  color: #0f172a;
}

.search-kbd {
  font-family: var(--font-mono, monospace);
  font-size: 0.68rem;
  font-weight: 600;
  padding: 0.12rem 0.42rem;
  border-radius: 5px;
  background: rgba(15, 23, 42, 0.07);
  color: #475569;
  border: 1px solid rgba(15, 23, 42, 0.12);
  flex-shrink: 0;
}

.search-kbd.is-dark {
  background: rgba(255, 255, 255, 0.1);
  color: rgba(255, 255, 255, 0.82);
  border-color: rgba(255, 255, 255, 0.16);
}

.spotlight-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1085;
  background: rgba(15, 23, 42, 0.22);
  backdrop-filter: blur(3px);
  -webkit-backdrop-filter: blur(3px);
  display: flex;
  align-items: flex-start;
  justify-content: center;
  padding: min(14vh, 110px) 1rem 1rem;
}

.spotlight-card {
  width: 100%;
  max-width: 600px;
  border-radius: 16px;
  overflow: hidden;
  background: rgba(255, 255, 255, 0.88);
  backdrop-filter: blur(12px) saturate(150%);
  -webkit-backdrop-filter: blur(12px) saturate(150%);
  border: 1px solid rgba(255, 255, 255, 0.92);
  box-shadow:
    0 22px 52px -14px rgba(15, 23, 42, 0.24),
    inset 0 1px 0 rgba(255, 255, 255, 0.95);
}

.spotlight-fade-enter-active,
.spotlight-fade-leave-active {
  transition: opacity 0.2s ease;
}

.spotlight-fade-enter-active .spotlight-card,
.spotlight-fade-leave-active .spotlight-card {
  transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.2s ease;
}

.spotlight-fade-enter-from,
.spotlight-fade-leave-to {
  opacity: 0;
}

.spotlight-fade-enter-from .spotlight-card,
.spotlight-fade-leave-to .spotlight-card {
  opacity: 0;
  transform: translateY(-10px) scale(0.97);
}
</style>
