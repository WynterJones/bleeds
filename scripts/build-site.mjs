#!/usr/bin/env node
/**
 * Build script for https://bleeds.wynter.ai
 * - Hashes site/src/bleeds.css and site/src/bleeds.js -> site/assets/bleeds-<hash>.{css,js}
 * - Generates all multi-page HTML files with consistent PS2 Obsidian header, WynterHub ecosystem footer,
 *   Plausible analytics, JSON-LD structured data, and zero-drift content hashes.
 */

import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { buildHomePage } from './site-home.mjs';
import { buildSecondaryPages } from './site-pages.mjs';

const ROOT = path.resolve(import.meta.dirname, '..');
const SITE = path.join(ROOT, 'site');
const ASSETS = path.join(SITE, 'assets');

fs.mkdirSync(ASSETS, { recursive: true });
for (const old of fs.readdirSync(ASSETS)) {
  if (old.startsWith('bleeds-')) fs.unlinkSync(path.join(ASSETS, old));
}

function emitHashed(srcPath, ext) {
  const buf = fs.readFileSync(srcPath);
  const hash = crypto.createHash('sha256').update(buf).digest('hex').slice(0, 10);
  const name = `bleeds-${hash}.${ext}`;
  fs.writeFileSync(path.join(ASSETS, name), buf);
  return `/assets/${name}`;
}

const cssHref = emitHashed(path.join(SITE, 'src/bleeds.css'), 'css');
const jsHref = emitHashed(path.join(SITE, 'src/bleeds.js'), 'js');

const NAV_ITEMS = [
  { href: '/', label: 'Overview', key: 'home' },
  { href: '/vs-beads/', label: 'vs Beads', key: 'vs-beads' },
  { href: '/docs/', label: 'Docs & CLI', key: 'docs' },
  { href: '/agents/', label: 'For AI Agents', key: 'agents' },
];

function renderHeader(activeKey) {
  const desktopLinks = NAV_ITEMS.map(
    (it) =>
      `<li><a href="${it.href}"${it.key === activeKey ? ' aria-current="page"' : ''}>${it.label}</a></li>`
  ).join('\n          ');

  const mobileLinks = NAV_ITEMS.map(
    (it) =>
      `<li><a href="${it.href}"${it.key === activeKey ? ' aria-current="page"' : ''}>${it.label}</a></li>`
  ).join('\n        ');

  return `<a class="skip-link" href="#main">Skip to main content</a>
  <header class="site-header">
    <div class="wrap nav-bar">
      <a class="brand-link" href="/" aria-label="Bleeds home">
        <img class="brand-sticker" src="/img/brand/bleeds-logo.webp" alt="BLEEDS" width="720" height="235" decoding="async" />
      </a>
      <nav aria-label="Primary">
        <ul class="nav-links">
          ${desktopLinks}
        </ul>
      </nav>
      <div class="nav-actions">
        <button type="button" class="calm-btn" data-calm-toggle aria-pressed="false" title="Pause scroll effects and ambient motion">
          <span class="calm-dot" aria-hidden="true"></span>
          <span data-calm-label>Calm Mode</span>
        </button>
        <a class="btn btn-primary btn-sm nav-cta-mini" href="/#install">Install</a>
        <button type="button" class="menu-btn" popovertarget="mobile-nav" aria-label="Open menu">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">
            <line x1="3" y1="7" x2="21" y2="7"></line>
            <line x1="3" y1="12" x2="21" y2="12"></line>
            <line x1="3" y1="17" x2="21" y2="17"></line>
          </svg>
        </button>
      </div>
    </div>
    <nav id="mobile-nav" popover aria-label="Mobile navigation">
      <ul class="mobile-nav-list">
        ${mobileLinks}
        <li><a href="/#install">Install Bleeds</a></li>
      </ul>
    </nav>
  </header>`;
}

function renderFooter() {
  return `<script defer src="https://wynter.ai/widgets/ecosystem.js"></script>
  <wynter-ecosystem theme="dark"></wynter-ecosystem>
  <footer class="site-footer">
    <div class="wrap footer-row">
      <a class="footer-brand" href="https://wynter.ai" target="_blank" rel="noopener noreferrer">
        <img src="https://wynter.ai/assets/logo-c846ad1b.png" alt="Wynter.ai" width="76" height="22" loading="lazy" decoding="async" />
        <span>Created by Wynter Jones</span>
      </a>
      <nav class="footer-links" aria-label="Footer">
        <a href="/vs-beads/">vs Beads</a>
        <a href="/docs/">Docs</a>
        <a href="/agents/">For Agents</a>
        <a href="/llms.txt">llms.txt</a>
        <a href="/terms/">Terms</a>
        <a href="/privacy/">Privacy</a>
      </nav>
    </div>
  </footer>`;
}

function renderPage({ title, description, canonical, activeKey, jsonLd, extraHead = '', body }) {
  return `<!doctype html>
<html lang="en" data-calm="false">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>${title}</title>
  <meta name="description" content="${description}" />
  <meta name="theme-color" content="#05070e" />
  <link rel="canonical" href="${canonical}" />
  <link rel="icon" href="/favicon.ico" sizes="32x32" />
  <link rel="icon" type="image/png" href="/favicon.png" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Bleeds" />
  <meta property="og:title" content="${title}" />
  <meta property="og:description" content="${description}" />
  <meta property="og:url" content="${canonical}" />
  <meta property="og:image" content="https://bleeds.wynter.ai/og.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${title}" />
  <meta name="twitter:description" content="${description}" />
  <meta name="twitter:image" content="https://bleeds.wynter.ai/og.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=optional" rel="stylesheet" />
  <link rel="stylesheet" href="${cssHref}" />
  <script defer data-domain="bleeds.wynter.ai,all.wynter.ai" src="https://stats.wynter.ai/js/script.outbound-links.tagged-events.js"></script>
  ${extraHead}
  <script type="application/ld+json">${JSON.stringify(jsonLd)}</script>
</head>
<body>
  ${renderHeader(activeKey)}
  ${body}
  ${renderFooter()}
  <script defer src="${jsHref}"></script>
</body>
</html>
`;
}


const homeHtml = buildHomePage(renderPage);
const { vsBeadsHtml, docsHtml, agentsHtml, termsHtml, privacyHtml, notFoundHtml } = buildSecondaryPages(renderPage);

function writePage(rel, html) {
  const full = path.join(SITE, rel);
  fs.mkdirSync(path.dirname(full), { recursive: true });
  fs.writeFileSync(full, html, 'utf8');
  console.log(`built ${rel} (${(html.length / 1024).toFixed(1)} KB)`);
}

writePage('index.html', homeHtml);
writePage('vs-beads/index.html', vsBeadsHtml);
writePage('docs/index.html', docsHtml);
writePage('agents/index.html', agentsHtml);
writePage('terms/index.html', termsHtml);
writePage('privacy/index.html', privacyHtml);
writePage('404.html', notFoundHtml);
console.log(`assets: ${cssHref} | ${jsHref}`);
