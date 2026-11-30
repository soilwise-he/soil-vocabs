<script setup>
import { computed } from 'vue'
import { ArrowUpRight } from '@lucide/vue'
import InlineText from './InlineText.vue'
import { formatChangeDate, unseenEntries } from '../changelog.js'

const props = defineProps({
  state: { type: Object, required: true },
  // The newest entry the visitor had seen when this page opened (null on a first visit).
  seenBefore: { type: String, default: null },
  sourceUrl: { type: String, required: true },
})
const emit = defineEmits(['navigate', 'retry'])
const changelog = computed(() => props.state.data)
const newIds = computed(() => new Set(unseenEntries(changelog.value?.entries || [], props.seenBefore).map(entry => entry.id)))
const relay = uri => emit('navigate', uri)
</script>

<template>
  <div class="page-heading">
    <h1>{{ changelog?.title || 'SoilVoc changelog' }}</h1>
    <p v-for="(block, i) in changelog?.intro.filter(block => block.type === 'paragraph') || []" :key="i"><InlineText :tokens="block.inlines" @navigate="relay" /></p>
  </div>
  <p v-if="state.status === 'loading'" class="load-screen">Loading the changelog...</p>
  <div v-else-if="state.status === 'error'" class="empty-state">
    <h2>Changelog unavailable</h2>
    <p>The changelog could not be loaded. It is also available <a :href="sourceUrl" target="_blank" rel="noopener noreferrer">on GitHub<ArrowUpRight :size="13" /></a>.</p>
    <button class="button secondary" @click="emit('retry')">Retry</button>
  </div>
  <p v-else-if="!changelog.entries.length" class="empty-state">No changes have been recorded yet.</p>
  <ol v-else class="changelog-list">
    <li v-for="(entry, index) in changelog.entries" :id="`change-${entry.id}`" :key="`${entry.id}-${index}`" class="changelog-entry">
      <p class="changelog-date"><time :datetime="entry.id">{{ formatChangeDate(entry.id) }}</time><span v-if="newIds.has(entry.id)" class="new-badge">New</span></p>
      <div class="changelog-body">
        <h2><InlineText :tokens="entry.title" @navigate="relay" /></h2>
        <p v-if="entry.summary" class="changelog-summary"><InlineText :tokens="entry.summary" @navigate="relay" /></p>
        <template v-for="(block, j) in entry.details" :key="j">
          <h3 v-if="block.type === 'heading'"><InlineText :tokens="block.inlines" @navigate="relay" /></h3>
          <ul v-else-if="block.type === 'list'" class="changelog-details">
            <li v-for="(item, k) in block.items" :key="k"><InlineText :tokens="item" @navigate="relay" /></li>
          </ul>
          <p v-else><InlineText :tokens="block.inlines" @navigate="relay" /></p>
        </template>
      </div>
    </li>
  </ol>
</template>
