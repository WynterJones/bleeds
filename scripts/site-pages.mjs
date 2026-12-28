export function buildSecondaryPages(renderPage) {
const vsBeadsHtml = renderPage({
  title: 'Bleeds vs Beads (bd) — Benchmarks & Migration Guide',
  description:
    'Side-by-side comparison of Bleeds (pure Blood and SQLite) vs Beads (bd 0.60 and Dolt). Verified 80-issue repo timings, zero daemon RAM, and safe rollback.',
  canonical: 'https://bleeds.wynter.ai/vs-beads/',
  activeKey: 'vs-beads',
  jsonLd: {
    '@context': 'https://schema.org',
    '@type': 'TechArticle',
    headline: 'Bleeds vs Beads (bd): Pure-Blood Local SQLite vs Dolt Server',
    url: 'https://bleeds.wynter.ai/vs-beads/',
    author: { '@type': 'Person', name: 'Wynter Jones', url: 'https://wynter.ai' },
  },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap">
        <h1 class="hero-title">Bleeds vs <span class="crimson">Beads (bd)</span></h1>
        <p class="lead" style="margin-top: 16px;">
          Beads pioneered git-local issue graphs for AI coding agents. Bleeds keeps the exact CLI workflow you already rely on while replacing the 144 MB Go and Dolt server stack with a single 5.54 MB native binary backed by local SQLite.
        </p>
      </div>
    </section>

    <section class="prose-section">
      <div class="wrap">
        <h2 class="section-title">Verified Benchmarks (80-Issue Repo)</h2>
        <p style="color: var(--muted); max-width: 58ch; margin-top: 12px; text-wrap: balance;">
          Every timing below is the median of 7 runs against the same 80-issue repository snapshot on Apple Silicon, reading and writing <code>.bleeds/bleeds.db</code> directly with zero background servers.
        </p>

        <div class="table-shell">
          <table class="cmp-table">
            <thead>
              <tr>
                <th>Operation</th>
                <th>Beads (bd 0.60 + Dolt)</th>
                <th>Bleeds 0.2.0 (Blood + bsqlite)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td data-label="Operation"><code>--version</code></td>
                <td data-label="Beads" class="old">132.9 ms</td>
                <td data-label="Bleeds" class="win">4.0 ms <span>33x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>prime</code></td>
                <td data-label="Beads" class="old">245.0 ms</td>
                <td data-label="Bleeds" class="win">9.4 ms <span>26x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>status --json</code></td>
                <td data-label="Beads" class="old">380.7 ms</td>
                <td data-label="Bleeds" class="win">6.4 ms <span>60x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>ready --limit 25 --json</code></td>
                <td data-label="Beads" class="old">223.9 ms</td>
                <td data-label="Bleeds" class="win">6.8 ms <span>33x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>list --all --flat -n 0 --readonly -q --json</code></td>
                <td data-label="Beads" class="old">259.7 ms</td>
                <td data-label="Bleeds" class="win">8.2 ms <span>32x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>export</code> (stdout NDJSON)</td>
                <td data-label="Beads" class="old">229.6 ms</td>
                <td data-label="Bleeds" class="win">11.1 ms <span>21x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation"><code>export --allow-stale --readonly</code></td>
                <td data-label="Beads" class="old">Fails (unknown flag on 0.60)</td>
                <td data-label="Bleeds" class="win">10.5 ms <span>Fixed</span></td>
              </tr>
              <tr>
                <td data-label="Operation">Ready + work-lane planning</td>
                <td data-label="Beads" class="old">823.3 ms</td>
                <td data-label="Bleeds" class="win">6.7 ms <span>122x faster</span></td>
              </tr>
              <tr>
                <td data-label="Operation">16-process parallel claim race</td>
                <td data-label="Beads" class="old">Requires shared Dolt server</td>
                <td data-label="Bleeds" class="win">1 winner, 15 clean rejects, 0 lock errors</td>
              </tr>
              <tr>
                <td data-label="Operation">Disk footprint</td>
                <td data-label="Beads" class="old">144.2 MB</td>
                <td data-label="Bleeds" class="win">5.54 MB <span>26x smaller</span></td>
              </tr>
              <tr>
                <td data-label="Operation">Idle background RAM</td>
                <td data-label="Beads" class="old">545.8 MB</td>
                <td data-label="Bleeds" class="win">0 MB <span>Zero daemon</span></td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="prose-grid two-col" style="margin-top: 40px;">
          <article class="card">
            <h3>When Bleeds is the right call</h3>
            <p style="margin-top: 10px;">
              Choose Bleeds when your AI agents run locally on one workstation or across local git worktrees and you want instant sub-10 ms queries, zero background Dolt memory usage, zero orphaned server processes, standard SQLite inspection, and native parallel work-lane planning.
            </p>
          </article>
          <article class="card">
            <h3>When to stick with Dolt Beads</h3>
            <p style="margin-top: 10px;">
              Keep upstream Beads if your team depends on Dolt remote SQL push/pull replication across multiple machines, branch-level SQL cell merges, or interactive <code>$EDITOR</code> editing via <code>bd edit</code>. Bleeds focuses squarely on fast, rock-solid local SQLite and JSONL backups.
            </p>
          </article>
        </div>

        <article class="card" style="margin-top: 24px;">
          <h3>Safe Migration &amp; Instant Rollback</h3>
          <p style="margin-top: 8px; color: var(--muted);">
            Bleeds never overwrites Dolt's <code>.bleeds/backup/</code> directory. It stores its own snapshots in gitignored <code>.bleeds/bleeds-backup/</code> and keeps your previous <code>bd</code> binary backed up at <code>~/.local/bin/bd-dolt</code> when installed with <code>--as-bd</code>.
          </p>
          <pre class="code-block" style="margin-top: 14px;"><code># Switch bd to Bleeds safely
curl -fsSL https://bleeds.wynter.ai/install.sh | sh -s -- --as-bd

# Roll back to Dolt bd anytime in one command
ln -sf ~/.local/bin/bd-dolt ~/.local/bin/bd</code></pre>
        </article>
      </div>
    </section>
  </main>`,
});

// =============================================================================
// PAGE 3: /docs/ — Install Guide, CLI Reference & FAQ
// =============================================================================
const docsHtml = renderPage({
  title: 'Bleeds Docs & CLI Reference — Install, SQLite & Worktrees',
  description:
    'Complete Bleeds documentation: one-line install, drop-in bd mode, every CLI command, SQLite interop, linked git worktrees, and frequently asked questions.',
  canonical: 'https://bleeds.wynter.ai/docs/',
  activeKey: 'docs',
  jsonLd: {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: [
      {
        '@type': 'Question',
        name: 'Does Bleeds corrupt or overwrite my existing Beads Dolt files?',
        acceptedAnswer: {
          '@type': 'Answer',
          text: 'No. Bleeds writes to .bleeds/bleeds.db and gitignored .bleeds/bleeds-backup/, leaving existing .bleeds/backup/ and Dolt directories completely untouched.',
        },
      },
      {
        '@type': 'Question',
        name: 'Can I inspect the database with standard sqlite3?',
        acceptedAnswer: {
          '@type': 'Answer',
          text: 'Yes. Bleeds stores issues, deps, labels, comments, memories, and kv in a standard SQLite 3 database file at .bleeds/bleeds.db.',
        },
      },
      {
        '@type': 'Question',
        name: 'How does Bleeds handle linked git worktrees?',
        acceptedAnswer: {
          '@type': 'Answer',
          text: 'Bleeds checks git commondir automatically so linked worktrees share the primary repository .bleeds/bleeds.db without duplicating task state.',
        },
      },
    ],
  },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap">
        <h1 class="hero-title">Install &amp; <span class="crimson">CLI Reference</span></h1>
        <p class="lead" style="margin-top: 16px;">
          Everything you need to install Bleeds, migrate existing repos automatically, and run every task-graph command from the terminal or scripts.
        </p>
      </div>
    </section>

    <section class="prose-section">
      <div class="wrap" style="display: grid; gap: 36px;">
        <article class="card">
          <h2 style="font-size: 2rem;">1. Installation</h2>
          <p style="margin-top: 10px; color: var(--muted); text-wrap: balance;">
            On Apple Silicon macOS, the installer fetches the verified release archive from Bunny CDN and installs to <code>~/.local/bin/bleeds</code>. Add <code>--as-bd</code> to link <code>bd</code> while preserving any existing binary as <code>bd-dolt</code> cleanly.
          </p>
          <pre class="code-block" style="margin-top: 14px;"><code># Install standalone bleeds binary
curl -fsSL https://bleeds.wynter.ai/install.sh | sh

# Or install as drop-in bd replacement
curl -fsSL https://bleeds.wynter.ai/install.sh | sh -s -- --as-bd

# Build from source (Linux x86-64/arm64 or macOS with Blood installed)
git clone https://github.com/WynterJones/bleeds.git && cd bleeds
blood build -o ./bleeds && install -m 755 ./bleeds ~/.local/bin/bleeds</code></pre>
        </article>

        <article class="card">
          <h2 style="font-size: 2rem;">2. Command Reference</h2>
          <p style="margin-top: 8px; color: var(--muted);">
            Global flags work before or after the subcommand: <code>--json</code>, <code>--readonly</code>, <code>-q</code>/<code>--quiet</code>, <code>--db PATH</code>, <code>--actor NAME</code>. Environment variables <code>BLEEDS_DB</code>, <code>BEADS_DB</code>, <code>BEADS_DIR</code>, and <code>BD_ACTOR</code> are all respected.
          </p>
          <div style="overflow-x: auto; margin-top: 16px;">
            <table class="cmd-table">
              <thead>
                <tr>
                  <th>Command</th>
                  <th>What it does</th>
                </tr>
              </thead>
              <tbody>
                <tr><td><code>bleeds init [--prefix P]</code></td><td>Initialize <code>.bleeds/bleeds.db</code> (or atomically import existing legacy JSONL if present).</td></tr>
                <tr><td><code>bleeds create "Title" [-p1] [-tbug] [--parent ID] [--deps blocks:ID] [--lane L --paths "a/**"] [--body-file -]</code></td><td>Create an issue with priority (<code>0-4</code> or <code>P0-P4</code>), type, work-lane globs, labels, dependencies, or piped description. Aliases: <code>q</code> (quiet ID-only) and <code>new</code>.</td></tr>
                <tr><td><code>bleeds ready [--lanes] [-n N] [-l a,b] [-u] [--parent ID] [--json]</code></td><td>List unblocked, non-deferred open tasks sorted by priority, with optional parallel work-lane overlap analysis.</td></tr>
                <tr><td><code>bleeds list [--all] [-s open,in_progress] [-t T] [-l a,b] [-n0] [-r]</code></td><td>Filter issues across status, type, labels (all required), assignee, parent descendants, title, or description.</td></tr>
                <tr><td><code>bleeds show &lt;id...&gt; [--json]</code></td><td>Show full issue details, labels, dependencies, dependents, and comments.</td></tr>
                <tr><td><code>bleeds update &lt;id...&gt; [--claim] [-s S] [-p P] [--defer +2d] [--append-notes TXT]</code></td><td>Atomically claim (CAS with exclusive OS lock) or update fields, deferrals, parent, and labels.</td></tr>
                <tr><td><code>bleeds close &lt;id...&gt; [-r "Reason"]</code> / <code>reopen &lt;id...&gt;</code></td><td>Close or reopen one or more issues.</td></tr>
                <tr><td><code>bleeds delete &lt;id...&gt; [--force]</code></td><td>Safe preview by default (refuses if dependents exist). Pass <code>--force</code> with exact IDs to delete and clear surviving child parent links.</td></tr>
                <tr><td><code>bleeds dep add|remove|list|tree ...</code></td><td>Manage dependencies with cycle detection on <code>blocks</code> and direction filtering (<code>down</code>, <code>up</code>, <code>both</code>).</td></tr>
                <tr><td><code>bleeds graph [id] [--all] [--json]</code></td><td>Inspect outgoing dependencies and child subtrees for an issue or the entire repository.</td></tr>
                <tr><td><code>bleeds stale [--days N] [--status S] [-n N]</code></td><td>Find open issues not updated within N days.</td></tr>
                <tr><td><code>bleeds remember "fact" --key slug</code> / <code>memories</code> / <code>recall</code> / <code>forget</code></td><td>Store persistent repo memories injected automatically during <code>bleeds prime</code>.</td></tr>
                <tr><td><code>bleeds export [-o FILE]</code> / <code>backup [status|restore DIR]</code> / <code>import PATH</code></td><td>Lossless NDJSON export, isolated <code>.bleeds/bleeds-backup/</code> snapshots, and strict transactional JSONL import.</td></tr>
                <tr><td><code>bleeds prime</code> / <code>doctor</code> / <code>where</code> / <code>types</code> / <code>kv</code></td><td>Session context injection, DAG integrity check, DB path lookup, type catalog, and project key-value store.</td></tr>
              </tbody>
            </table>
          </div>
        </article>

        <div>
          <h2 style="font-size: 2rem; margin-bottom: 16px;">3. Frequently Asked Questions</h2>
          <div class="faq-list">
            <details class="faq-item" open>
              <summary>Does Bleeds touch or overwrite my existing Beads Dolt data?</summary>
              <p>No. Bleeds reads legacy <code>.bleeds/backup/</code> once to build <code>.bleeds/bleeds.db</code> via an atomic temp file and rename. Its own backups write only to gitignored <code>.bleeds/bleeds-backup/</code>, leaving Dolt files untouched.</p>
            </details>
            <details class="faq-item">
              <summary>Can I run sqlite3 directly on .bleeds/bleeds.db?</summary>
              <p>Yes. It is a plain SQLite 3 database with tables <code>meta</code>, <code>issues</code>, <code>deps</code>, <code>labels</code>, <code>comments</code>, <code>memories</code>, and <code>kv</code>. Run <code>sqlite3 .bleeds/bleeds.db "SELECT id, status, title FROM issues;"</code> anytime.</p>
            </details>
            <details class="faq-item">
              <summary>What happens if 16 agents run commands at the exact same millisecond?</summary>
              <p>Every write takes a linear exclusive OS lock (<code>std.sys.Fs.Lock</code>) plus SQLite <code>BEGIN IMMEDIATE</code>. Concurrent creates serialize cleanly (16/16 succeed) and concurrent <code>--claim</code> races guarantee exactly 1 winner with 15 clean <code>already claimed</code> rejections.</p>
            </details>
            <details class="faq-item">
              <summary>How does --readonly behave on read-only directories?</summary>
              <p>With <code>--readonly</code>, Bleeds opens SQLite read-only without creating a lock file or auto-creating a database, and refuses every mutation including pre-commit backup hooks.</p>
            </details>
          </div>
        </div>
      </div>
    </section>
  </main>`,
});

// =============================================================================
// PAGE 4: /agents/ — Copyable Docs & Hooks for AI Coding Agents
// =============================================================================
const agentsHtml = renderPage({
  title: 'Bleeds for AI Agents — AGENTS.md, Hooks & Work Lanes',
  description:
    'Setup guide for Claude Code, Codex, and multi-agent fleets. Copyable AGENTS.md prompt, SessionStart hooks, parallel Work Lanes protocol, and llms.txt.',
  canonical: 'https://bleeds.wynter.ai/agents/',
  activeKey: 'agents',
  jsonLd: {
    '@context': 'https://schema.org',
    '@type': 'TechArticle',
    headline: 'Using Bleeds with AI Coding Agents (Claude Code, Codex, AGENTS.md)',
    url: 'https://bleeds.wynter.ai/agents/',
    author: { '@type': 'Person', name: 'Wynter Jones', url: 'https://wynter.ai' },
  },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap">
        <h1 class="hero-title">Docs for <span class="crimson">AI Agents</span></h1>
        <p class="lead" style="margin-top: 16px;">
          Paste these blocks straight into <code>AGENTS.md</code>, <code>CLAUDE.md</code>, or your Claude Code settings so every session starts with live task memory and zero duplicate agent work.
        </p>
        <p style="margin-top: 14px;">
          Machine-readable summary for LLM fetchers: <a href="/llms.txt"><code>https://bleeds.wynter.ai/llms.txt</code></a>
        </p>
      </div>
    </section>

    <section class="prose-section">
      <div class="wrap" style="display: grid; gap: 28px;">
        <article class="card">
          <div class="code-block-head">
            <span>1. Paste into AGENTS.md or CLAUDE.md</span>
            <button type="button" class="copy-btn" data-copy-target="#agents-md-snippet">Copy Snippet</button>
          </div>
          <pre class="code-block"><code id="agents-md-snippet">## Task Memory (Bleeds / bd)
- Always check ready work before starting: \`bd ready --lanes --json\`
- Claim a task atomically before editing files: \`bd update &lt;id&gt; --claim --actor "$AGENT_NAME"\`
- If claim fails with "already claimed", pick another ready task in a non-overlapping lane.
- Record file ownership on new tasks so parallel agents avoid merge conflicts:
  \`bd create "Task title" -p1 -tfeature --lane api --paths "src/api/**"\`
- Close finished work with concrete verification notes:
  \`bd close &lt;id&gt; --reason "Tests and live check passed"\`
- Save lasting project conventions across compactions:
  \`bd remember "Always run just test before deploy" --key test-rule\`</code></pre>
        </article>

        <article class="card">
          <div class="code-block-head">
            <span>2. Claude Code SessionStart &amp; PreCompact Hook (~/.claude/settings.json)</span>
            <button type="button" class="copy-btn" data-copy-target="#claude-hook-snippet">Copy JSON</button>
          </div>
          <pre class="code-block"><code id="claude-hook-snippet">{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "",
        "hooks": [{ "type": "command", "command": "bd prime" }]
      }
    ],
    "PreCompact": [
      {
        "matcher": "",
        "hooks": [{ "type": "command", "command": "bd prime" }]
      }
    ]
  }
}</code></pre>
          <p style="margin-top: 12px; color: var(--muted);">
            <code>bd prime</code> exits silently with status 0 in folders without a <code>.bleeds/</code> directory, and injects live counts, ready work, lane recommendations, and project memories in ~9.4 ms wherever a repo uses Bleeds.
          </p>
        </article>

        <article class="card">
          <div class="code-block-head">
            <span>3. Parallel Multi-Agent Work Lanes Protocol</span>
            <button type="button" class="copy-btn" data-copy-target="#lanes-snippet">Copy Commands</button>
          </div>
          <pre class="code-block"><code id="lanes-snippet"># Create two independent lanes in the same repo
bd create "Build checkout API" -p1 --lane api --paths "server/checkout/**"
bd create "Polish checkout UI" -p1 --lane ui  --paths "web/checkout/**"

# Ask Bleeds which tasks are safe to run in parallel right now
bd ready --lanes --json</code></pre>
          <p style="margin-top: 12px; color: var(--muted);">
            When two ready tasks touch overlapping globs (for example <code>src/**</code> and <code>src/auth/login.ts</code>), Bleeds flags the exact overlap pair in <code>lanes.overlaps</code> so your coordinator sequences them cleanly instead of creating merge conflicts.
          </p>
        </article>
      </div>
    </section>
  </main>`,
});

// =============================================================================
// PAGES 5, 6, 7: /terms/, /privacy/, /404.html
// =============================================================================
const termsHtml = renderPage({
  title: 'Terms of Use — Bleeds',
  description: 'Terms of use for Bleeds CLI and bleeds.wynter.ai.',
  canonical: 'https://bleeds.wynter.ai/terms/',
  activeKey: 'terms',
  jsonLd: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Terms of Use — Bleeds', url: 'https://bleeds.wynter.ai/terms/' },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap">
        <h1 class="hero-title">Terms of Use</h1>
      </div>
    </section>
    <section class="prose-section">
      <div class="wrap" style="max-width: 760px;">
        <article class="card" style="display: grid; gap: 14px;">
          <p>Bleeds is provided free and as-is by Wynter Jones for local developer and AI agent task management.</p>
          <p>The software runs locally on your machine against your local files. Always maintain standard git commits and backups for critical project data.</p>
          <p>No warranty of any kind, express or implied, is provided. By installing or running Bleeds, you agree that you are solely responsible for how you use it in your repositories and automation pipelines.</p>
        </article>
      </div>
    </section>
  </main>`,
});

const privacyHtml = renderPage({
  title: 'Privacy Policy — Bleeds',
  description: 'Privacy policy for Bleeds CLI and bleeds.wynter.ai.',
  canonical: 'https://bleeds.wynter.ai/privacy/',
  activeKey: 'privacy',
  jsonLd: { '@context': 'https://schema.org', '@type': 'WebPage', name: 'Privacy Policy — Bleeds', url: 'https://bleeds.wynter.ai/privacy/' },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap">
        <h1 class="hero-title">Privacy Policy</h1>
      </div>
    </section>
    <section class="prose-section">
      <div class="wrap" style="max-width: 760px;">
        <article class="card" style="display: grid; gap: 14px;">
          <p><strong>The Bleeds CLI sends zero telemetry.</strong> It makes no network calls, reads no remote APIs, and stores all task data strictly in local files inside your repository.</p>
          <p><strong>Website analytics:</strong> This website uses privacy-friendly, cookieless Plausible Analytics hosted on <code>stats.wynter.ai</code> to measure aggregate page views without tracking personal data or setting cookies.</p>
          <p>Questions? Contact Wynter Jones via <a href="https://wynter.ai">wynter.ai</a>.</p>
        </article>
      </div>
    </section>
  </main>`,
});

const notFoundHtml = renderPage({
  title: '404 — Memory Card Slot Empty · Bleeds',
  description: 'Page not found on bleeds.wynter.ai.',
  canonical: 'https://bleeds.wynter.ai/404.html',
  activeKey: 'none',
  jsonLd: { '@context': 'https://schema.org', '@type': 'WebPage', name: '404 — Bleeds' },
  body: `<main id="main">
    <section class="sub-hero">
      <div class="wrap centered-head">
        <h1 class="hero-title">No save data in <span class="crimson">this slot.</span></h1>
        <p class="lead">The route you requested does not exist on bleeds.wynter.ai.</p>
        <p style="margin-top: 24px;"><a class="btn btn-primary" href="/">Return to Overview</a></p>
      </div>
    </section>
  </main>`,
});

  return { vsBeadsHtml, docsHtml, agentsHtml, termsHtml, privacyHtml, notFoundHtml };
}
