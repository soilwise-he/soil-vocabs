<script setup>
import { X } from '@lucide/vue'
import InlineText from './InlineText.vue'
import { formatChangeDate } from '../changelog.js'
import { followLink } from '../navigation.js'

// A slim notice above the page content; it never blocks the page.
defineProps({
  entry: { type: Object, required: true },
  count: { type: Number, default: 1 },
  href: { type: String, required: true },
})
const emit = defineEmits(['open', 'dismiss', 'navigate'])
</script>

<template>
  <aside class="whats-new" aria-label="What's new in SoilVoc">
    <div class="whats-new-body">
      <p class="whats-new-title">
        <span class="whats-new-badge">What's new</span>
        <time :datetime="entry.id">{{ formatChangeDate(entry.id) }}</time>:
        <InlineText :tokens="entry.title" @navigate="emit('navigate', $event)" />
      </p>
      <p v-if="entry.summary" class="whats-new-summary"><InlineText :tokens="entry.summary" @navigate="emit('navigate', $event)" /></p>
    </div>
    <div class="whats-new-actions">
      <a class="whats-new-link" :href="href" @click="followLink($event, () => emit('open'))">{{ count > 1 ? `See all ${count} updates` : 'See details' }}</a>
      <button type="button" class="whats-new-dismiss" @click="emit('dismiss')"><X :size="16" aria-hidden="true" />Dismiss</button>
    </div>
  </aside>
</template>
