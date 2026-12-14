// Shared by the plan scripts: the project config and Playwright.
import { createRequire } from 'node:module'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'

const HERE = path.dirname(new URL(import.meta.url).pathname)

export function expandHome(p) { return p && p.startsWith('~/') ? path.join(os.homedir(), p.slice(2)) : p }

// PLAN_CONFIG, else ../assets/plan-config.json. Exit 2 when it is missing or unreadable.
export function loadConfig() {
  const file = process.env.PLAN_CONFIG || path.join(HERE, '..', 'assets', 'plan-config.json')
  try { return JSON.parse(fs.readFileSync(file, 'utf8')) } catch (e) {
    console.error(`config ${file}: ${e.message.split('\n')[0]} (copy plan-config.example.json to plan-config.json)`)
    process.exit(2)
  }
}

export function themeValues(cfg) {
  const t = cfg.themes || { mode: 'none' }
  return t.mode === 'none' ? ['default'] : t.values
}

// Playwright from, in order: the config's playwright_from package.json paths, the current
// folder's project, then PLAN_TOOLS_DIR (a folder with its own node_modules). Exit 3 when absent.
export function loadPlaywright(cfg) {
  const from = [...(cfg.playwright_from || []).map(expandHome), path.join(process.cwd(), 'package.json')]
  if (process.env.PLAN_TOOLS_DIR) from.push(path.join(expandHome(process.env.PLAN_TOOLS_DIR), 'package.json'))
  for (const p of from) {
    for (const name of ['@playwright/test', 'playwright']) {
      try { return createRequire(p)(name) } catch { /* next */ }
    }
  }
  console.error('Playwright not found: list a package.json that has it in playwright_from, or set PLAN_TOOLS_DIR')
  process.exit(3)
}
