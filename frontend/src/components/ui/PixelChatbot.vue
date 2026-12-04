<template>
  <div class="pixel-root">
    <!-- Direct Mascot Launcher -->
    <Transition name="pixel-fab">
      <div v-if="!isOpen" class="pixel-mascot-wrap">
        <Transition name="pixel-scroll-btn">
          <span
            v-if="boltLabel"
            class="pixel-status-pill"
            :class="`is-${boltStatus}`"
          >
            {{ boltLabel }}
          </span>
        </Transition>
        <button
          type="button"
          class="pixel-fab-mascot"
          title="Ask Pixel (Coming Soon)"
          aria-label="Open Pixel Career Assistant"
          @click="openChat"
        >
          <BoltMascot :size="62" :expr="boltExpr" />
        </button>
      </div>
    </Transition>

    <!-- Liquid Glass Chat Card -->
    <Transition name="pixel-panel">
      <div
        v-if="isOpen"
        class="pixel-card"
        role="dialog"
        aria-label="Pixel Career Assistant"
      >
        <!-- Header -->
        <div class="pixel-header">
          <div class="min-w-0">
            <div class="d-flex align-items-center gap-2">
              <BoltMascot :size="32" :expr="headerExpr" :interactive="false" />
              <h6 class="mb-0 fw-bold text-white">Pixel</h6>
              <span class="pixel-coming-soon-badge">Coming Soon</span>
            </div>
            <p class="pixel-subtitle mb-0">
              {{ boltLabel ? `Status: ${boltLabel}` : "Placement coach · Under development" }}
            </p>
          </div>
          <div class="d-flex align-items-center gap-1 flex-shrink-0">
            <button
              type="button"
              class="pixel-icon-btn"
              title="Reset conversation"
              aria-label="Reset conversation"
              :disabled="isStreaming"
              @click="resetChat"
            >
              <RotateCw :size="14" />
            </button>
            <button
              type="button"
              class="pixel-icon-btn"
              title="Close"
              aria-label="Close Pixel"
              @click="isOpen = false"
            >
              <X :size="15" />
            </button>
          </div>
        </div>

        <!-- Under Development Banner -->
        <div class="pixel-dev-banner">
          <Sparkles :size="13" class="flex-shrink-0 text-coral" />
          <span>Pixel AI is under development. Previewing sample career suggestions.</span>
        </div>

        <!-- Message Scroller Body -->
        <div class="pixel-body">
          <div
            ref="viewportRef"
            class="pixel-viewport"
            role="log"
            aria-relevant="additions"
            :aria-busy="isStreaming"
            @scroll="handleScroll"
          >
            <!-- Empty State -->
            <div v-if="messages.length === 0" class="pixel-empty">
              <div class="mb-2">
                <BoltMascot :size="76" expr="happy" />
              </div>
              <div class="fw-semibold text-white small mb-1">Hey, I'm Pixel!</div>
              <p class="pixel-empty-desc mb-3">
                Ask how to strengthen your profile, resume, or interview prep to unlock more job opportunities.
              </p>
              <div class="d-flex flex-wrap justify-content-center gap-1">
                <button
                  v-for="prompt in quickPrompts"
                  :key="prompt"
                  type="button"
                  class="pixel-chip"
                  @click="sendMessage(prompt)"
                >
                  {{ prompt }}
                </button>
              </div>
            </div>

            <!-- Messages -->
            <div v-else class="pixel-messages">
              <div
                v-for="msg in messages"
                :key="msg.id"
                class="pixel-msg-row"
                :class="msg.role === 'user' ? 'is-user' : 'is-assistant'"
              >
                <div class="pixel-bubble" :class="msg.role === 'user' ? 'bubble-user' : 'bubble-bot'">
                  {{ msg.text }}<span v-if="msg.streaming" class="pixel-cursor"></span>
                </div>
              </div>
            </div>
          </div>

          <!-- Scroll to Bottom Button -->
          <Transition name="pixel-scroll-btn">
            <button
              v-if="showScrollButton"
              type="button"
              class="pixel-scroll-btn"
              aria-label="Scroll to latest message"
              @click="scrollToBottom(true)"
            >
              <ArrowDown :size="14" />
            </button>
          </Transition>
        </div>

        <!-- Footer Input Group -->
        <div class="pixel-footer">
          <form class="pixel-input-group" @submit.prevent="handleSubmit">
            <input
              v-model="draft"
              type="text"
              class="pixel-input"
              placeholder="Ask Pixel for placement tips..."
              :disabled="isStreaming"
            />
            <div class="pixel-input-actions">
              <div class="position-relative" ref="menuWrapRef">
                <button
                  type="button"
                  class="pixel-action-outline"
                  aria-label="Quick topics"
                  :disabled="isStreaming"
                  @click="menuOpen = !menuOpen"
                >
                  <Plus :size="14" />
                </button>
                <Transition name="pixel-menu">
                  <div v-if="menuOpen" class="pixel-dropdown">
                    <button
                      v-for="item in topicActions"
                      :key="item.label"
                      type="button"
                      class="pixel-dropdown-item"
                      @click="pickTopic(item.prompt)"
                    >
                      <component :is="item.icon" :size="13" />
                      <span>{{ item.label }}</span>
                    </button>
                  </div>
                </Transition>
              </div>

              <button
                type="submit"
                class="pixel-send-btn"
                aria-label="Send message"
                :disabled="!draft.trim() || isStreaming"
              >
                <ArrowUp :size="14" />
              </button>
            </div>
          </form>
          <div class="pixel-footnote">
            Coming soon · Preview assistant for Skillbridge students
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, onMounted, onBeforeUnmount } from "vue";
import {
  ArrowUp,
  ArrowDown,
  Plus,
  RotateCw,
  Sparkles,
  X,
  FileText,
  Target,
  Briefcase,
} from "lucide-vue-next";
import BoltMascot from "./BoltMascot.vue";
import { useBoltStatus } from "../../composables/useBoltStatus";

const { boltStatus, boltExpr, boltLabel } = useBoltStatus();

const isOpen = ref(false);
const draft = ref("");
const messages = ref([]);
const isStreaming = ref(false);
const headerExpr = computed(() => (isStreaming.value ? "loading" : boltExpr.value));
const autoScroll = ref(true);
const showScrollButton = ref(false);
const menuOpen = ref(false);
const viewportRef = ref(null);
const menuWrapRef = ref(null);

let streamTimer = null;
let msgCounter = 0;

const quickPrompts = [
  "How can I improve my resume?",
  "Tips to get shortlisted faster?",
  "How to prepare for interviews?",
];

const topicActions = [
  { label: "Resume Review", icon: FileText, prompt: "How can I make my PDF resume stand out to recruiters?" },
  { label: "Drive Eligibility", icon: Target, prompt: "How do I qualify for more campus placement drives?" },
  { label: "Interview Prep", icon: Briefcase, prompt: "What should I prepare before an online or offline interview?" },
];

function openChat() {
  isOpen.value = true;
  nextTick(() => scrollToBottom(false));
}

function resetChat() {
  if (streamTimer) {
    clearInterval(streamTimer);
    streamTimer = null;
  }
  isStreaming.value = false;
  messages.value = [];
  autoScroll.value = true;
  showScrollButton.value = false;
}

function pickTopic(prompt) {
  menuOpen.value = false;
  sendMessage(prompt);
}

function handleSubmit() {
  const text = draft.value.trim();
  if (!text || isStreaming.value) return;
  draft.value = "";
  sendMessage(text);
}

function buildPreviewReply(query) {
  const q = query.toLowerCase();
  if (q.includes("resume") || q.includes("pdf") || q.includes("cv")) {
    return "Pixel (Preview): Keep your PDF resume to 1 page, lead with 2–3 quantified projects, and match keywords from the drive's job description. Full AI resume scoring is coming soon!";
  }
  if (q.includes("shortlist") || q.includes("eligib") || q.includes("cgpa") || q.includes("qualify")) {
    return "Pixel (Preview): Keep your CGPA and branch updated in Edit Profile so you don't miss eligible drives, and apply early before deadlines close. Personalized drive matching is coming soon!";
  }
  if (q.includes("interview") || q.includes("prep")) {
    return "Pixel (Preview): Review your applied drive's tech stack, prepare a crisp 60-second intro, and test your Meet link early for online rounds. Interactive mock interviews are coming soon!";
  }
  return "Pixel (Preview): I'm still under development, but soon I'll analyze your profile, resume, and application history to give tailored job recommendations on Skillbridge.";
}

function sendMessage(text) {
  if (isStreaming.value) return;
  messages.value.push({ id: ++msgCounter, role: "user", text, streaming: false });
  autoScroll.value = true;
  nextTick(() => scrollToBottom(true));

  const fullReply = buildPreviewReply(text);
  const words = fullReply.split(" ");
  const botMsg = { id: ++msgCounter, role: "assistant", text: "", streaming: true };
  messages.value.push(botMsg);
  isStreaming.value = true;

  let idx = 0;
  streamTimer = setInterval(() => {
    if (idx >= words.length) {
      botMsg.streaming = false;
      isStreaming.value = false;
      clearInterval(streamTimer);
      streamTimer = null;
      return;
    }
    botMsg.text += (idx === 0 ? "" : " ") + words[idx++];
    if (autoScroll.value) {
      nextTick(() => scrollToBottom(false));
    } else {
      showScrollButton.value = true;
    }
  }, 32);
}

function handleScroll() {
  const el = viewportRef.value;
  if (!el) return;
  const distFromBottom = el.scrollHeight - el.scrollTop - el.clientHeight;
  const atBottom = distFromBottom < 28;
  autoScroll.value = atBottom;
  showScrollButton.value = !atBottom && messages.value.length > 0;
}

function scrollToBottom(smooth) {
  const el = viewportRef.value;
  if (!el) return;
  el.scrollTo({
    top: el.scrollHeight,
    behavior: smooth ? "smooth" : "auto",
  });
  autoScroll.value = true;
  showScrollButton.value = false;
}

function handleClickOutside(e) {
  if (menuOpen.value && menuWrapRef.value && !menuWrapRef.value.contains(e.target)) {
    menuOpen.value = false;
  }
}

onMounted(() => {
  document.addEventListener("mousedown", handleClickOutside);
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", handleClickOutside);
  if (streamTimer) clearInterval(streamTimer);
});
</script>

<style scoped>
.pixel-root {
  position: fixed;
  right: 1.25rem;
  bottom: 1.25rem;
  z-index: 1055;
}

.pixel-mascot-wrap {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
}

.pixel-fab-mascot {
  padding: 0;
  border: none;
  background: transparent;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  filter: drop-shadow(0 8px 18px rgba(0, 0, 0, 0.45));
  transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1);
}

.pixel-fab-mascot:hover {
  transform: translateY(-3px) scale(1.04);
}

.pixel-fab-mascot:focus-visible {
  outline: 2px solid #ef8354;
  outline-offset: 4px;
  border-radius: 14px;
}

.pixel-status-pill {
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  padding: 0.22rem 0.6rem;
  border-radius: 999px;
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
}

.pixel-status-pill.is-thinking {
  background: rgba(56, 189, 248, 0.2);
  color: #7dd3fc;
  border: 1px solid rgba(56, 189, 248, 0.35);
}

.pixel-status-pill.is-done {
  background: rgba(16, 185, 129, 0.2);
  color: #6ee7b7;
  border: 1px solid rgba(16, 185, 129, 0.35);
}

.pixel-status-pill.is-error {
  background: rgba(239, 68, 68, 0.2);
  color: #fca5a5;
  border: 1px solid rgba(239, 68, 68, 0.35);
}

.pixel-card {
  width: 360px;
  max-width: calc(100vw - 2rem);
  height: 490px;
  max-height: calc(100vh - 2.5rem);
  display: flex;
  flex-direction: column;
  border-radius: 16px;
  background: rgba(16, 21, 33, 0.78);
  backdrop-filter: blur(24px) saturate(140%);
  -webkit-backdrop-filter: blur(24px) saturate(140%);
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.09),
    0 20px 50px -16px rgba(0, 0, 0, 0.72);
  overflow: hidden;
}

.pixel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.85rem 1rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.09);
}

.pixel-avatar {
  width: 26px;
  height: 26px;
  border-radius: 8px;
  background: #ef8354;
  color: #ffffff;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  font-size: 0.82rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.pixel-coming-soon-badge {
  font-size: 0.62rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 0.14rem 0.45rem;
  border-radius: 6px;
  background: rgba(245, 158, 11, 0.18);
  color: #fbbf24;
  border: 1px solid rgba(245, 158, 11, 0.32);
}

.pixel-subtitle {
  font-size: 0.72rem;
  color: #94a3b8;
  margin-top: 0.15rem;
}

.pixel-icon-btn {
  width: 28px;
  height: 28px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.05);
  color: #cbd5e1;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.pixel-icon-btn:hover:not(:disabled) {
  background: rgba(255, 255, 255, 0.12);
  color: #ffffff;
}

.pixel-icon-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}

.pixel-dev-banner {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.45rem 0.9rem;
  font-size: 0.71rem;
  color: #cbd5e1;
  background: rgba(255, 255, 255, 0.04);
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
}

.pixel-body {
  position: relative;
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: column;
}

.pixel-viewport {
  flex: 1;
  overflow-y: auto;
  padding: 0.9rem;
}

.pixel-empty {
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 0.75rem;
}

.pixel-empty-icon {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #94a3b8;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 0.65rem;
}

.pixel-empty-desc {
  font-size: 0.76rem;
  color: #94a3b8;
  max-width: 260px;
}

.pixel-chip {
  font-size: 0.7rem;
  font-weight: 500;
  color: #e2e8f0;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.11);
  border-radius: 999px;
  padding: 0.25rem 0.65rem;
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.pixel-chip:hover {
  background: rgba(239, 131, 84, 0.18);
  border-color: rgba(239, 131, 84, 0.45);
}

.pixel-messages {
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
}

.pixel-msg-row {
  display: flex;
}

.pixel-msg-row.is-user {
  justify-content: flex-end;
}

.pixel-msg-row.is-assistant {
  justify-content: flex-start;
}

.pixel-bubble {
  max-width: 85%;
  padding: 0.55rem 0.8rem;
  border-radius: 12px;
  font-size: 0.8rem;
  line-height: 1.45;
  white-space: pre-wrap;
}

.bubble-user {
  background: rgba(239, 131, 84, 0.22);
  border: 1px solid rgba(239, 131, 84, 0.38);
  color: #fff7ed;
  border-bottom-right-radius: 4px;
}

.bubble-bot {
  background: rgba(255, 255, 255, 0.055);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #e2e8f0;
  border-bottom-left-radius: 4px;
}

.pixel-cursor {
  display: inline-block;
  width: 6px;
  height: 12px;
  margin-left: 3px;
  background: #ef8354;
  vertical-align: middle;
  animation: pixelBlink 0.8s steps(2, start) infinite;
}

@keyframes pixelBlink {
  to {
    opacity: 0;
  }
}

.pixel-scroll-btn {
  position: absolute;
  bottom: 0.6rem;
  left: 50%;
  transform: translateX(-50%);
  width: 30px;
  height: 30px;
  border-radius: 999px;
  background: rgba(16, 21, 33, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.18);
  color: #f1f5f9;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.pixel-footer {
  padding: 0.7rem 0.85rem 0.65rem;
  border-top: 1px solid rgba(255, 255, 255, 0.09);
}

.pixel-input-group {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 12px;
  padding: 0.45rem 0.55rem;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
}

.pixel-input {
  width: 100%;
  background: transparent;
  border: none;
  outline: none;
  color: #f1f5f9;
  font-size: 0.82rem;
  padding: 0.15rem 0.25rem;
}

.pixel-input::placeholder {
  color: #94a3b8;
}

.pixel-input-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.pixel-action-outline,
.pixel-send-btn {
  width: 28px;
  height: 28px;
  border-radius: 8px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.pixel-action-outline {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: #cbd5e1;
}

.pixel-send-btn {
  background: #ef8354;
  border: 1px solid #ef8354;
  color: #ffffff;
}

.pixel-send-btn:disabled,
.pixel-action-outline:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}

.pixel-dropdown {
  position: absolute;
  bottom: calc(100% + 8px);
  left: 0;
  width: 190px;
  background: rgba(16, 21, 33, 0.94);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 10px;
  padding: 0.3rem;
  z-index: 20;
}

.pixel-dropdown-item {
  width: 100%;
  border: none;
  background: transparent;
  color: #e2e8f0;
  font-size: 0.76rem;
  padding: 0.42rem 0.55rem;
  border-radius: 7px;
  display: flex;
  align-items: center;
  gap: 0.45rem;
  cursor: pointer;
  text-align: left;
}

.pixel-dropdown-item:hover {
  background: rgba(255, 255, 255, 0.08);
}

.pixel-footnote {
  text-align: center;
  font-size: 0.66rem;
  color: #94a3b8;
  margin-top: 0.4rem;
}

.pixel-panel-enter-active,
.pixel-panel-leave-active {
  transition: opacity 0.22s ease, transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  transform-origin: bottom right;
}

.pixel-panel-enter-from,
.pixel-panel-leave-to {
  opacity: 0;
  transform: translateY(10px) scale(0.94);
}

.pixel-fab-enter-active,
.pixel-fab-leave-active,
.pixel-scroll-btn-enter-active,
.pixel-scroll-btn-leave-active,
.pixel-menu-enter-active,
.pixel-menu-leave-active {
  transition: opacity 0.16s ease, transform 0.16s ease;
}

.pixel-fab-enter-from,
.pixel-fab-leave-to,
.pixel-scroll-btn-enter-from,
.pixel-scroll-btn-leave-to,
.pixel-menu-enter-from,
.pixel-menu-leave-to {
  opacity: 0;
  transform: scale(0.92);
}

@media (prefers-reduced-motion: reduce) {
  .pixel-panel-enter-active,
  .pixel-panel-leave-active,
  .pixel-fab-enter-active,
  .pixel-fab-leave-active,
  .pixel-scroll-btn-enter-active,
  .pixel-scroll-btn-leave-active,
  .pixel-menu-enter-active,
  .pixel-menu-leave-active {
    transition: none;
  }

  .pixel-cursor {
    animation: none;
  }
}
</style>
