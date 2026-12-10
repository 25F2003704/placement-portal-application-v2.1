<template>
  <div class="ac-root" :class="{ 'is-spotlight': spotlight }" ref="rootRef">
    <div class="ac-input-wrap">
      <Search :size="spotlight ? 17 : 15" class="ac-search-icon" />
      <input
        ref="inputRef"
        type="text"
        class="form-control form-control-sm ac-input"
        :placeholder="placeholder"
        :value="modelValue"
        @focus="isOpen = true"
        @input="onInput"
        @keydown.down.prevent="moveHighlight(1)"
        @keydown.up.prevent="moveHighlight(-1)"
        @keydown.enter.prevent="selectHighlighted"
        @keydown.escape="spotlight ? $emit('close') : (isOpen = false)"
      />
      <button
        v-if="modelValue"
        type="button"
        class="ac-clear-btn"
        aria-label="Clear search"
        @click="clearSearch"
      >
        <X :size="13" />
      </button>
    </div>

    <Transition name="ac-drop">
      <div
        v-if="(spotlight || isOpen) && (modelValue.trim() || totalResults > 0)"
        class="ac-dropdown"
        :class="{ 'shadow-lg': !spotlight }"
        role="listbox"
      >
        <div v-if="filteredGroups.length === 0" class="ac-empty small text-muted text-center py-3 px-3">
          No matches for "{{ modelValue }}"
        </div>

        <div v-else class="ac-scroll">
          <div v-for="group in filteredGroups" :key="group.category" class="ac-group">
            <div class="ac-category-header d-flex align-items-center justify-content-between">
              <span>{{ group.category }}</span>
              <span class="ac-cat-count">{{ group.items.length }}</span>
            </div>

            <button
              v-for="item in group.items"
              :key="item.uid"
              type="button"
              class="ac-item"
              :class="{ 'is-active': item.flatIndex === highlightedIndex }"
              @mouseenter="highlightedIndex = item.flatIndex"
              @click="selectItem(item)"
            >
              <div class="min-w-0 flex-grow-1 text-start">
                <div class="ac-item-label text-truncate">{{ item.label }}</div>
                <div v-if="item.sub" class="ac-item-sub text-truncate">{{ item.sub }}</div>
              </div>
              <span v-if="item.meta" class="ac-item-meta flex-shrink-0">{{ item.meta }}</span>
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from "vue";
import { Search, X } from "lucide-vue-next";

const props = defineProps({
  modelValue: { type: String, default: "" },
  placeholder: { type: String, default: "Search..." },
  groups: { type: Array, default: () => [] }, // [{ category: 'Companies', items: [{ id, label, sub, meta, actionPayload }] }]
  spotlight: { type: Boolean, default: false },
});

const emit = defineEmits(["update:modelValue", "select", "close"]);

const rootRef = ref(null);
const inputRef = ref(null);
const isOpen = ref(false);

function focusInput() {
  inputRef.value?.focus();
}

defineExpose({ focusInput });
const highlightedIndex = ref(-1);

const filteredGroups = computed(() => {
  const q = props.modelValue.toLowerCase().trim();
  let flatIdx = 0;

  return props.groups
    .map((group) => {
      const matched = (group.items || [])
        .filter((item) => {
          if (!q) return true;
          return (
            item.label?.toLowerCase().includes(q) ||
            item.sub?.toLowerCase().includes(q) ||
            item.meta?.toLowerCase().includes(q)
          );
        })
        .slice(0, 5)
        .map((item, idx) => ({
          ...item,
          category: group.category,
          uid: `${group.category}-${item.id ?? idx}`,
          flatIndex: flatIdx++,
        }));

      return { category: group.category, items: matched };
    })
    .filter((g) => g.items.length > 0);
});

const flatItems = computed(() => filteredGroups.value.flatMap((g) => g.items));
const totalResults = computed(() => flatItems.value.length);

function onInput(e) {
  emit("update:modelValue", e.target.value);
  isOpen.value = true;
  highlightedIndex.value = -1;
}

function clearSearch() {
  emit("update:modelValue", "");
  highlightedIndex.value = -1;
}

function moveHighlight(delta) {
  if (!isOpen.value) isOpen.value = true;
  const len = flatItems.value.length;
  if (len === 0) return;
  highlightedIndex.value = (highlightedIndex.value + delta + len) % len;
}

function selectHighlighted() {
  if (highlightedIndex.value >= 0 && highlightedIndex.value < flatItems.value.length) {
    selectItem(flatItems.value[highlightedIndex.value]);
  }
}

function selectItem(item) {
  emit("update:modelValue", item.queryValue ?? item.label);
  emit("select", item);
  isOpen.value = false;
  highlightedIndex.value = -1;
}

function handleClickOutside(e) {
  if (isOpen.value && rootRef.value && !rootRef.value.contains(e.target)) {
    isOpen.value = false;
  }
}

onMounted(() => {
  document.addEventListener("mousedown", handleClickOutside);
});

onBeforeUnmount(() => {
  document.removeEventListener("mousedown", handleClickOutside);
});
</script>

<style scoped>
.ac-root {
  position: relative;
  width: 100%;
  max-width: 420px;
}

.ac-root.is-spotlight {
  max-width: 100%;
}

.ac-root.is-spotlight .ac-input {
  height: 48px;
  padding-left: 2.65rem;
  padding-right: 2.5rem;
  background: transparent;
  border: none;
  border-radius: 0;
  color: #1e293b;
  font-size: 0.96rem;
}

.ac-root.is-spotlight .ac-input::placeholder {
  color: #64748b;
}

.ac-root.is-spotlight .ac-input:focus {
  background: transparent;
  color: #0f172a;
}

.ac-root.is-spotlight .ac-search-icon {
  left: 1rem;
  color: #ef8354;
}

.ac-root.is-spotlight .ac-clear-btn {
  color: #64748b;
}

.ac-root.is-spotlight .ac-dropdown {
  position: static;
  margin-top: 0;
  background: transparent;
  border: none;
  border-top: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 0;
  max-height: 360px;
}

.ac-root.is-spotlight .ac-category-header {
  color: #64748b;
}

.ac-root.is-spotlight .ac-item-label {
  color: #1e293b;
}

.ac-root.is-spotlight .ac-item-sub {
  color: #64748b;
}

.ac-root.is-spotlight .ac-item:hover,
.ac-root.is-spotlight .ac-item.is-active {
  background: rgba(239, 131, 84, 0.12);
}

.ac-root.is-spotlight .ac-item-meta {
  background: rgba(15, 23, 42, 0.06);
  color: #475569;
}

.ac-input-wrap {
  position: relative;
  display: flex;
  align-items: center;
}

.ac-search-icon {
  position: absolute;
  left: 0.78rem;
  color: #64748b;
  pointer-events: none;
}

.ac-input {
  padding-left: 2.2rem;
  padding-right: 2rem;
  background: #ebedf2;
  border: 1px solid #d5dbe4;
  color: #1e293b;
  border-radius: 10px;
  font-size: 0.84rem;
  height: 36px;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.ac-input::placeholder {
  color: #64748b;
}

.ac-input:focus {
  background: #ffffff;
  border-color: var(--sunset-coral);
  color: #0f172a;
  box-shadow: none;
}

.ac-clear-btn {
  position: absolute;
  right: 0.5rem;
  border: none;
  background: transparent;
  color: #64748b;
  padding: 0.2rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.ac-clear-btn:hover {
  color: #1e293b;
}

.ac-dropdown {
  position: absolute;
  top: calc(100% + 6px);
  left: 0;
  right: 0;
  z-index: 1080;
  background: #f8f9fb;
  border: 1px solid #d5dbe4;
  border-radius: 12px;
  overflow: hidden;
}

.ac-scroll {
  max-height: 16rem;
  overflow-y: auto;
  padding: 0.35rem;
}

.ac-group + .ac-group {
  margin-top: 0.35rem;
  padding-top: 0.35rem;
  border-top: 1px solid #e2e6ed;
}

.ac-category-header {
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #64748b;
  padding: 0.25rem 0.55rem;
}

.ac-cat-count {
  font-family: var(--font-mono, monospace);
  font-size: 0.66rem;
  background: rgba(239, 131, 84, 0.16);
  color: #c25324;
  padding: 0.05rem 0.4rem;
  border-radius: 5px;
}

.ac-item {
  width: 100%;
  border: none;
  background: transparent;
  padding: 0.45rem 0.6rem;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  cursor: pointer;
  transition: background-color 0.12s ease;
}

.ac-item:hover,
.ac-item.is-active {
  background: rgba(239, 131, 84, 0.12);
}

.ac-item-label {
  font-size: 0.83rem;
  font-weight: 600;
  color: #1e293b;
}

.ac-item-sub {
  font-size: 0.72rem;
  color: #64748b;
}

.ac-item-meta {
  font-size: 0.7rem;
  font-weight: 600;
  color: #c25324;
  background: rgba(239, 131, 84, 0.14);
  padding: 0.12rem 0.45rem;
  border-radius: 5px;
}

.ac-drop-enter-active,
.ac-drop-leave-active {
  transition: opacity 0.16s cubic-bezier(0.16, 1, 0.3, 1), transform 0.16s cubic-bezier(0.16, 1, 0.3, 1);
  transform-origin: top center;
}

.ac-drop-enter-from,
.ac-drop-leave-to {
  opacity: 0;
  transform: translateY(-4px) scale(0.985);
}
</style>
