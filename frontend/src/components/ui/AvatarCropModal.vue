<template>
  <EmergingDialog
    :visible="visible"
    max-width="430px"
    theme="dark"
    :z-index="1095"
    :close-on-backdrop="false"
    @close="$emit('close')"
  >
    <div class="p-4">
      <div class="d-flex align-items-center justify-content-between mb-3">
        <div>
          <h5 class="fw-bold text-white mb-0">Adjust Profile Photo</h5>
          <p class="small mb-0" style="color: rgba(255, 255, 255, 0.6);">
            Drag to reposition and use the slider to zoom.
          </p>
        </div>
        <button type="button" class="btn-dialog-close" aria-label="Close" @click="$emit('close')">
          <X :size="18" />
        </button>
      </div>

      <!-- Circular Crop Stage -->
      <div class="d-flex justify-content-center my-4">
        <div
          class="crop-stage"
          @pointerdown="startDrag"
          @pointermove="onDrag"
          @pointerup="endDrag"
          @pointercancel="endDrag"
        >
          <span class="crop-ring" aria-hidden="true"></span>
          <div class="crop-circle">
            <img
              v-if="imageSrc"
              ref="imgEl"
              :src="imageSrc"
              alt="Crop preview"
              class="crop-img"
              draggable="false"
              :style="imgStyle"
              @load="onImageLoad"
            />
          </div>
        </div>
      </div>

      <!-- Zoom Slider -->
      <div class="mb-4">
        <div class="d-flex align-items-center justify-content-between mb-1">
          <label for="avatar-zoom-range" class="small fw-semibold text-white-50">
            Zoom ({{ Math.round(zoom * 100) }}%)
          </label>
          <button type="button" class="btn btn-link btn-sm p-0 text-coral text-decoration-none" @click="resetView">
            Reset
          </button>
        </div>
        <div class="d-flex align-items-center gap-2">
          <ZoomOut :size="15" class="text-white-50 flex-shrink-0" />
          <input
            id="avatar-zoom-range"
            v-model.number="zoom"
            type="range"
            min="1"
            max="2.6"
            step="0.02"
            class="form-range flex-grow-1 custom-zoom-range"
          />
          <ZoomIn :size="15" class="text-white-50 flex-shrink-0" />
        </div>
      </div>

      <div class="d-flex justify-content-end gap-2">
        <button type="button" class="btn btn-outline-light btn-sm px-3" @click="$emit('close')">
          Cancel
        </button>
        <button type="button" class="btn btn-primary btn-sm px-4" @click="saveCropped">
          Save Photo
        </button>
      </div>
    </div>
  </EmergingDialog>
</template>

<script setup>
import { ref, computed, watch } from "vue";
import { X, ZoomIn, ZoomOut } from "lucide-vue-next";
import EmergingDialog from "./EmergingDialog.vue";

const FRAME_SIZE = 196;

const props = defineProps({
  visible: { type: Boolean, default: false },
  imageSrc: { type: String, default: "" },
});

const emit = defineEmits(["save", "close"]);

const imgEl = ref(null);
const naturalW = ref(1);
const naturalH = ref(1);
const zoom = ref(1);
const offsetX = ref(0);
const offsetY = ref(0);
const dragging = ref(false);
const dragStart = ref({ x: 0, y: 0, ox: 0, oy: 0 });

watch(
  () => props.imageSrc,
  () => {
    resetView();
  }
);

function resetView() {
  zoom.value = 1;
  offsetX.value = 0;
  offsetY.value = 0;
}

function onImageLoad() {
  if (!imgEl.value) return;
  naturalW.value = imgEl.value.naturalWidth || 1;
  naturalH.value = imgEl.value.naturalHeight || 1;
}

const baseScale = computed(() => {
  const minSide = Math.min(naturalW.value, naturalH.value) || 1;
  return FRAME_SIZE / minSide;
});

const renderedW = computed(() => naturalW.value * baseScale.value * zoom.value);
const renderedH = computed(() => naturalH.value * baseScale.value * zoom.value);

const clampedOffset = computed(() => {
  const maxX = Math.max(0, (renderedW.value - FRAME_SIZE) / 2);
  const maxY = Math.max(0, (renderedH.value - FRAME_SIZE) / 2);
  return {
    x: Math.max(-maxX, Math.min(maxX, offsetX.value)),
    y: Math.max(-maxY, Math.min(maxY, offsetY.value)),
  };
});

const imgStyle = computed(() => ({
  width: `${renderedW.value}px`,
  height: `${renderedH.value}px`,
  transform: `translate(calc(-50% + ${clampedOffset.value.x}px), calc(-50% + ${clampedOffset.value.y}px))`,
}));

function startDrag(e) {
  dragging.value = true;
  e.currentTarget.setPointerCapture?.(e.pointerId);
  dragStart.value = {
    x: e.clientX,
    y: e.clientY,
    ox: clampedOffset.value.x,
    oy: clampedOffset.value.y,
  };
}

function onDrag(e) {
  if (!dragging.value) return;
  offsetX.value = dragStart.value.ox + (e.clientX - dragStart.value.x);
  offsetY.value = dragStart.value.oy + (e.clientY - dragStart.value.y);
}

function endDrag() {
  dragging.value = false;
  offsetX.value = clampedOffset.value.x;
  offsetY.value = clampedOffset.value.y;
}

function saveCropped() {
  if (!imgEl.value) return;
  const outSize = 256;
  const canvas = document.createElement("canvas");
  canvas.width = outSize;
  canvas.height = outSize;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  const scaleFactor = outSize / FRAME_SIZE;
  const drawW = renderedW.value * scaleFactor;
  const drawH = renderedH.value * scaleFactor;
  const drawX = outSize / 2 - drawW / 2 + clampedOffset.value.x * scaleFactor;
  const drawY = outSize / 2 - drawH / 2 + clampedOffset.value.y * scaleFactor;

  ctx.clearRect(0, 0, outSize, outSize);
  ctx.drawImage(imgEl.value, drawX, drawY, drawW, drawH);

  const dataUrl = canvas.toDataURL("image/png");
  emit("save", dataUrl);
}
</script>

<style scoped>
.btn-dialog-close {
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.6);
  padding: 0.25rem;
  border-radius: 6px;
  cursor: pointer;
}

.btn-dialog-close:hover {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.08);
}

.crop-stage {
  position: relative;
  width: 196px;
  height: 196px;
  cursor: grab;
  touch-action: none;
  user-select: none;
}

.crop-stage:active {
  cursor: grabbing;
}

.crop-ring {
  position: absolute;
  inset: -4px;
  border-radius: 9999px;
  padding: 2.5px;
  background: conic-gradient(from 0deg, #ef8354, #ffba9b, #38bdf8, #ef8354);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}

.crop-circle {
  width: 100%;
  height: 100%;
  border-radius: 9999px;
  overflow: hidden;
  position: relative;
  background: #141a2a;
}

.crop-img {
  position: absolute;
  top: 50%;
  left: 50%;
  max-width: none;
  user-select: none;
  pointer-events: none;
}

.custom-zoom-range::-webkit-slider-thumb {
  background: #ef8354;
}

.custom-zoom-range::-moz-range-thumb {
  background: #ef8354;
}
</style>
