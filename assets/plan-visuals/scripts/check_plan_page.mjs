// Headless check of a rendered plan page.
// Usage: node check_plan_page.mjs <plan.html>
// Prints "sections=<n> mermaid_errors=<n> wide_diagrams=<n>"; exit 1 when a diagram failed, the page
// threw, the page is wider than the window, or a required section is missing (f, req, q always; feat and prod in a feature plan).
// A wide diagram (wider than its box at 1500 px) is listed with its section, not a failure.
import path from 'node:path'
import { loadConfig, loadPlaywright } from './plan_lib.mjs'

const file = process.argv[2]
if (!file) { console.error('usage: check_plan_page.mjs <plan.html>'); process.exit(2) }
const { chromium } = loadPlaywright(loadConfig())

const browser = await chromium.launch({ headless: true })
const page = await browser.newPage({ viewport: { width: 1500, height: 900 } })
const pageErrors = []
page.on('pageerror', e => pageErrors.push(e.message))
await page.goto('file://' + path.resolve(file))
await page.waitForFunction(() => document.body.dataset.mermaidDone === '1', null, { timeout: 60000 })
const r = await page.evaluate(() => {
  const ids = [...document.querySelectorAll('h2.sec[id]')].map(h => h.id)
  const data = JSON.parse(document.getElementById('plan-data').textContent)
  const heads = [...document.querySelectorAll('h2.sec')]
  const wide = [...document.querySelectorAll('.dg')].filter(box => {
    const svg = box.querySelector('svg'), holder = svg && svg.parentElement
    return svg && svg.getBoundingClientRect().width > holder.clientWidth + 1
  }).map(box => {
    const h = heads.filter(x => x.compareDocumentPosition(box) & Node.DOCUMENT_POSITION_FOLLOWING).pop()
    return h ? h.textContent.trim() : '?'
  })
  return { ids, errors: document.querySelectorAll('.mermaid-error').length, kind: data.plan.kind, wide, pageWide: document.documentElement.scrollWidth > window.innerWidth + 1 }
})
await browser.close()

const required = ['f', 'req', 'q'].concat(r.kind === 'feature' ? ['feat', 'prod'] : [])
const missing = required.filter(id => !r.ids.includes(id))
console.log(`sections=${r.ids.length} mermaid_errors=${r.errors} wide_diagrams=${r.wide.length} page_wide=${r.pageWide ? 1 : 0}`)
if (r.wide.length) console.log('wide: ' + r.wide.join(', '))
if (missing.length) console.log('missing sections: ' + missing.join(', '))
if (pageErrors.length) console.log('page errors: ' + pageErrors.join(' | '))
process.exit(r.errors > 0 || missing.length || pageErrors.length || r.pageWide ? 1 : 0)
