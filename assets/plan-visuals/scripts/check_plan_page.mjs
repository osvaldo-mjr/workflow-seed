// Headless check of a rendered plan page, at a desktop window and at a phone.
// Usage: node check_plan_page.mjs <plan.html>
// First line: "sections=<n> mermaid_errors=<n> wide_diagrams=<n> library_fallbacks=<n>
// arrows_behind_boxes=<n> page_wide=<0|1> phone_page_wide=<0|1>". Then, only when not empty:
//   wide: <sheet title> (<scroll width> > <holder width>), ...   a diagram wider than its sheet
//                        can show at 1500 px (it scrolls inside the sheet);
//   fallback: <names>    diagrams the page could not draw itself and handed to the Mermaid library;
//   behind: <from> > <to> behind <card>, ...   module map arrows that run behind a card that is
//                        not one of their two ends;
//   missing sections: <ids>   of the required q, f, req (and feat, prod in a feature plan);
//   page wide: <elements>   at 1500 px or at the phone ("phone: "), up to five elements that end
//                        past the window, as tag.class and the first words of their text;
//   page errors: <messages>   exceptions the page threw.
// Exit 0 ok; 1 a diagram failed, a required section is missing, the page threw, never finished
// drawing, or is wider than the window (1500 px or the 390 px phone); 2 bad usage or config;
// 3 no Playwright. Wide diagrams, fallbacks and arrows behind boxes are reported, not failures.
import fs from 'node:fs'
import path from 'node:path'
import { pathToFileURL } from 'node:url'
import { loadConfig, loadPlaywright } from './plan_lib.mjs'

const file = process.argv[2]
if (!file) { console.error('usage: check_plan_page.mjs <plan.html>'); process.exit(2) }
if (!fs.existsSync(file)) { console.error(`not found: ${file}`); process.exit(2) }
const { chromium } = loadPlaywright(loadConfig())

// Runs inside the page once it has drawn everything.
function inspect() {
  const nameOf = sheet => {
    const h = sheet && sheet.querySelector('.stamp h3')
    return h ? h.textContent.trim() : '?'
  }
  const wide = [...document.querySelectorAll('.draw')].filter(d => d.scrollWidth > d.clientWidth + 1)
    .map(d => `${nameOf(d.closest('.sheet'))} (${d.scrollWidth} > ${d.clientWidth})`)
  // 60 points along each wire of the module map, each tested against every card, 2 px inset.
  const behind = []
  document.querySelectorAll('.tiers').forEach(box => {
    const o = box.getBoundingClientRect()
    const cards = Object.entries(box.cardOf || {}).map(([id, el]) => {
      const r = el.getBoundingClientRect()
      return { id, l: r.left - o.left + 2, r: r.right - o.left - 2, t: r.top - o.top + 2, b: r.bottom - o.top - 2 }
    })
    box.querySelectorAll('svg.wires path[data-from]').forEach(p => {
      const len = p.getTotalLength(), hit = new Set()
      for (let i = 0; i <= 60; i++) {
        const q = p.getPointAtLength((len * i) / 60)
        cards.forEach(c => {
          if (c.id !== p.dataset.from && c.id !== p.dataset.to && q.x > c.l && q.x < c.r && q.y > c.t && q.y < c.b) hit.add(c.id)
        })
      }
      hit.forEach(id => behind.push(`${p.dataset.from} > ${p.dataset.to} behind ${id}`))
    })
  })
  const fb = document.body.dataset.fallbacks || ''
  return {
    ids: [...document.querySelectorAll('section[id]')].map(s => s.id),
    kind: JSON.parse(document.getElementById('plan-data').textContent).plan.kind,
    errors: document.querySelectorAll('.mermaid-error').length,
    wide, behind, fallbacks: fb ? fb.split('|') : [],
    pageWide: document.documentElement.scrollWidth > window.innerWidth + 1,
    // Elements that end past the window and are not inside a box that scrolls on its own.
    past: [...document.querySelectorAll('body *')].filter(e => {
      if (e.getBoundingClientRect().right <= window.innerWidth + 1) return false
      for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) {
        if (/auto|scroll|hidden/.test(getComputedStyle(p).overflowX)) return false
      }
      return true
    }).slice(-5).map(e => `${e.tagName.toLowerCase()}${e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''} "${(e.textContent || '').trim().slice(0, 40)}"`),
  }
}

const browser = await chromium.launch({ headless: true })
const pageErrors = []
let desktop, phone, unfinished = false
try {
  for (const size of [{ width: 1500, height: 900 }, { width: 390, height: 844 }]) {
    const page = await browser.newPage({ viewport: size })
    page.on('pageerror', e => pageErrors.push(e.message))
    await page.goto(pathToFileURL(path.resolve(file)).href)
    try {
      await page.waitForFunction(() => document.body.dataset.mermaidDone === '1', null, { timeout: 60000 })
    } catch { unfinished = true; break }
    const r = await page.evaluate(inspect)
    if (size.width === 1500) desktop = r; else phone = r
    await page.close()
  }
} finally { await browser.close() }
if (unfinished) { console.error('The page did not finish drawing within 60 s'); process.exit(1) }

const r = desktop
const required = ['q', 'f', 'req'].concat(r.kind === 'feature' ? ['feat', 'prod'] : [])
const missing = required.filter(id => !r.ids.includes(id))
const errors = [...new Set(pageErrors)]
console.log(`sections=${r.ids.length} mermaid_errors=${r.errors} wide_diagrams=${r.wide.length} ` +
  `library_fallbacks=${r.fallbacks.length} arrows_behind_boxes=${r.behind.length} ` +
  `page_wide=${r.pageWide ? 1 : 0} phone_page_wide=${phone.pageWide ? 1 : 0}`)
if (r.wide.length) console.log('wide: ' + r.wide.join(', '))
if (r.fallbacks.length) console.log('fallback: ' + r.fallbacks.join(', '))
if (r.behind.length) console.log('behind: ' + r.behind.join(', '))
if (r.pageWide) console.log('page wide: ' + r.past.join(', '))
if (phone.pageWide) console.log('page wide: phone: ' + phone.past.join(', '))
if (missing.length) console.log('missing sections: ' + missing.join(', '))
if (errors.length) console.log('page errors: ' + errors.join(' | '))
process.exit(r.errors > 0 || phone.errors > 0 || missing.length || errors.length || r.pageWide || phone.pageWide ? 1 : 0)
