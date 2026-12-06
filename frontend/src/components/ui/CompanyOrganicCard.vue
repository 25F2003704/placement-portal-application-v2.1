<template>
  <div
    class="organic-card-shell h-100"
    role="button"
    tabindex="0"
    @click="$emit('open', companyItem, $event)"
    @keydown.enter="$emit('open', companyItem, $event)"
  >
    <div class="organic-card h-100 d-flex flex-column justify-content-between">
      <!-- Top Visual Banner -->
      <div>
        <div class="organic-card-banner-wrap">
          <div class="organic-card-banner d-flex align-items-center justify-content-between p-3">
            <div class="company-emblem">
              {{ (companyItem.company?.company_name || "C").charAt(0).toUpperCase() }}
            </div>
            <span class="drives-tag">
              {{ companyItem.drives?.length || 0 }} Active {{ (companyItem.drives?.length || 0) === 1 ? "Drive" : "Drives" }}
            </span>
          </div>
        </div>

        <!-- Card Body -->
        <div class="p-3 p-md-4 pb-2">
          <div class="d-flex align-items-center justify-content-between gap-2 mb-1">
            <p class="card-eyebrow mb-0">
              Campus Recruiter
              <span v-if="primaryPackage"> · {{ primaryPackage }} LPA</span>
            </p>
            <span
              v-if="companyItem.drives?.length"
              class="eligibility-chip"
              :class="hasEligibleDrive ? 'is-eligible' : 'is-restricted'"
            >
              {{ hasEligibleDrive ? "Eligible" : "Check Criteria" }}
            </span>
          </div>
          <h6 class="fw-bold mb-1 text-dark">{{ companyItem.company?.company_name }}</h6>
          <p class="small text-muted mb-2 text-truncate">
            <a
              v-if="companyItem.company?.website"
              :href="companyItem.company?.website"
              target="_blank"
              rel="noopener"
              class="text-decoration-none text-coral fw-medium"
              @click.stop
            >
              {{ companyItem.company?.website }}
            </a>
            <span v-else>No website URL</span>
          </p>
          <p v-if="primaryTitle" class="small text-secondary mb-0 text-truncate">
            Latest role: <strong>{{ primaryTitle }}</strong>
          </p>
        </div>
      </div>

      <!-- Footer Action -->
      <div class="organic-card-footer px-3 px-md-4 py-3 d-flex align-items-center justify-content-between">
        <span class="fw-semibold small text-dark">View Openings</span>
        <ArrowRight :size="16" class="footer-arrow text-coral" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { ArrowRight } from "lucide-vue-next";

const props = defineProps({
  companyItem: { type: Object, required: true },
});

defineEmits(["open"]);

const primaryTitle = computed(() => props.companyItem?.drives?.[0]?.title || "");
const primaryPackage = computed(() => props.companyItem?.drives?.[0]?.package || "");
const hasEligibleDrive = computed(() => (props.companyItem?.drives || []).some((d) => d.is_eligible !== false));
</script>

<style scoped>
.eligibility-chip {
  font-size: 0.68rem;
  font-weight: 700;
  padding: 0.16rem 0.48rem;
  border-radius: 999px;
  white-space: nowrap;
}

.eligibility-chip.is-eligible {
  background: rgba(16, 185, 129, 0.14);
  color: #059669;
}

.eligibility-chip.is-restricted {
  background: rgba(245, 158, 11, 0.15);
  color: #b45309;
}

.organic-card-shell {
  cursor: pointer;
  filter: drop-shadow(0 6px 14px rgba(30, 41, 59, 0.09));
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), filter 0.24s ease;
}

.organic-card-shell:hover {
  transform: translateY(-3px);
  filter: drop-shadow(0 10px 22px rgba(30, 41, 59, 0.14));
}

.organic-card-shell:focus-visible {
  outline: 2px solid #EF8354;
  outline-offset: 3px;
  border-radius: 12px;
}

.organic-card {
  background: #f5f6f8;
  border-radius: 12px;
  overflow: hidden;
  /* Signature organic angled bottom-right cutout */
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 22px), calc(100% - 22px) 100%, 0 100%);
  border: 1px solid #dde1e8;
}

.organic-card-banner-wrap {
  padding: 0.65rem 0.65rem 0;
}

.organic-card-banner {
  border-radius: 8px;
  min-height: 70px;
  background: linear-gradient(135deg, #252b3b 0%, #3b465e 100%);
  position: relative;
  overflow: hidden;
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.organic-card-shell:hover .organic-card-banner {
  transform: scale(1.015);
}

.company-emblem {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.22);
  color: #FFFFFF;
  font-family: var(--font-display, "Outfit", sans-serif);
  font-weight: 800;
  font-size: 1.15rem;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  z-index: 1;
}

.drives-tag {
  background: rgba(239, 131, 84, 0.92);
  color: #FFFFFF;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 0.22rem 0.55rem;
  border-radius: 6px;
  position: relative;
  z-index: 1;
}

.card-eyebrow {
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #64748b;
}

.organic-card-footer {
  border-top: 1px solid #e2e6ed;
  margin-top: 0.5rem;
  padding-right: 1.75rem !important;
}

.footer-arrow {
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.organic-card-shell:hover .footer-arrow {
  transform: translateX(6px);
}
</style>
