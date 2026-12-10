<template>
  <router-view v-slot="{ Component, route }">
    <Transition :name="fiberTransitionActive ? '' : transitionName" :mode="fiberTransitionActive ? undefined : 'out-in'">
      <component :is="Component" :key="route.path" />
    </Transition>
  </router-view>
  <ToastContainer />
  <ConfirmModal />
  <CornerBolt v-if="!isStudentDashboard" />
  <FiberTransitionOverlay />
</template>

<script setup>
import { ref, computed } from "vue";
import { useRouter, useRoute } from "vue-router";
import ToastContainer from "./components/ui/ToastContainer.vue";
import ConfirmModal from "./components/ui/ConfirmModal.vue";
import CornerBolt from "./components/ui/CornerBolt.vue";
import FiberTransitionOverlay from "./components/ui/FiberTransitionOverlay.vue";
import { initBoltFetchTracker } from "./composables/useBoltStatus";
import { useFiberTransition } from "./composables/useFiberTransition";

const route = useRoute();
const router = useRouter();
initBoltFetchTracker(() => {
  if (route.path !== "/") router.push("/");
});
const { fiberTransitionActive } = useFiberTransition();

const isStudentDashboard = computed(() => route.path === "/student-dashboard");

const ROUTE_ORDER = {
  "/": 0,
  "/student-register": 1,
  "/company-register": 1,
  "/student-dashboard": 2,
  "/company-dashboard": 2,
  "/admin-dashboard": 2,
};
const transitionName = ref("page-slide-forward");

router.beforeEach((to, from) => {
  const toDepth = ROUTE_ORDER[to.path] ?? 1;
  const fromDepth = ROUTE_ORDER[from.path] ?? 1;
  transitionName.value = toDepth >= fromDepth ? "page-slide-forward" : "page-slide-back";
});
</script>

<style>
.page-slide-forward-enter-active,
.page-slide-forward-leave-active,
.page-slide-back-enter-active,
.page-slide-back-leave-active {
  transition: opacity 0.22s cubic-bezier(0.22, 1, 0.36, 1), transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  will-change: opacity, transform;
}

.page-slide-forward-enter-from {
  opacity: 0;
  transform: translateX(18px);
}

.page-slide-forward-leave-to {
  opacity: 0;
  transform: translateX(-14px);
}

.page-slide-back-enter-from {
  opacity: 0;
  transform: translateX(-18px);
}

.page-slide-back-leave-to {
  opacity: 0;
  transform: translateX(14px);
}

@media (prefers-reduced-motion: reduce) {
  .page-slide-forward-enter-active,
  .page-slide-forward-leave-active,
  .page-slide-back-enter-active,
  .page-slide-back-leave-active {
    transition: opacity 0.1s linear;
  }

  .page-slide-forward-enter-from,
  .page-slide-forward-leave-to,
  .page-slide-back-enter-from,
  .page-slide-back-leave-to {
    transform: none;
  }
}
</style>
