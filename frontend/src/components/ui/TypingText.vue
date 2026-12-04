<template>
  <component :is="tag" class="typing-text-wrap">
    <span>{{ displayedText }}</span>
    <span
      v-if="showCursor"
      class="typing-cursor"
      :class="{ 'is-done': isDone }"
      aria-hidden="true"
    ></span>
  </component>
</template>

<script setup>
import { ref, watch, computed, onBeforeUnmount } from "vue";

const props = defineProps({
  text: { type: String, required: true },
  tag: { type: String, default: "span" },
  speed: { type: Number, default: 26 },
  delay: { type: Number, default: 0 },
  holdDelay: { type: Number, default: 1000 },
  loop: { type: Boolean, default: false },
  cursor: { type: Boolean, default: true },
  hideCursorOnDone: { type: Boolean, default: true },
});

const displayedText = ref("");
const isDone = ref(false);
const cursorVisible = ref(true);

let timerId = null;

const prefersReducedMotion =
  typeof window !== "undefined" &&
  window.matchMedia &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const showCursor = computed(() => {
  if (!props.cursor) return false;
  if (props.hideCursorOnDone && !cursorVisible.value) return false;
  return true;
});

function clearTimers() {
  if (timerId !== null) {
    clearTimeout(timerId);
    timerId = null;
  }
}

function startTyping() {
  clearTimers();
  const fullText = props.text || "";

  if (prefersReducedMotion || !fullText) {
    displayedText.value = fullText;
    isDone.value = true;
    cursorVisible.value = !props.hideCursorOnDone;
    return;
  }

  displayedText.value = "";
  isDone.value = false;
  cursorVisible.value = true;

  let index = 0;

  const typeNext = () => {
    if (index < fullText.length) {
      index += 1;
      displayedText.value = fullText.slice(0, index);
      timerId = setTimeout(typeNext, props.speed);
    } else {
      isDone.value = true;
      if (props.loop) {
        timerId = setTimeout(startTyping, props.holdDelay);
      } else if (props.hideCursorOnDone) {
        timerId = setTimeout(() => {
          cursorVisible.value = false;
        }, 900);
      }
    }
  };

  if (props.delay > 0) {
    timerId = setTimeout(typeNext, props.delay);
  } else {
    typeNext();
  }
}

watch(
  () => [props.text, props.delay, props.loop],
  () => {
    startTyping();
  },
  { immediate: true }
);

onBeforeUnmount(() => {
  clearTimers();
});
</script>

<style scoped>
.typing-text-wrap {
  display: inline;
}

.typing-cursor {
  display: inline-block;
  width: 2.5px;
  height: 0.92em;
  margin-left: 3px;
  vertical-align: -0.08em;
  border-radius: 999px;
  background-color: #EF8354;
  animation: typingBlink 0.75s steps(2, start) infinite;
}

@keyframes typingBlink {
  0%, 49% {
    opacity: 1;
  }
  50%, 100% {
    opacity: 0;
  }
}
</style>
