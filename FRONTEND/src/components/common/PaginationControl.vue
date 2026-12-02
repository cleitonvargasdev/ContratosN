<template>
  <footer class="app-pagination" aria-label="Paginação">
    <div class="app-pagination__range">{{ rangeLabel }} registros</div>
    <div v-if="pageSizeOptions.length" class="app-pagination__size">
      <label :for="selectId">{{ pageSizeLabel }}</label>
      <select :id="selectId" :value="pageSize" :disabled="disabled" @change="emitPageSize">
        <option v-for="option in pageSizeOptions" :key="option" :value="option">{{ option }}</option>
      </select>
    </div>
    <nav class="app-pagination__pages" aria-label="Páginas">
      <button type="button" aria-label="Página anterior" :disabled="disabled || page <= 1" @click="emit('change-page', page - 1)">&#8249;</button>
      <template v-for="(item, index) in pageItems" :key="`${item}-${index}`">
        <span v-if="item === 'ellipsis'" class="app-pagination__ellipsis" aria-hidden="true">…</span>
        <button v-else type="button" :class="{ 'app-pagination__page--current': item === page }" :aria-current="item === page ? 'page' : undefined" :aria-label="`Página ${item}`" :disabled="disabled" @click="emit('change-page', item)">{{ item }}</button>
      </template>
      <button type="button" aria-label="Próxima página" :disabled="disabled || page >= totalPages" @click="emit('change-page', page + 1)">&#8250;</button>
    </nav>
  </footer>
</template>

<script setup lang="ts">
import { computed } from 'vue'

const props = withDefaults(defineProps<{
  page: number
  pageSize: number
  total: number
  pageSizeOptions?: number[]
  pageSizeLabel?: string
  disabled?: boolean
  selectId?: string
}>(), {
  pageSizeOptions: () => [],
  pageSizeLabel: 'Linhas por página',
  disabled: false,
  selectId: 'pagination-page-size',
})

const emit = defineEmits<{
  'change-page': [page: number]
  'change-page-size': [pageSize: number]
}>()

const totalPages = computed(() => Math.max(1, Math.ceil(props.total / props.pageSize)))
const rangeLabel = computed(() => {
  if (!props.total) return '0 a 0 de 0'
  const start = (props.page - 1) * props.pageSize + 1
  const end = Math.min(props.page * props.pageSize, props.total)
  return `${start} a ${end} de ${props.total}`
})
const pageItems = computed<Array<number | 'ellipsis'>>(() => {
  const pages = totalPages.value
  if (pages <= 7) return Array.from({ length: pages }, (_, index) => index + 1)
  if (props.page <= 4) return [1, 2, 3, 4, 5, 'ellipsis', pages]
  if (props.page >= pages - 3) return [1, 'ellipsis', pages - 4, pages - 3, pages - 2, pages - 1, pages]
  return [1, 'ellipsis', props.page - 1, props.page, props.page + 1, 'ellipsis', pages]
})

function emitPageSize(event: Event) {
  const value = Number((event.target as HTMLSelectElement).value)
  if (Number.isFinite(value)) emit('change-page-size', value)
}
</script>

<style scoped>
.app-pagination { display: flex; align-items: center; gap: 12px; margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--line); color: var(--text-muted); font-size: 12px; }
.app-pagination__range { margin-right: auto; white-space: nowrap; }.app-pagination__size, .app-pagination__pages { display: flex; align-items: center; gap: 8px; }.app-pagination__size { white-space: nowrap; }.app-pagination__size select { width: 92px; height: 38px; padding: 0 28px 0 12px; border: 1px solid rgba(36, 48, 59, .16); border-radius: 6px; background: #fff; color: #4f5b66; font: inherit; }.app-pagination__pages { justify-content: flex-end; }.app-pagination__pages button, .app-pagination__ellipsis { display: inline-grid; width: 38px; height: 38px; place-items: center; border-radius: 6px; font: inherit; }.app-pagination__pages button { border: 0; background: #f1f2f4; color: #56616d; cursor: pointer; }.app-pagination__pages button:not(:disabled):hover { background: #e5e8eb; }.app-pagination__pages button:disabled { color: #aeb5bc; cursor: default; }.app-pagination__pages .app-pagination__page--current { background: #fff2d4; color: #e39a11; font-weight: 700; }.app-pagination__ellipsis { color: #8b949d; }
@media (max-width: 760px) { .app-pagination { flex-wrap: wrap; gap: 12px; }.app-pagination__pages { width: 100%; justify-content: center; flex-wrap: wrap; } }
</style>
