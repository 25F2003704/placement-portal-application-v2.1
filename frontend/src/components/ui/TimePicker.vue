<template>
  <div class="picker-root" ref="rootRef">
    <button
      type="button"
      class="form-control picker-trigger d-flex align-items-center justify-content-between text-start"
      :class="{ 'is-open': isOpen, 'text-muted': !modelValue }"
      @click="toggleOpen"
    >
      <span class="d-flex align-items-center gap-2 text-truncate">
        <Clock :size="15" class="text-coral flex-shrink-0" />
        <span>{{ displayLabel }}</span>
      </span>
      <ChevronDown :size="14" class="text-muted chevron-icon" :class="{ rotated: isOpen }" />
    </button>

    <input
      v-if="required"
      type="text"
      class="picker-hidden-input"
      :value="modelValue"
      required
      tabindex="-1"
      aria-hidden="true"
      @invalid="isOpen = true"
    />

    <Teleport to="body">
      <Transition :name="effectivePlacement === 'top' ? 'picker-pop-up' : 'picker-pop'">
        <div
          v-if="isOpen"
          ref="popoverRef"
          class="picker-popover shadow-lg"
          :style="popoverStyle"
          role="dialog"
          aria-label="Choose time"
        >
        <!-- Quick Presets -->
        <div class="mb-2">
          <span class="time-section-label">Quick Slots</span>
          <div class="d-flex flex-wrap gap-1 mt-1">
            <button
              v-for="slot in quickSlots"
              :key="slot.value"
              type="button"
              class="slot-chip"
              :class="{ active: modelValue === slot.value }"
              @click="applyQuickSlot(slot.value)"
            >
              {{ slot.label }}
            </button>
          </div>
        </div>

        <!-- Hour / Minute / AM-PM Columns -->
        <div class="time-columns border-top pt-2">
          <div class="time-col">
            <span class="time-col-head">Hour</span>
            <div class="time-scroll">
              <button
                v-for="h in hours"
                :key="h"
                type="button"
                class="time-option"
                :class="{ active: selectedHour === h }"
                @click="setHour(h)"
              >
                {{ String(h).padStart(2, "0") }}
              </button>
            </div>
          </div>

          <div class="time-col">
            <span class="time-col-head">Min</span>
            <div class="time-scroll">
              <button
                v-for="m in minutes"
                :key="m"
                type="button"
                class="time-option"
                :class="{ active: selectedMinute === m }"
                @click="setMinute(m)"
              >
                {{ m }}
              </button>
            </div>
          </div>

          <div class="time-col period-col">
            <span class="time-col-head">Period</span>
            <div class="d-flex flex-column gap-1 mt-1">
              <button
                v-for="p in ['AM', 'PM']"
                :key="p"
                type="button"
                class="time-option"
                :class="{ active: selectedPeriod === p }"
                @click="setPeriod(p)"
              >
                {{ p }}
              </button>
            </div>
          </div>
        </div>

        <div class="d-flex justify-content-between align-items-center pt-2 mt-2 border-top border-white border-opacity-10">
          <button v-if="modelValue && !required" type="button" class="btn-link-subtle text-danger" @click="clearTime">
            Clear
          </button>
          <span v-else class="small text-muted" style="font-size: 0.72rem;">{{ displayLabel }}</span>
          <button type="button" class="btn btn-primary btn-sm py-1 px-2" style="font-size: 0.75rem;" @click="isOpen = false">
            Done
          </button>
        </div>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, computed, watch, nextTick, onMounted, onBeforeUnmount } from "vue";
import { Clock, ChevronDown } from "lucide-vue-next";

const props = defineProps({
  modelValue: { type: String, default: "" },
  placeholder: { type: String, default: "Pick a time" },
  required: { type: Boolean, default: false },
  placement: { type: String, default: "top" }, // top | bottom
});

const emit = defineEmits(["update:modelValue"]);

const isOpen = ref(false);
const rootRef = ref(null);
const popoverRef = ref(null);
const effectivePlacement = ref(props.placement);
const popoverStyle = ref({});

const selectedHour = ref(10);
const selectedMinute = ref("00");
const selectedPeriod = ref("AM");

const hours = [12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11];
const minutes = ["00", "05", "10", "15", "20", "25", "30", "35", "40", "45", "50", "55"];

const quickSlots = [
  { label: "9:00 AM", value: "09:00" },
  { label: "10:00 AM", value: "10:00" },
  { label: "11:30 AM", value: "11:30" },
  { label: "2:00 PM", value: "14:00" },
  { label: "4:00 PM", value: "16:00" },
];

watch(
  () => props.modelValue,
  (val) => {
    if (!val || !/^\d{2}:\d{2}$/.test(val)) return;
    const [h24, m] = val.split(":").map(Number);
    selectedPeriod.value = h24 >= 12 ? "PM" : "AM";
    const h12 = h24 % 12 === 0 ? 12 : h24 % 12;
    selectedHour.value = h12;
    selectedMinute.value = String(m).padStart(2, "0");
  },
  { immediate: true }
);

function emitTime() {
  let h24 = selectedHour.value % 12;
  if (selectedPeriod.value === "PM") h24 += 12;
  const formatted = `${String(h24).padStart(2, "0")}:${selectedMinute.value}`;
  emit("update:modelValue", formatted);
}

const displayLabel = computed(() => {
  if (!props.modelValue || !/^\d{2}:\d{2}$/.test(props.modelValue)) return props.placeholder;
  const [h24, m] = props.modelValue.split(":").map(Number);
  const period = h24 >= 12 ? "PM" : "AM";
  const h12 = h24 % 12 === 0 ? 12 : h24 % 12;
  return `${h12}:${String(m).padStart(2, "0")} ${period}`;
});

function updatePosition() {
  if (!rootRef.value) return;
  const r = rootRef.value.getBoundingClientRect();
  const popHeight = 310;
  const spaceAbove = r.top;
  const spaceBelow = window.innerHeight - r.bottom;
  const placeTop = props.placement === "top" ? spaceAbove >= popHeight || spaceAbove > spaceBelow : spaceBelow < popHeight && spaceAbove > spaceBelow;
  effectivePlacement.value = placeTop ? "top" : "bottom";
  const left = Math.min(Math.max(8, r.left), Math.max(8, window.innerWidth - 276));
  popoverStyle.value = placeTop
    ? { position: "fixed", left: `${left}px`, bottom: `${window.innerHeight - r.top + 6}px`, zIndex: 1095 }
    : { position: "fixed", left: `${left}px`, top: `${r.bottom + 6}px`, zIndex: 1095 };
}

function toggleOpen() {
  isOpen.value = !isOpen.value;
  if (isOpen.value) {
    nextTick(updatePosition);
  }
}

function setHour(h) {
  selectedHour.value = h;
  emitTime();
}

function setMinute(m) {
  selectedMinute.value = m;
  emitTime();
}

function setPeriod(p) {
  selectedPeriod.value = p;
  emitTime();
}

function applyQuickSlot(val) {
  emit("update:modelValue", val);
  isOpen.value = false;
}

function clearTime() {
  emit("update:modelValue", "");
  isOpen.value = false;
}

function handleClickOutside(e) {
  if (
    isOpen.value &&
    rootRef.value &&
    !rootRef.value.contains(e.target) &&
    (!popoverRef.value || !popoverRef.value.contains(e.target))
  ) {
    isOpen.value = false;
  }
}

function handleKeydown(e) {
  if (e.key === "Escape" && isOpen.value) {
    isOpen.value = false;
  }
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
.picker-root {
  position: relative;
}

.picker-trigger {
  cursor: pointer;
  background-color: rgba(255, 255, 255, 0.07);
  border-color: rgba(255, 255, 255, 0.16);
  color: #f1f5f9;
  min-height: 38px;
}

.picker-trigger.is-open {
  border-color: var(--sunset-coral);
  box-shadow: none;
}

.chevron-icon {
  transition: transform 0.18s ease;
}

.chevron-icon.rotated {
  transform: rotate(180deg);
}

.picker-hidden-input {
  position: absolute;
  opacity: 0;
  width: 1px;
  height: 1px;
  pointer-events: none;
  bottom: 0;
  left: 50%;
}

.picker-popover {
  color-scheme: dark;
  width: 268px;
  background: rgba(18, 24, 38, 0.72);
  backdrop-filter: blur(22px) saturate(145%);
  -webkit-backdrop-filter: blur(22px) saturate(145%);
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 12px;
  padding: 0.8rem;
  color: #f1f5f9;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.14),
    0 18px 42px -12px rgba(0, 0, 0, 0.65);
}

.time-section-label {
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #94a3b8;
}

.slot-chip {
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(255, 255, 255, 0.06);
  color: #e2e8f0;
  font-size: 0.72rem;
  font-weight: 600;
  padding: 0.2rem 0.45rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all 0.14s ease;
}

.slot-chip:hover {
  border-color: var(--sunset-coral);
  color: #ffbfa3;
}

.slot-chip.active {
  background: var(--sunset-coral);
  border-color: var(--sunset-coral);
  color: #FFFFFF;
}

.time-columns {
  display: grid;
  grid-template-columns: 1fr 1fr 0.9fr;
  gap: 0.45rem;
}

.time-col-head {
  display: block;
  text-align: center;
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  color: #94a3b8;
  margin-bottom: 0.25rem;
}

.time-scroll {
  max-height: 152px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 2px;
  padding-right: 2px;
}

.time-option {
  border: none;
  background: transparent;
  color: #e2e8f0;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.28rem 0.35rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: background-color 0.12s ease, color 0.12s ease;
}

.time-option:hover {
  background: rgba(239, 131, 84, 0.2);
  color: #ffbfa3;
}

.time-option.active {
  background: var(--sunset-coral);
  color: #FFFFFF;
}

.btn-link-subtle {
  background: transparent;
  border: none;
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.15rem 0.35rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
}

/* Popover Motion (matches DatePicker) */
.picker-pop-enter-active,
.picker-pop-leave-active,
.picker-pop-up-enter-active,
.picker-pop-up-leave-active {
  transition: opacity 0.18s cubic-bezier(0.16, 1, 0.3, 1), transform 0.18s cubic-bezier(0.16, 1, 0.3, 1);
}

.picker-pop-enter-active,
.picker-pop-leave-active {
  transform-origin: top left;
}

.picker-pop-enter-from,
.picker-pop-leave-to {
  opacity: 0;
  transform: translateY(-6px) scale(0.97);
}

.picker-pop-up-enter-active,
.picker-pop-up-leave-active {
  transform-origin: bottom left;
}

.picker-pop-up-enter-from,
.picker-pop-up-leave-to {
  opacity: 0;
  transform: translateY(6px) scale(0.97);
}
</style>
