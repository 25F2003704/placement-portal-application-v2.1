<template>
  <div class="gs-root" ref="rootRef">
    <button
      type="button"
      class="form-control gs-trigger d-flex align-items-center justify-content-between text-start"
      :class="{ 'is-open': isOpen, 'text-muted': !modelValue }"
      @click="toggleOpen"
    >
      <span class="text-truncate">{{ modelValue || placeholder }}</span>
      <ChevronDown :size="14" class="text-muted gs-chevron flex-shrink-0" :class="{ rotated: isOpen }" />
    </button>

    <input
      v-if="required"
      type="text"
      class="gs-hidden-input"
      :value="modelValue"
      required
      tabindex="-1"
      aria-hidden="true"
      @invalid="toggleOpen"
    />

    <Teleport to="body">
      <Transition name="gs-pop">
        <div
          v-if="isOpen"
          ref="menuRef"
          class="gs-menu shadow-lg"
          :style="menuStyle"
          role="listbox"
        >
          <button
            v-for="opt in options"
            :key="opt"
            type="button"
            class="gs-option"
            :class="{ active: modelValue === opt }"
            @click="selectOption(opt)"
          >
            {{ opt }}
          </button>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted, onBeforeUnmount } from "vue";
import { ChevronDown } from "lucide-vue-next";

const props = defineProps({
  modelValue: { type: String, default: "" },
  options: { type: Array, default: () => [] },
  placeholder: { type: String, default: "Select..." },
  required: { type: Boolean, default: false },
});

const emit = defineEmits(["update:modelValue"]);

const isOpen = ref(false);
const rootRef = ref(null);
const menuRef = ref(null);
const menuStyle = ref({});

function updatePosition() {
  if (!rootRef.value) return;
  const r = rootRef.value.getBoundingClientRect();
  const estHeight = Math.min(240, props.options.length * 34 + 14);
  const spaceBelow = window.innerHeight - r.bottom;
  const placeTop = spaceBelow < estHeight && r.top > spaceBelow;
  menuStyle.value = placeTop
    ? { position: "fixed", left: `${r.left}px`, width: `${r.width}px`, bottom: `${window.innerHeight - r.top + 6}px`, zIndex: 1095 }
    : { position: "fixed", left: `${r.left}px`, width: `${r.width}px`, top: `${r.bottom + 6}px`, zIndex: 1095 };
}

function toggleOpen() {
  isOpen.value = !isOpen.value;
  if (isOpen.value) nextTick(updatePosition);
}

function selectOption(opt) {
  emit("update:modelValue", opt);
  isOpen.value = false;
}

function handleClickOutside(e) {
  if (
    isOpen.value &&
    rootRef.value &&
    !rootRef.value.contains(e.target) &&
    (!menuRef.value || !menuRef.value.contains(e.target))
  ) {
    isOpen.value = false;
  }
}

function handleKeydown(e) {
  if (e.key === "Escape" && isOpen.value) isOpen.value = false;
}

onMounted(() => {
  document.addEventListener("mousedown", handleClickOutside);
  document.addEventListener("keydown", handleKeydown);
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", handleClickOutside);
  document.removeEventListener("keydown", handleKeydown);
});
</script>

<style scoped>
.gs-root {
  position: relative;
}

.gs-trigger {
  cursor: pointer;
  background-color: rgba(255, 255, 255, 0.07);
  border-color: rgba(255, 255, 255, 0.16);
  color: #f1f5f9;
  min-height: 38px;
}

.gs-trigger.is-open {
  border-color: var(--sunset-coral);
  box-shadow: none;
}

.gs-chevron {
  transition: transform 0.18s ease;
}

.gs-chevron.rotated {
  transform: rotate(180deg);
}

.gs-hidden-input {
  position: absolute;
  opacity: 0;
  width: 1px;
  height: 1px;
  pointer-events: none;
  bottom: 0;
  left: 50%;
}

.gs-menu {
  background: rgba(18, 24, 38, 0.72);
  backdrop-filter: blur(22px) saturate(145%);
  -webkit-backdrop-filter: blur(22px) saturate(145%);
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 12px;
  padding: 0.35rem;
  max-height: 240px;
  overflow-y: auto;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.14),
    0 18px 42px -12px rgba(0, 0, 0, 0.65);
}

.gs-option {
  width: 100%;
  border: none;
  background: transparent;
  color: #e2e8f0;
  font-size: 0.84rem;
  font-weight: 500;
  padding: 0.44rem 0.65rem;
  border-radius: 8px;
  text-align: left;
  cursor: pointer;
  transition: background-color 0.12s ease, color 0.12s ease;
}

.gs-option:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #ffffff;
}

.gs-option.active {
  background: rgba(239, 131, 84, 0.24);
  color: #ffbfa3;
  font-weight: 600;
}

.gs-pop-enter-active,
.gs-pop-leave-active {
  transition: opacity 0.16s ease, transform 0.16s cubic-bezier(0.16, 1, 0.3, 1);
}

.gs-pop-enter-from,
.gs-pop-leave-to {
  opacity: 0;
  transform: translateY(-4px) scale(0.98);
}
</style>
