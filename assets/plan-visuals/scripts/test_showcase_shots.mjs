// Test of showcase_shots.mjs against a stub app (no real app, no real password).
// Run: node test_showcase_shots.mjs  (exit 0 when every case passes).
// Playwright is found as the scripts find it: playwright_from of ../assets/plan-config.json, the current
// project, PLAN_TOOLS_DIR; PLAN_TEST_PLAYWRIGHT_FROM (a package.json path) overrides the config.
import http from 'node:http'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import { spawn } from 'node:child_process'

const HERE = path.dirname(new URL(import.meta.url).pathname)
const page = body => `<!doctype html><html><body>${body}</body></html>`
const seenThemes = new Set()
const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x')
  if (u.searchParams.get('theme')) seenThemes.add(u.searchParams.get('theme'))
  if (u.pathname === '/sign-in' && req.method === 'POST') { res.writeHead(303, { location: '/home' }); return res.end() }
  if (u.pathname === '/sign-in') { res.writeHead(200, { 'content-type': 'text/html' }); return res.end(page('<form method="post"><input type="email" name="email"><input type="password" name="password"><button type="submit">Go</button></form>')) }
  if (u.pathname === '/missing') { res.writeHead(404, { 'content-type': 'text/html' }); return res.end(page('404')) }
  if (u.pathname === '/logout') { res.writeHead(303, { location: '/sign-in' }); return res.end() }
  res.writeHead(200, { 'content-type': 'text/html' }); res.end(page(u.pathname === '/tagged' ? '<div data-plan-tag="1 new">x</div>' : 'ok'))
})
await new Promise(r => server.listen(0, '127.0.0.1', r))
const base = `http://127.0.0.1:${server.address().port}`

const work = fs.mkdtempSync(path.join(os.tmpdir(), 'shots-test-'))
fs.writeFileSync(path.join(work, 'password.txt'), 'Password: fake-test-only\n')
const SIZES = [
  { id: 'desk', label: 'Desktop', width: 1280, height: 860 },
  { id: 'm390', label: 'Phone 390', width: 390, height: 844 },
  { id: 'm375', label: 'Phone 375', width: 375, height: 667 },
]
const SIGN_IN = {
  path: '/sign-in', email_selector: 'input[type=email]', password_selector: 'input[type=password]',
  submit_selector: 'button[type=submit]', email: 'demo@example.test',
  password_file: path.join(work, 'password.txt'), password_pattern: 'Password:\\s*(\\S+)',
}
// Playwright paths: PLAN_TEST_PLAYWRIGHT_FROM, else the playwright_from of the project config beside the scripts.
let projectFrom = []
try { projectFrom = JSON.parse(fs.readFileSync(path.join(HERE, '..', 'assets', 'plan-config.json'), 'utf8')).playwright_from || [] } catch { /* no project config */ }
const playwrightFrom = process.env.PLAN_TEST_PLAYWRIGHT_FROM ? [process.env.PLAN_TEST_PLAYWRIGHT_FROM] : projectFrom

async function run(layout, { extra = [], config = {} } = {}) {
  const cfg = { base_url: base, sizes: SIZES, themes: { mode: 'local_storage', key: 'theme', values: ['light', 'dark'] }, sign_in: SIGN_IN, playwright_from: playwrightFrom, ...config }
  const cfgFile = path.join(work, `cfg-${Math.random().toString(36).slice(2)}.json`)
  fs.writeFileSync(cfgFile, JSON.stringify(cfg))
  const dir = fs.mkdtempSync(path.join(work, 'plan-'))
  fs.writeFileSync(path.join(dir, 'plan.json'), JSON.stringify({ blocks: { layout } }))
  const child = spawn(process.execPath, [path.join(HERE, 'showcase_shots.mjs'), dir, ...extra], { env: { ...process.env, PLAN_CONFIG: cfgFile } })
  let err = ''
  child.stderr.on('data', d => { err += d })
  const code = await new Promise(r => child.on('close', r))
  const shots = path.join(dir, 'shots')
  const files = fs.existsSync(shots) ? fs.readdirSync(shots).filter(f => f.endsWith('.png')) : []
  return { code, err, files }
}

const one = (url, more = {}) => ({ before: 'before', before_url: '/ok', states: [{ id: 'after', label: 'x', url, ...more }] })
const cases = [
  ['a 404 state is refused and no shots are kept', () => run(one('/missing')),
    r => r.code === 5 && /after.*404/.test(r.err) && r.files.length === 0],
  ['a state that lands on the sign in page is refused', () => run(one('/logout')),
    r => r.code === 5 && /sign-in/.test(r.err) && r.files.length === 0],
  ['a state without url is refused before any shot', () => run({ before: 'before', before_url: '/ok', states: [{ id: 'after', label: 'x' }] }),
    r => r.code === 2 && r.files.length === 0],
  ['an unknown --only id is refused', () => run(one('/ok'), { extra: ['--only', 'nope'] }),
    r => r.code === 2],
  ['a tags state without tags keeps no shots', () => run(one('/ok', { tags: true })),
    r => r.code === 4 && r.files.length === 0],
  ['a missing password file stops before any shot', () => run(one('/ok'), { config: { sign_in: { ...SIGN_IN, password_file: path.join(work, 'none.txt') } } }),
    r => r.code === 3 && /password file missing/.test(r.err) && r.files.length === 0],
  ['a good run with sign in writes every shot', () => run(one('/tagged', { tags: true })),
    r => r.code === 0 && r.files.length === 18 && r.files.includes('after-m375-dark-tags.png')],
  ['without sign in and without themes it writes one theme', () => run(one('/tagged', { tags: true }), { config: { sign_in: null, themes: { mode: 'none' } } }),
    r => r.code === 0 && r.files.length === 9 && r.files.includes('after-desk-default-tags.png')],
  ['query theme mode passes the theme in the URL', () => run(one('/ok'), { config: { sign_in: null, themes: { mode: 'query', param: 'theme', values: ['light', 'night'] } } }),
    r => r.code === 0 && r.files.includes('after-desk-night.png') && seenThemes.has('night')],
]
let failed = 0
for (const [name, act, ok] of cases) {
  const r = await act()
  const pass = ok(r)
  if (!pass) failed++
  console.log(`${pass ? 'PASS' : 'FAIL'} ${name}${pass ? '' : ` (exit ${r.code}, ${r.files.length} files, ${r.err.trim().split('\n').pop()})`}`)
}
server.close()
fs.rmSync(work, { recursive: true, force: true })
process.exit(failed ? 1 : 0)
