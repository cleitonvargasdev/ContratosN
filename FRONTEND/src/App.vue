<template>
  <RouterView />
  <Transition name="scroll-top">
    <button
      v-if="showScrollTop"
      class="scroll-top-button"
      type="button"
      aria-label="Voltar ao topo"
      title="Voltar ao topo"
      @click="scrollToTop"
    >
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5m0 0-6 6m6-6 6 6" /></svg>
    </button>
  </Transition>
</template>

<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { RouterView } from 'vue-router'

const showScrollTop = ref(false)

function updateScrollTopVisibility() {
  showScrollTop.value = window.scrollY > 240
}

function scrollToTop() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

onMounted(() => {
  updateScrollTopVisibility()
  window.addEventListener('scroll', updateScrollTopVisibility, { passive: true })
})

onBeforeUnmount(() => {
  window.removeEventListener('scroll', updateScrollTopVisibility)
})
</script>

<style>
.scroll-top-button {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 80;
  display: grid;
  width: 44px;
  height: 44px;
  place-items: center;
  border: 0;
  border-radius: 50%;
  background: #ffb300;
  color: #fff;
  box-shadow: 0 8px 18px rgba(177, 117, 0, 0.28);
  cursor: pointer;
}

.scroll-top-button:hover { background: #f0a700; }
.scroll-top-button:focus-visible { outline: 3px solid rgba(255, 179, 0, 0.35); outline-offset: 3px; }
.scroll-top-button svg { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-linecap: round; stroke-linejoin: round; stroke-width: 1.8; }
.scroll-top-enter-active, .scroll-top-leave-active { transition: opacity 160ms ease, transform 160ms ease; }
.scroll-top-enter-from, .scroll-top-leave-to { opacity: 0; transform: translateY(8px); }
@media (max-width: 760px) { .scroll-top-button { right: 16px; bottom: 16px; } }
</style>
