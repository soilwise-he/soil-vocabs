import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises'
import { createHash } from 'node:crypto'
import { fileURLToPath } from 'node:url'
import { constants, gzipSync } from 'node:zlib'
import { parseChangelog } from '../src/changelog.js'

const source = new URL('../data/SoilVoc.ttl', import.meta.url)
const publicDir = new URL('../public/', import.meta.url)
await mkdir(new URL('data/', publicDir), { recursive: true })
const bytes = await readFile(source)
await copyFile(source, new URL('data/SoilVoc.ttl', publicDir))
// GitHub Pages serves Turtle uncompressed; the viewer reads this identical gzip copy first.
await writeFile(new URL('data/SoilVoc.ttl.gz', publicDir), gzipSync(bytes, { level: constants.Z_BEST_COMPRESSION }))
await copyFile(new URL('../data/close-matches.json', import.meta.url), new URL('data/close-matches.json', publicDir))
await copyFile(new URL('../data/workflow.png', import.meta.url), new URL('workflow.png', publicDir))
await mkdir(new URL('font-licenses/', publicDir), { recursive: true })
for (const file of ['PublicSans-OFL.txt', 'EBGaramond-OFL.txt']) {
  await copyFile(new URL('../assets/fonts/' + file, import.meta.url), new URL('font-licenses/' + file, publicDir))
}
// W3ID's Turtle content negotiation points to the canonical root-level file.
for (const file of ['SoilVoc.ttl', 'SoilVoc_augmented.ttl', 'SoilVoc_concepts.csv', 'CITATION.cff', 'LICENSE']) {
  await copyFile(new URL('../../' + file, import.meta.url), new URL(file, publicDir))
}
// The hand-written changelog drives the "What's new" notice and the Changelog page.
// A malformed entry heading stops the build instead of silently hiding the entry.
const changelog = parseChangelog(await readFile(new URL('../../CHANGELOG.md', import.meta.url), 'utf8'))
await writeFile(new URL('data/changelog.json', publicDir), JSON.stringify(changelog) + '\n')
console.log(`Prepared CHANGELOG.md (${changelog.entries.length} entries, latest ${changelog.entries[0]?.id || 'none'})`)
await writeFile(new URL('data/manifest.json', publicDir), JSON.stringify({
  source: 'viewer/data/SoilVoc.ttl',
  sha256: createHash('sha256').update(bytes).digest('hex'),
  bytes: bytes.length,
}, null, 2) + '\n')
console.log(`Prepared ${fileURLToPath(source)} (${bytes.length.toLocaleString()} bytes)`)
