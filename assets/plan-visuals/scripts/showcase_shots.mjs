// Screenshots of the layout states of a visual plan, from the local app.
// Usage: node showcase_shots.mjs <plan_dir> [--base URL] [--before-url PATH] [--only <state,...>]
// Reads blocks.layout of <plan_dir>/plan.json: `before` (state id), `before_url` and states[] {id, url, tags}.
// The before state's URL is --before-url, else `before_url`; `before` is never one of `states`.
// Sizes, themes, base URL and sign in come from the project config (see plan_lib.mjs).
// Writes <plan_dir>/shots/<state>-<size>-<theme>[-tags].png, only when the whole run succeeds
// (shots are taken in shots/.partial and moved at the end; a failed run keeps no new file).
// Exit 2: bad plan, config or arguments. Exit 3: app not running, Playwright or password file missing,
// or sign in failed. Exit 4: a tags state shows no [data-plan-tag]. Exit 5: a state answered 400 or
// more, or landed on the sign in page. The password is read from its file and never printed.
import fs from 'node:fs'
import path from 'node:path'
import { expandHome, loadConfig, loadPlaywright, themeValues } from './plan_lib.mjs'

const args = process.argv.slice(2)
const planDir = args[0]
const opt = name => { const i = args.indexOf(name); return i > 0 ? args[i + 1] : undefined }
const fail = (code, msg) => { console.error(msg); process.exit(code) }
if (!planDir) fail(2, 'usage: showcase_shots.mjs <plan_dir> [--base URL] [--before-url PATH] [--only a,b]')

const cfg = loadConfig()
const base = (opt('--base') || cfg.base_url || '').replace(/\/$/, '')
if (!base) fail(2, 'no base URL: set base_url in the config or pass --base')
if (!Array.isArray(cfg.sizes) || !cfg.sizes.length) fail(2, 'config sizes: must be a non empty list')
const THEMES = themeValues(cfg)
const themeMode = (cfg.themes || {}).mode || 'none'
const only = opt('--only') ? opt('--only').split(',') : null
const COLORS = { new: ['#b7ebc4', '#2e7d32'], changed: ['#ffe7a3', '#b8860b'], same: ['#e3e3e3', '#888'], removed: ['#f7b4b4', '#b33'] }

let plan
try { plan = JSON.parse(fs.readFileSync(path.join(planDir, 'plan.json'), 'utf8')) } catch (e) { fail(2, `plan.json: ${e.message}`) }
const L = (plan.blocks || {}).layout
if (!L) fail(2, 'plan.json has no blocks.layout')
const beforeId = L.before || 'before'
if (!Array.isArray(L.states) || !L.states.length) fail(2, 'blocks.layout.states must be a non empty list')
for (const s of L.states) {
  if (!s.id || !s.url) fail(2, `state ${s.id || '(no id)'}: needs id and url`)
  if (s.id === beforeId) fail(2, `state ${s.id}: the before state is not listed in states, use before_url`)
}
const beforeUrl = opt('--before-url') || L.before_url
if (!beforeUrl) fail(2, `no URL for the before state "${beforeId}": set before_url or pass --before-url`)
const states = [{ id: beforeId, url: beforeUrl, tags: false }, ...L.states]
const unknown = only ? only.filter(id => !states.some(s => s.id === id)) : []
if (unknown.length) fail(2, `--only names unknown states: ${unknown.join(', ')}`)
const todo = only ? states.filter(s => only.includes(s.id)) : states

const { chromium } = loadPlaywright(cfg)
try { await fetch(base + (cfg.home_path || '/'), { redirect: 'manual' }) } catch { fail(3, `app not running on ${base}`) }

const SI = cfg.sign_in || null
let pw
if (SI) {
  try { pw = (fs.readFileSync(expandHome(SI.password_file), 'utf8').match(new RegExp(SI.password_pattern || '(\\S+)')) || [])[1] } catch { fail(3, `password file missing: ${SI.password_file}`) }
  if (!pw) fail(3, `password file has no line matching password_pattern: ${SI.password_file}`)
}
const browser = await chromium.launch({ headless: true })
const ctx = await browser.newContext({ viewport: { width: cfg.sizes[0].width, height: cfg.sizes[0].height } })
const page = await ctx.newPage()
if (SI) {
  try {
    await page.goto(base + SI.path, { waitUntil: 'networkidle' })
    await page.locator(SI.email_selector).first().fill(SI.email)
    await page.locator(SI.password_selector).first().fill(pw)
    await page.locator(SI.submit_selector).first().click()
    await page.waitForURL(u => !u.pathname.startsWith(SI.path), { timeout: 30000 })
  } catch {
    await browser.close(); fail(3, 'sign in failed')
  }
} else {
  await page.goto(base + (cfg.home_path || '/'), { waitUntil: 'networkidle' })
}

function urlFor(s, theme) {
  if (themeMode !== 'query') return base + s.url
  const u = new URL(base + s.url); u.searchParams.set(cfg.themes.param || 'theme', theme); return u.toString()
}

async function drawTags() {
  return page.evaluate(COLORS => {
    const els = [...document.querySelectorAll('[data-plan-tag]')]
    for (const e of els) {
      const [n, kind] = e.getAttribute('data-plan-tag').split(' ')
      const [fill, stroke] = COLORS[kind] || COLORS.changed
      e.style.outline = `2.5px dashed ${stroke}`; e.style.outlineOffset = '3px'
      if (getComputedStyle(e).position === 'static') e.style.position = 'relative'
      const t = document.createElement('div'); t.textContent = n
      t.style.cssText = `position:absolute;top:-13px;right:-8px;background:${fill};color:#111;font:700 12px system-ui;padding:2px 8px;border-radius:10px;z-index:2147483647;box-shadow:0 1px 3px rgba(0,0,0,.35);white-space:nowrap`
      e.appendChild(t)
    }
    return els.length
  }, COLORS)
}

const shotsDir = path.join(planDir, 'shots')
const partial = path.join(shotsDir, '.partial')
fs.rmSync(partial, { recursive: true, force: true }); fs.mkdirSync(partial, { recursive: true })
const abort = async (code, msg) => { await browser.close(); fs.rmSync(partial, { recursive: true, force: true }); fail(code, msg) }
const untagged = new Set()
let count = 0
try {
  for (const theme of THEMES) {
    if (themeMode === 'local_storage') await page.evaluate(([k, v]) => localStorage.setItem(k, v), [cfg.themes.key || 'theme', theme])
    for (const size of cfg.sizes) {
      await page.setViewportSize({ width: size.width, height: size.height })
      for (const s of todo) {
        for (const withTags of s.tags ? [false, true] : [false]) {
          const resp = await page.goto(urlFor(s, theme), { waitUntil: 'networkidle' }); await page.waitForTimeout(600)
          if (resp && resp.status() >= 400) await abort(5, `state ${s.id}: ${s.url} answered ${resp.status()}`)
          if (SI && new URL(page.url()).pathname.startsWith(SI.path)) await abort(5, `state ${s.id}: ${s.url} landed on ${SI.path} (session lost)`)
          if (withTags && (await drawTags()) === 0) untagged.add(s.id)
          const file = `${s.id}-${size.id}-${theme}${withTags ? '-tags' : ''}.png`
          await page.screenshot({ path: path.join(partial, file) }); count++
        }
      }
    }
  }
} catch (e) { await abort(1, `shots failed, no file kept: ${e.message.split('\n')[0]}`) }
if (untagged.size) await abort(4, 'no [data-plan-tag] in: ' + [...untagged].join(', '))
await browser.close()
for (const f of fs.readdirSync(partial)) fs.renameSync(path.join(partial, f), path.join(shotsDir, f))
fs.rmSync(partial, { recursive: true, force: true })
console.log(`shots=${count} dir=${shotsDir}`)
