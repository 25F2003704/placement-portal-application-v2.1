import { ref } from "vue";

const fiberTransitionActive = ref(false);
const fiberSweepPhase = ref("idle"); // 'idle' | 'entering' | 'covering' | 'exiting'

let timers = [];

function clearTimers() {
  timers.forEach((t) => clearTimeout(t));
  timers = [];
}

export function useFiberTransition() {
  async function triggerFiberTransition(navigateFn) {
    const prefersReduced =
      typeof window !== "undefined" &&
      window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

    if (prefersReduced) {
      await navigateFn();
      return;
    }

    clearTimers();
    fiberTransitionActive.value = true;
    fiberSweepPhase.value = "entering";

    await new Promise((resolve) => {
      const t1 = setTimeout(async () => {
        fiberSweepPhase.value = "covering";
        try {
          await navigateFn();
        } finally {
          const t2 = setTimeout(() => {
            fiberSweepPhase.value = "exiting";
            const t3 = setTimeout(() => {
              fiberTransitionActive.value = false;
              fiberSweepPhase.value = "idle";
              resolve();
            }, 560);
            timers.push(t3);
          }, 220);
          timers.push(t2);
        }
      }, 320);
      timers.push(t1);
    });
  }

  return {
    fiberTransitionActive,
    fiberSweepPhase,
    triggerFiberTransition,
  };
}
