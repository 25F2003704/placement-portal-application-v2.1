<template>
  <div class="picker-root" ref="rootRef">
    <button
      type="button"
      class="form-control picker-trigger d-flex align-items-center justify-content-between text-start"
      :class="{ 'is-open': isOpen, 'text-muted': !modelValue }"
      @click="toggleOpen"
    >
      <span class="d-flex align-items-center gap-2 text-truncate">
        <CalendarIcon :size="15" class="text-coral flex-shrink-0" />
        <span>{{ displayLabel }}</span>
      </span>
      <ChevronDown :size="14" class="text-muted chevron-icon" :class="{ rotated: isOpen }" />
    </button>

    <!-- Hidden input for native HTML form required validation -->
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
          aria-label="Choose date"
        >
        <!-- Month & Year Controls -->
        <div class="d-flex align-items-center justify-content-between gap-2 mb-2">
          <button type="button" class="nav-arrow-btn" aria-label="Previous month" @click="prevMonth">
            <ChevronLeft :size="15" />
          </button>

          <div class="d-flex align-items-center gap-1 flex-grow-1 justify-content-center">
            <select v-model.number="viewMonth" class="form-select form-select-sm picker-select" aria-label="Month">
              <option v-for="(m, idx) in monthNames" :key="m" :value="idx">{{ m }}</option>
            </select>
            <select v-model.number="viewYear" class="form-select form-select-sm picker-select year-select" aria-label="Year">
              <option v-for="y in yearOptions" :key="y" :value="y">{{ y }}</option>
            </select>
          </div>

          <button type="button" class="nav-arrow-btn" aria-label="Next month" @click="nextMonth">
            <ChevronRight :size="15" />
          </button>
        </div>

        <!-- Weekday Headers -->
        <div class="calendar-grid weekday-row mb-1">
          <span v-for="day in weekdays" :key="day" class="weekday-cell">{{ day }}</span>
        </div>

        <!-- Days Grid -->
        <div class="calendar-grid">
          <button
            v-for="cell in calendarCells"
            :key="cell.key"
            type="button"
            class="day-cell"
            :disabled="cell.isDisabled"
            :class="{
              'is-outside': !cell.inCurrentMonth,
              'is-today': cell.isToday,
              'is-selected': cell.iso === modelValue,
              'is-disabled': cell.isDisabled,
            }"
            @click="selectDate(cell.iso, cell.isDisabled)"
          >
            {{ cell.day }}
          </button>
        </div>

        <!-- Footer -->
        <div class="d-flex justify-content-between align-items-center pt-2 mt-2 border-top border-white border-opacity-10">
          <button type="button" class="btn-link-subtle" @click="selectToday">Today</button>
          <button v-if="modelValue && !required" type="button" class="btn-link-subtle text-danger" @click="clearDate">
            Clear
          </button>
        </div>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, computed, watch, nextTick, onMounted, onBeforeUnmount } from "vue";
import { Calendar as CalendarIcon, ChevronDown, ChevronLeft, ChevronRight } from "lucide-vue-next";

const props = defineProps({
  modelValue: { type: String, default: "" },
  placeholder: { type: String, default: "Pick a date" },
  required: { type: Boolean, default: false },
  placement: { type: String, default: "top" }, // top | bottom
  minDate: { type: String, default: "" }, // 'today' | 'YYYY-MM-DD'
});

const emit = defineEmits(["update:modelValue"]);

const isOpen = ref(false);
const rootRef = ref(null);
const popoverRef = ref(null);
const effectivePlacement = ref(props.placement);
const popoverStyle = ref({});

const now = new Date();
const viewYear = ref(now.getFullYear());
const viewMonth = ref(now.getMonth());

const monthNames = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];
const weekdays = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"];

const yearOptions = computed(() => {
  const current = now.getFullYear();
  const list = [];
  for (let y = current - 5; y <= current + 10; y++) list.push(y);
  return list;
});

function parseIso(iso) {
  if (!iso || !/^\d{4}-\d{2}-\d{2}$/.test(iso)) return null;
  const [y, m, d] = iso.split("-").map(Number);
  return new Date(y, m - 1, d);
}

function toIso(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, "0");
  const d = String(date.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

watch(
  () => props.modelValue,
  (val) => {
    const parsed = parseIso(val);
    if (parsed) {
      viewYear.value = parsed.getFullYear();
      viewMonth.value = parsed.getMonth();
    }
  },
  { immediate: true }
);

const displayLabel = computed(() => {
  const parsed = parseIso(props.modelValue);
  if (!parsed) return props.placeholder;
  return parsed.toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });
});

const todayIso = toIso(now);

const resolvedMinIso = computed(() => {
  if (!props.minDate) return "";
  return props.minDate === "today" ? todayIso : props.minDate;
});

const calendarCells = computed(() => {
  const firstDay = new Date(viewYear.value, viewMonth.value, 1);
  const startOffset = firstDay.getDay();
  const startDate = new Date(viewYear.value, viewMonth.value, 1 - startOffset);

  const cells = [];
  for (let i = 0; i < 42; i++) {
    const d = new Date(startDate.getFullYear(), startDate.getMonth(), startDate.getDate() + i);
    const iso = toIso(d);
    cells.push({
      key: iso,
      day: d.getDate(),
      iso,
      inCurrentMonth: d.getMonth() === viewMonth.value,
      isToday: iso === todayIso,
      isDisabled: Boolean(resolvedMinIso.value && iso < resolvedMinIso.value),
    });
  }
  return cells;
});

function updatePosition() {
  if (!rootRef.value) return;
  const r = rootRef.value.getBoundingClientRect();
  const popHeight = 320;
  const spaceAbove = r.top;
  const spaceBelow = window.innerHeight - r.bottom;
  const placeTop = props.placement === "top" ? spaceAbove >= popHeight || spaceAbove > spaceBelow : spaceBelow < popHeight && spaceAbove > spaceBelow;
  effectivePlacement.value = placeTop ? "top" : "bottom";
  const left = Math.min(Math.max(8, r.left), Math.max(8, window.innerWidth - 296));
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

function prevMonth() {
  if (viewMonth.value === 0) {
    viewMonth.value = 11;
    viewYear.value -= 1;
  } else {
    viewMonth.value -= 1;
  }
}

function nextMonth() {
  if (viewMonth.value === 11) {
    viewMonth.value = 0;
    viewYear.value += 1;
  } else {
    viewMonth.value += 1;
  }
}

function selectDate(iso, disabled = false) {
  if (disabled) return;
  emit("update:modelValue", iso);
  isOpen.value = false;
}

function selectToday() {
  emit("update:modelValue", todayIso);
  isOpen.value = false;
}

function clearDate() {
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
  width: 288px;
  background: rgba(18, 24, 38, 0.72);
  backdrop-filter: blur(22px) saturate(145%);
  -webkit-backdrop-filter: blur(22px) saturate(145%);
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 12px;
  padding: 0.85rem;
  color: #f1f5f9;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.14),
    0 18px 42px -12px rgba(0, 0, 0, 0.65);
}

.nav-arrow-btn {
  width: 28px;
  height: 28px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(255, 255, 255, 0.06);
  color: #e2e8f0;
  border-radius: var(--radius-sm);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.14s ease;
}

.nav-arrow-btn:hover {
  background: rgba(255, 255, 255, 0.14);
  border-color: rgba(255, 255, 255, 0.28);
}

.picker-select {
  color-scheme: dark;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.22rem 1.5rem 0.22rem 0.45rem;
  border-radius: var(--radius-sm);
  background-color: rgba(255, 255, 255, 0.07);
  border-color: rgba(255, 255, 255, 0.15);
  color: #f1f5f9;
}

.picker-select option {
  background-color: #161d2e;
  color: #f1f5f9;
}

.year-select {
  max-width: 78px;
}

.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 2px;
}

.weekday-cell {
  text-align: center;
  font-size: 0.7rem;
  font-weight: 700;
  color: #94a3b8;
  padding: 0.25rem 0;
}

.day-cell {
  height: 32px;
  border: none;
  background: transparent;
  border-radius: var(--radius-sm);
  font-size: 0.8rem;
  font-weight: 500;
  color: #e2e8f0;
  cursor: pointer;
  transition: background-color 0.12s ease, color 0.12s ease, transform 0.12s ease;
}

.day-cell:hover {
  background-color: rgba(239, 131, 84, 0.2);
  color: #ffbfa3;
}

.day-cell.is-outside {
  color: #64748b;
}

.day-cell.is-today:not(.is-selected) {
  border: 1px solid var(--sunset-coral);
  font-weight: 700;
}

.day-cell.is-selected {
  background-color: var(--sunset-coral);
  color: #FFFFFF;
  font-weight: 700;
}

.day-cell.is-disabled {
  opacity: 0.3;
  cursor: not-allowed;
  pointer-events: none;
}

.btn-link-subtle {
  background: transparent;
  border: none;
  font-size: 0.76rem;
  font-weight: 600;
  color: #ffbfa3;
  padding: 0.15rem 0.35rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
}

.btn-link-subtle:hover {
  background: rgba(255, 255, 255, 0.08);
}

/* Popover Motion */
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
