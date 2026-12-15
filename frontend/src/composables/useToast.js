import { reactive } from "vue";

const state = reactive({
  toasts: [],
});

let nextId = 1;

export function useToast() {
  function showToast(message, type = "info", duration = 3600) {
    if (!message) return;
    const id = nextId++;
    state.toasts.push({ id, message, type });
    if (duration > 0) {
      setTimeout(() => removeToast(id), duration);
    }
  }

  function removeToast(id) {
    const idx = state.toasts.findIndex((t) => t.id === id);
    if (idx !== -1) state.toasts.splice(idx, 1);
  }

  return {
    toasts: state.toasts,
    showToast,
    removeToast,
  };
}
