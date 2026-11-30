// The SoilVoc changelog is CHANGELOG.md at the repository root, written by hand.
// Each entry starts with "## YYYY-MM-DD — Title"; the date identifies the entry and its
// first paragraph is the short summary shown in the "What's new" notice. The build
// parses the file into data/changelog.json; the viewer only reads that JSON.

const ENTRY_HEADING = /^##\s+(\d{4}-\d{2}-\d{2})\s+[—–-]\s+(\S.*?)\s*$/
const DATE = /^\d{4}-\d{2}-\d{2}$/
// All soilwise-he project sites share one browser origin, so the key names this repository.
export const SEEN_KEY = 'soil-vocabs:changelog-seen'

function validDate(id) {
  const date = new Date(`${id}T00:00:00Z`)
  return !Number.isNaN(date.getTime()) && date.toISOString().slice(0, 10) === id
}

// Inline Markdown used in the changelog: links, `code`, **strong** and *emphasis*.
export function parseInline(text) {
  const tokens = []
  let buffer = ''
  const flush = () => { if (buffer) tokens.push({ type: 'text', value: buffer }); buffer = '' }
  for (let i = 0; i < text.length;) {
    const rest = text.slice(i)
    let match
    if (rest[0] === '\\' && /[\\`*_[\]()]/.test(rest[1] || '')) { buffer += rest[1]; i += 2; continue }
    if ((match = /^`([^`]+)`/.exec(rest))) { flush(); tokens.push({ type: 'code', value: match[1] }) }
    else if ((match = /^\[([^\]]+)\]\(([^()\s]+)\)/.exec(rest))) { flush(); tokens.push({ type: 'link', href: match[2], children: parseInline(match[1]) }) }
    else if ((match = /^\*\*(?=\S)([\s\S]*?\S)\*\*/.exec(rest))) { flush(); tokens.push({ type: 'strong', children: parseInline(match[1]) }) }
    else if ((match = /^\*(?=[^\s*])([^*]*?[^\s*])\*/.exec(rest) || /^\*([^\s*])\*/.exec(rest))) { flush(); tokens.push({ type: 'em', children: parseInline(match[1]) }) }
    if (match) { i += match[0].length; continue }
    buffer += rest[0]
    i++
  }
  flush()
  return tokens
}

export function inlineText(tokens) {
  return tokens.map(token => 'value' in token ? token.value : inlineText(token.children)).join('')
}

// Paragraphs, bullet lists and ### headings; anything else is read as paragraph text.
function parseBlocks(lines) {
  const blocks = []
  let block = null
  for (const line of lines) {
    const item = /^\s*[-*+]\s+(.*)$/.exec(line)
    if (!line.trim()) block = null
    else if (/^###\s/.test(line)) { blocks.push({ type: 'heading', text: line.replace(/^###\s+/, '').trim() }); block = null }
    else if (item) {
      if (block?.type !== 'list') blocks.push(block = { type: 'list', items: [] })
      block.items.push(item[1].trim())
    } else if (block?.type === 'list') block.items[block.items.length - 1] += ' ' + line.trim()
    else if (block?.type === 'paragraph') block.text += ' ' + line.trim()
    else blocks.push(block = { type: 'paragraph', text: line.trim() })
  }
  return blocks.map(({ type, text, items }) => type === 'list' ? { type, items: items.map(parseInline) } : { type, inlines: parseInline(text) })
}

export function parseChangelog(markdown) {
  // Comments become blank lines, so error messages keep the file's line numbers.
  const lines = markdown.replace(/^﻿/, '').replace(/\r\n?/g, '\n')
    .replace(/<!--[\s\S]*?-->/g, comment => comment.replace(/[^\n]/g, '')).split('\n')
  let title = 'SoilVoc changelog', current = { lines: [] }
  const intro = current, sections = []
  lines.forEach((line, index) => {
    if (/^#\s/.test(line)) { title = line.replace(/^#\s+/, '').trim(); return }
    if (/^##\s/.test(line)) {
      const match = ENTRY_HEADING.exec(line)
      if (!match || !validDate(match[1])) throw new Error(`CHANGELOG.md line ${index + 1}: expected "## YYYY-MM-DD — Title" with a real date, found "${line.trim()}"`)
      sections.push(current = { id: match[1], title: match[2], lines: [] })
      return
    }
    current.lines.push(line)
  })
  const entries = sections.map(({ id, title, lines }) => {
    const blocks = parseBlocks(lines)
    const summary = blocks[0]?.type === 'paragraph' ? blocks.shift().inlines : null
    return { id, title: parseInline(title), titleText: inlineText(parseInline(title)), summary, details: blocks }
  })
  // Newest first, whatever order the file uses; entries sharing a date keep their order.
  entries.sort((a, b) => b.id.localeCompare(a.id))
  return { title, intro: parseBlocks(intro.lines), entries }
}

// First-time visitors see the latest update; returning visitors see every entry dated
// after the newest one they have seen.
export function unseenEntries(entries, seen) {
  if (!entries.length) return []
  return seen ? entries.filter(entry => entry.id > seen) : entries.slice(0, 1)
}

// Storage can be missing or throw (blocked site data, some private windows); the notice
// then reappears on the next visit.
function browserStorage(storage) {
  return storage === undefined ? globalThis.localStorage : storage
}
export function readSeen(storage) {
  try {
    const value = browserStorage(storage)?.getItem(SEEN_KEY)
    return value && DATE.test(value) ? value : null
  } catch { return null }
}
export function writeSeen(id, storage) {
  try { browserStorage(storage)?.setItem(SEEN_KEY, id); return true } catch { return false }
}

export function formatChangeDate(id) {
  return new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(new Date(`${id}T00:00:00Z`))
}

export async function loadChangelog(url, fetchImpl = fetch) {
  const response = await fetchImpl(url)
  if (!response.ok) throw new Error(`Changelog request failed (${response.status})`)
  const data = await response.json()
  if (!Array.isArray(data?.entries) || !data.entries.every(entry => DATE.test(entry?.id) && Array.isArray(entry.title))) throw new Error('Invalid changelog data')
  return data
}
