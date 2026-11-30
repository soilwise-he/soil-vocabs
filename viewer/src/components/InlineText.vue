<script>
import { h } from 'vue'
import { NS, safeExternalUrl } from '../vocabulary.js'
import { conceptHref, followLink } from '../navigation.js'

// Renders changelog text parsed by parseInline. SoilVoc concept URIs open in the viewer;
// other web links open in a new tab; links with any other scheme stay plain text.
export default {
  name: 'InlineText',
  props: { tokens: { type: Array, required: true } },
  emits: ['navigate'],
  setup(props, { emit }) {
    function render(tokens) {
      return tokens.map(token => {
        if (token.type === 'text') return token.value
        if (token.type === 'code') return h('code', token.value)
        if (token.type === 'em') return h('em', render(token.children))
        if (token.type === 'strong') return h('strong', render(token.children))
        const children = render(token.children || [])
        if (token.href?.startsWith(NS.eusoilvoc)) {
          return h('a', { href: conceptHref(token.href), onClick: event => followLink(event, () => emit('navigate', token.href)) }, children)
        }
        if (safeExternalUrl(token.href)) return h('a', { href: token.href, target: '_blank', rel: 'noopener noreferrer' }, children)
        return children
      })
    }
    return () => render(props.tokens)
  },
}
</script>
