<template>
  <Teleport to="body">
    <Transition name="notif-drawer-slide">
      <div
        v-if="visible"
        class="notif-drawer-backdrop"
        @click.self="$emit('close')"
      >
        <aside
          ref="panelRef"
          tabindex="-1"
          class="notif-drawer-panel d-flex flex-column"
          role="dialog"
          aria-modal="true"
          aria-label="Notifications"
        >
          <!-- Header -->
          <div class="notif-drawer-header px-4 py-3 d-flex align-items-center justify-content-between gap-2">
            <div class="d-flex align-items-center gap-2 min-w-0">
              <div class="notif-header-icon">
                <Bell :size="17" class="text-coral" />
              </div>
              <div class="min-w-0">
                <div class="d-flex align-items-center gap-2">
                  <h5 class="notif-drawer-title mb-0">Notifications</h5>
                  <span v-if="unreadCount > 0" class="notif-unread-pill">
                    {{ unreadCount }} unread
                  </span>
                </div>
              </div>
            </div>

            <div class="d-flex align-items-center gap-2 flex-shrink-0">
              <button
                v-if="unreadCount > 0"
                type="button"
                class="notif-mark-all-btn"
                @click="$emit('mark-all-read')"
              >
                Mark all read
              </button>
              <button
                type="button"
                class="notif-close-btn"
                aria-label="Close notifications"
                @click="$emit('close')"
              >
                <X :size="18" />
              </button>
            </div>
          </div>

          <!-- Filter Tabs -->
          <div class="notif-filter-bar px-4 py-2 d-flex align-items-center gap-2">
            <button
              type="button"
              class="notif-filter-tab"
              :class="{ active: filter === 'all' }"
              @click="filter = 'all'"
            >
              All
              <span class="notif-tab-count">{{ notifications.length }}</span>
            </button>
            <button
              type="button"
              class="notif-filter-tab"
              :class="{ active: filter === 'unread' }"
              @click="filter = 'unread'"
            >
              Unread
              <span class="notif-tab-count">{{ unreadCount }}</span>
            </button>
          </div>

          <!-- Body -->
          <div class="notif-drawer-body flex-grow-1 overflow-y-auto p-3 d-flex flex-column gap-2">
            <div
              v-if="filteredNotifications.length === 0"
              class="notif-empty-state d-flex flex-column align-items-center justify-content-center text-center py-5 my-auto"
            >
              <div class="notif-empty-icon mb-3">
                <Bell :size="22" />
              </div>
              <p class="fw-semibold mb-1 notif-empty-title">
                {{ filter === "unread" ? "No unread notifications" : "You're all caught up" }}
              </p>
              <p class="small mb-0 notif-empty-sub">
                Updates on interviews, shortlists, and new campus drives will appear here.
              </p>
            </div>

            <button
              v-for="item in filteredNotifications"
              :key="item.id"
              type="button"
              class="notif-item-card text-start"
              :class="{ 'is-unread': !item.is_read }"
              @click="$emit('select', item)"
            >
              <div class="notif-item-icon" :class="`cat-${item.category || 'status'}`">
                <Calendar v-if="item.category === 'interview'" :size="15" />
                <Briefcase v-else-if="item.category === 'drive'" :size="15" />
                <FileWarning v-else-if="item.category === 'system'" :size="15" />
                <CheckCircle2 v-else :size="15" />
              </div>

              <div class="min-w-0 flex-grow-1">
                <div class="d-flex align-items-start justify-content-between gap-2">
                  <span class="notif-item-title">{{ item.title }}</span>
                  <span v-if="!item.is_read" class="notif-unread-dot" aria-label="Unread"></span>
                </div>
                <p class="notif-item-msg mb-1">{{ item.message }}</p>
                <span class="notif-item-time">{{ formatRelativeTime(item.created_at) }}</span>
              </div>
            </button>
          </div>

          <!-- Footer -->
          <div class="notif-drawer-footer px-4 py-3 d-flex justify-content-end">
            <button type="button" class="btn btn-outline-ink btn-sm px-3" @click="$emit('close')">
              Close
            </button>
          </div>
        </aside>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, nextTick, onMounted, onBeforeUnmount } from "vue";
import { Bell, X, Calendar, Briefcase, FileWarning, CheckCircle2 } from "lucide-vue-next";

const props = defineProps({
  visible: { type: Boolean, default: false },
  notifications: { type: Array, default: () => [] },
});

const emit = defineEmits(["close", "select", "mark-all-read"]);

const panelRef = ref(null);
const filter = ref("all");

const unreadCount = computed(() => props.notifications.filter((n) => !n.is_read).length);
const filteredNotifications = computed(() =>
  filter.value === "unread"
    ? props.notifications.filter((n) => !n.is_read)
    : props.notifications
);

watch(
  () => props.visible,
  async (open) => {
    if (open) {
      await nextTick();
      panelRef.value?.focus({ preventScroll: true });
    }
  }
);

function onKeydown(e) {
  if (props.visible && e.key === "Escape") {
    emit("close");
  }
}

function formatRelativeTime(iso) {
  if (!iso) return "Recently";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "Recently";
  const diffSec = Math.floor((Date.now() - date.getTime()) / 1000);
  if (diffSec < 60) return "Just now";
  const diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return `${diffMin}m ago`;
  const diffHr = Math.floor(diffMin / 60);
  if (diffHr < 24) return `${diffHr}h ago`;
  const diffDays = Math.floor(diffHr / 24);
  if (diffDays < 7) return `${diffDays}d ago`;
  return date.toLocaleDateString("en-US", { month: "short", day: "numeric" });
}

onMounted(() => document.addEventListener("keydown", onKeydown));
onBeforeUnmount(() => document.removeEventListener("keydown", onKeydown));
</script>

<style scoped>
.notif-drawer-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1080;
  background: rgba(15, 23, 42, 0.14);
  backdrop-filter: blur(3px);
  -webkit-backdrop-filter: blur(3px);
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding: 10px 10px 10px 16px;
}

.notif-drawer-panel {
  width: min(410px, 94vw);
  height: calc(100vh - 20px);
  border-radius: 16px 0 0 16px;
  overflow: hidden;
  background: rgba(255, 255, 255, 0.84);
  backdrop-filter: blur(24px) saturate(165%);
  -webkit-backdrop-filter: blur(24px) saturate(165%);
  border: 1px solid rgba(255, 255, 255, 0.85);
  border-right: none;
  box-shadow:
    inset 1px 1px 0 rgba(255, 255, 255, 0.9),
    -18px 0 50px -16px rgba(15, 23, 42, 0.24);
  color: var(--sunset-ink, #2d3142);
  outline: none;
}

@media (max-width: 991.98px) {
  .notif-drawer-backdrop {
    padding: 0;
  }

  .notif-drawer-panel {
    height: 100vh;
    border-radius: 16px 0 0 16px;
  }
}

/* Base UI / shadcn right-side slide-over curve */
.notif-drawer-slide-enter-active,
.notif-drawer-slide-leave-active {
  transition: background-color 0.34s ease, backdrop-filter 0.34s ease, opacity 0.34s ease;
}

.notif-drawer-slide-enter-active .notif-drawer-panel,
.notif-drawer-slide-leave-active .notif-drawer-panel {
  transition: transform 0.38s cubic-bezier(0.32, 0.72, 0, 1);
  will-change: transform;
}

.notif-drawer-slide-enter-from,
.notif-drawer-slide-leave-to {
  opacity: 0;
}

.notif-drawer-slide-enter-from .notif-drawer-panel,
.notif-drawer-slide-leave-to .notif-drawer-panel {
  transform: translate3d(100%, 0, 0);
}

.notif-drawer-header {
  background: rgba(255, 255, 255, 0.45);
  border-bottom: 1px solid rgba(15, 23, 42, 0.07);
}

.notif-header-icon {
  width: 34px;
  height: 34px;
  border-radius: 10px;
  background: rgba(239, 131, 84, 0.12);
  border: 1px solid rgba(239, 131, 84, 0.22);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.notif-drawer-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  letter-spacing: -0.02em;
}

.notif-unread-pill {
  font-size: 0.7rem;
  font-weight: 700;
  padding: 0.14rem 0.5rem;
  border-radius: 999px;
  background: rgba(239, 131, 84, 0.14);
  color: #c2410c;
}

.notif-mark-all-btn {
  border: none;
  background: transparent;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--sunset-coral-hover, #e06d3b);
  padding: 0.25rem 0.45rem;
  border-radius: 6px;
  cursor: pointer;
  transition: background-color 0.15s ease;
}

.notif-mark-all-btn:hover {
  background: rgba(239, 131, 84, 0.12);
}

.notif-close-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  border: 1px solid transparent;
  background: transparent;
  color: #64748b;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  outline: none;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.notif-close-btn:hover {
  background: rgba(15, 23, 42, 0.06);
  color: var(--sunset-ink, #2d3142);
}

.notif-filter-bar {
  border-bottom: 1px solid rgba(15, 23, 42, 0.06);
  background: rgba(255, 255, 255, 0.25);
}

.notif-filter-tab {
  border: 1px solid transparent;
  background: transparent;
  color: #64748b;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.28rem 0.7rem;
  border-radius: 999px;
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

.notif-filter-tab.active {
  background: rgba(255, 255, 255, 0.85);
  border-color: rgba(15, 23, 42, 0.08);
  color: var(--sunset-ink, #2d3142);
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06);
}

.notif-tab-count {
  font-size: 0.68rem;
  opacity: 0.75;
}

.notif-item-card {
  width: 100%;
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 0.85rem 0.95rem;
  border-radius: 12px;
  border: 1px solid rgba(15, 23, 42, 0.07);
  background: rgba(255, 255, 255, 0.68);
  cursor: pointer;
  transition: background-color 0.16s ease, border-color 0.16s ease, transform 0.16s ease;
}

.notif-item-card:hover {
  background: rgba(255, 255, 255, 0.92);
  border-color: rgba(239, 131, 84, 0.38);
  transform: translateY(-1px);
}

.notif-item-card.is-unread {
  background: rgba(255, 255, 255, 0.88);
  border-color: rgba(239, 131, 84, 0.26);
}

.notif-item-icon {
  width: 32px;
  height: 32px;
  border-radius: 9px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.notif-item-icon.cat-interview {
  background: rgba(56, 189, 248, 0.14);
  color: #0284c7;
}

.notif-item-icon.cat-drive {
  background: rgba(239, 131, 84, 0.14);
  color: #e06d3b;
}

.notif-item-icon.cat-system {
  background: rgba(245, 158, 11, 0.15);
  color: #b45309;
}

.notif-item-icon.cat-status {
  background: rgba(16, 185, 129, 0.14);
  color: #059669;
}

.notif-item-title {
  font-size: 0.84rem;
  font-weight: 700;
  color: var(--sunset-ink, #2d3142);
  line-height: 1.3;
}

.notif-unread-dot {
  width: 7px;
  height: 7px;
  border-radius: 999px;
  background: #ef8354;
  flex-shrink: 0;
  margin-top: 5px;
}

.notif-item-msg {
  font-size: 0.78rem;
  color: var(--sunset-slate, #4f5d75);
  line-height: 1.4;
}

.notif-item-time {
  font-size: 0.7rem;
  color: #94a3b8;
  font-weight: 500;
}

.notif-empty-icon {
  width: 48px;
  height: 48px;
  border-radius: 14px;
  background: rgba(15, 23, 42, 0.05);
  color: #94a3b8;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.notif-empty-title {
  font-size: 0.92rem;
  color: var(--sunset-ink, #2d3142);
}

.notif-empty-sub {
  max-width: 250px;
  color: #64748b;
}

.notif-drawer-footer {
  background: rgba(255, 255, 255, 0.40);
  border-top: 1px solid rgba(15, 23, 42, 0.07);
}

@media (prefers-reduced-motion: reduce) {
  .notif-drawer-slide-enter-active,
  .notif-drawer-slide-leave-active,
  .notif-drawer-slide-enter-active .notif-drawer-panel,
  .notif-drawer-slide-leave-active .notif-drawer-panel {
    transition: none !important;
  }
}
</style>
