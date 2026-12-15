import { ref, computed } from "vue";
import { useToast } from "./useToast";

const boltStatus = ref("idle"); // 'idle' | 'thinking' | 'done' | 'error'
let activeRequests = 0;
let resetTimer = null;
let fetchPatched = false;
let handlingSessionExpiry = false;

function scheduleReset(ms) {
  if (resetTimer) clearTimeout(resetTimer);
  resetTimer = setTimeout(() => {
    if (activeRequests === 0) boltStatus.value = "idle";
  }, ms);
}

export function initBoltFetchTracker(onUnauthorized) {
  if (fetchPatched || typeof window === "undefined" || !window.fetch) return;
  fetchPatched = true;
  const origFetch = window.fetch.bind(window);
  const { showToast } = useToast();

  window.fetch = async (...args) => {
    const reqUrl = typeof args[0] === "string" ? args[0] : args[0]?.url || "";
    activeRequests++;
    if (resetTimer) clearTimeout(resetTimer);
    boltStatus.value = "thinking";
    try {
      const res = await origFetch(...args);
      activeRequests = Math.max(0, activeRequests - 1);
      if (activeRequests === 0) {
        boltStatus.value = res.ok ? "done" : "error";
        scheduleReset(res.ok ? 1600 : 2200);
      }

      if (res.status === 401 && !reqUrl.includes("/auth/login") && localStorage.getItem("token") && !handlingSessionExpiry) {
        handlingSessionExpiry = true;
        localStorage.removeItem("token");
        localStorage.removeItem("role");
        localStorage.removeItem("user_id");
        showToast("Session expired — please sign in again.", "warning", 3500);
        setTimeout(() => {
          handlingSessionExpiry = false;
          if (typeof onUnauthorized === "function") onUnauthorized();
        }, 900);
      }

      return res;
    } catch (err) {
      activeRequests = Math.max(0, activeRequests - 1);
      if (activeRequests === 0) {
        boltStatus.value = "error";
        scheduleReset(2200);
      }
      throw err;
    }
  };
}

export function useBoltStatus() {
  const boltExpr = computed(() => {
    if (boltStatus.value === "thinking") return "loading";
    if (boltStatus.value === "done") return "success";
    if (boltStatus.value === "error") return "error";
    return "idle";
  });

  const boltLabel = computed(() => {
    if (boltStatus.value === "thinking") return "Thinking";
    if (boltStatus.value === "done") return "Done";
    if (boltStatus.value === "error") return "error";
    return "";
  });

  return { boltStatus, boltExpr, boltLabel };
}
