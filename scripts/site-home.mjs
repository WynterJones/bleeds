export function buildHomePage(renderPage) {
  return renderPage({
  title: 'Bleeds — 5.5 MB Local SQLite Task Graph for AI Coding Agents',
  description:
    'Give Claude Code, Codex, and parallel agents a 6.5 ms local SQLite task graph inside your repo. Pure-Blood drop-in replacement for Beads (bd), zero daemon.',
  canonical: 'https://bleeds.wynter.ai/',
  activeKey: 'home',
  extraHead: `<script defer src="/cels/cels-player.js"></script>`,
  jsonLd: {
    '@context': 'https://schema.org',
    '@type': 'SoftwareApplication',
    name: 'Bleeds',
    applicationCategory: 'DeveloperApplication',
    operatingSystem: 'macOS, Linux',
    softwareVersion: '0.2.0',
    url: 'https://bleeds.wynter.ai/',
    description:
      'A 5.5 MB pure-Blood local SQLite task tracker CLI for AI coding agents. Drop-in replacement for Beads (bd) with zero background server daemon.',
    author: { '@type': 'Person', name: 'Wynter Jones', url: 'https://wynter.ai' },
    offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
  },
  body: `<main id="main">
    <!-- salesfunnels:hero/saas-trial-hero-3 (heavily restyled to PS2 Obsidian Hardware Noir) -->
    <section class="hero" aria-labelledby="hero-h1">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <h1 id="hero-h1" class="hero-title">
            Give your AI agents <span class="crimson">a memory card.</span>
          </h1>
          <p class="lead">
            Your AI coding agents forget the plan every time a context window resets. Bleeds keeps every task, blocker, and parallel work lane in one local SQLite file inside your repo, with zero background server eating RAM.
          </p>

          <div class="install-bar" role="region" aria-label="Quick install command">
            <code id="hero-cmd">curl -fsSL https://bleeds.wynter.ai/install.sh | sh</code>
            <button type="button" class="copy-btn" data-copy-target="#hero-cmd">Copy</button>
          </div>

          <div class="hero-cta-row">
            <a class="btn btn-primary" href="#install">Install in 10 Seconds</a>
            <a class="btn btn-ghost" href="#film">Watch 45s Film</a>
            <a class="btn btn-ghost" href="/agents/">Copy Agent Prompt</a>
          </div>

          <div class="hero-proof-strip" aria-label="Verified benchmark highlights">
            <span><strong>5.54 MB</strong> binary</span>
            <span><strong>0 MB</strong> daemon RAM</span>
            <span><strong>6.5 ms</strong> ready queries</span>
            <span><strong>122x</strong> faster lane planning</span>
          </div>
        </div>

        <div class="cels-stage-shell">
          <div class="cels-frame">
            <cels-player id="bleeds-hero-cels" src="/cels/bleeds-hero.cels.json" wasm="/cels/cels-runtime.wasm" autoplay>
              <img
                src="/img/hero-poster.webp"
                srcset="/img/hero-poster-720.webp 720w, /img/hero-poster.webp 1280w"
                sizes="(max-width: 979px) 94vw, 560px"
                alt="Interactive Bleeds PlayStation 2 memory card surrounded by six clickable hardware features: local SQLite, 6.5 ms speed, linear locks, pure DAG, zero daemon, and drop-in agents"
                width="1280"
                height="960"
                fetchpriority="high"
                decoding="async"
              />
            </cels-player>
          </div>

          <div class="cels-inspector" aria-live="polite">
            <span id="insp-badge" class="cels-inspector-badge">CORE</span>
            <div>
              <h3 id="insp-title">BLEEDS · 5.54 MB Memory Card</h3>
              <p id="insp-body">Click any orbiting hardware piece above to inspect how Bleeds replaces a 144 MB database server with one pure-Blood native binary.</p>
            </div>
          </div>

          <div class="cels-node-pills" role="group" aria-label="Inspect hardware modules">
            <button type="button" class="node-pill is-active" data-node-pick="core">Core</button>
            <button type="button" class="node-pill" data-node-pick="sqlite">1-File SQLite</button>
            <button type="button" class="node-pill" data-node-pick="speed">6.5 ms Speed</button>
            <button type="button" class="node-pill" data-node-pick="lock">Linear Locks</button>
            <button type="button" class="node-pill" data-node-pick="dag">Pure DAG</button>
            <button type="button" class="node-pill" data-node-pick="daemon">0 MB Daemon</button>
            <button type="button" class="node-pill" data-node-pick="agents">Drop-In bd</button>
          </div>
        </div>
      </div>
    </section>

    <!-- 45-Second Kinetic Typography Film inside PS2 Memory-Card / DVD Deck -->
    <section id="film" class="film-section" aria-labelledby="film-h2">
      <div class="wrap">
        <div class="centered-head">
          <h2 id="film-h2" class="section-title">The whole story in 45 seconds.</h2>
          <p class="lead">
            Rendered directly from Bloodlang motion scenes with custom obsidian glass sound design. Press play or jump straight to any chapter.
          </p>
        </div>

        <div id="ps2-deck" class="ps2-deck" tabindex="0" aria-label="Bleeds 45-second video player">
          <div class="ps2-deck-top">
            <div class="ps2-deck-leds">
              <span class="led led-blue" aria-hidden="true"></span>
              <span class="led led-red" aria-hidden="true"></span>
              <span>BLEEDS-020 · MEMORY CARD DECK · 1280x720 30FPS</span>
            </div>
            <span>AUDIO: PS2 OBSIDIAN GLASS MIX</span>
          </div>

          <div class="video-viewport">
            <video
              id="bleeds-film"
              preload="none"
              playsinline
              width="1280"
              height="720"
              poster="/img/video-poster.webp"
            >
              <source src="https://dl.wynter.ai/bleeds/bleeds-45s.mp4" type="video/mp4" />
              Your browser does not support HTML5 video. <a href="https://dl.wynter.ai/bleeds/bleeds-45s.mp4">Download the 45-second video directly.</a>
            </video>
            <button id="deck-big-play" type="button" class="video-big-play" aria-label="Play 45-second video">
              <svg width="30" height="30" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                <polygon points="6,4 20,12 6,20"></polygon>
              </svg>
            </button>
          </div>

          <div class="deck-controls">
            <div class="deck-scrub-wrap">
              <label class="sr-only" for="deck-scrub">Video timeline</label>
              <input id="deck-scrub" class="deck-scrub" type="range" min="0" max="1000" value="0" />
            </div>
            <div class="deck-bar">
              <div class="deck-btn-group">
                <button id="deck-play" type="button" class="deck-btn">Play</button>
                <button id="deck-mute" type="button" class="deck-btn">Audio On</button>
                <button id="deck-speed" type="button" class="deck-btn">1x</button>
                <span id="deck-time" class="deck-time">0:00 / 0:45</span>
              </div>
              <div class="deck-btn-group">
                <button id="deck-fs" type="button" class="deck-btn">Fullscreen</button>
              </div>
            </div>
            <div class="chapter-rail" role="group" aria-label="Jump to video chapter">
              <button type="button" class="chap-btn is-current" data-chap-t="0">01 · Amnesia</button>
              <button type="button" class="chap-btn" data-chap-t="6.5">02 · 144 MB Tax</button>
              <button type="button" class="chap-btn" data-chap-t="13.0">03 · Enter Bleeds</button>
              <button type="button" class="chap-btn" data-chap-t="20.5">04 · 122x Speed</button>
              <button type="button" class="chap-btn" data-chap-t="27.5">05 · 16-Agent Race</button>
              <button type="button" class="chap-btn" data-chap-t="34.5">06 · Drop-In bd</button>
              <button type="button" class="chap-btn" data-chap-t="40.0">07 · Install</button>
            </div>
          </div>
        </div>

        <details class="transcript-box">
          <summary>Read full 45-second text transcript</summary>
          <ol>
            <li><strong>0:00 — Context Amnesia:</strong> Your AI agent just forgot the whole plan. Context compacted, chat TODOs gone. Chat history is not a database.</li>
            <li><strong>0:06 — The Old Stack Tax:</strong> 144 MB Go plus Dolt binary stack on disk, plus a 545 MB background Dolt daemon in RAM, taking 823 ms just to plan parallel work lanes.</li>
            <li><strong>0:13 — Enter Bleeds:</strong> A local SQLite memory card for AI coding agents written in pure Blood. 5.5 MB single native binary, 0 MB daemon RAM, 1 file inside .bleeds/.</li>
            <li><strong>0:20 — Speed That Feels Like Hardware:</strong> 80-issue repo benchmark (median of 7 runs): status drops from 381 ms to 6.4 ms (60x faster), ready drops from 224 ms to 6.8 ms (33x faster), ready plus work lanes drops from 823 ms to 6.7 ms (122x faster).</li>
            <li><strong>0:27 — 16 Parallel Agents, 1 Bead:</strong> Linear OS file locks plus BEGIN IMMEDIATE compare-and-swap. 1 winner, 15 clean rejects, 0 lock errors, 0 corruption.</li>
            <li><strong>0:34 — Keep Every bd Command:</strong> Works with Claude Code hooks, Codex, AGENTS.md, linked git worktrees, and auto-migrates existing .bleeds/ JSONL backups cleanly.</li>
            <li><strong>0:40 — One-Line Install:</strong> Run curl -fsSL https://bleeds.wynter.ai/install.sh | sh. Pure Blood, local SQLite, drop-in bd, zero daemon.</li>
          </ol>
        </details>
      </div>
    </section>

    <!-- =======================================================================
         PSYCHOSCRIPT 5-ACT SCROLL NARRATIVE
         Starts like a calm 2001 Sony hardware brochure -> bends into PS2 BIOS
         towers -> Red Screen of Death -> Zero-Gravity Cosmos -> snaps crisp.
         ======================================================================= -->

    <!-- ACT I: Normal Hardware Brochure (Beginner-Friendly Plain English) -->
    <section id="act-brochure" class="act act-brochure" aria-labelledby="act1-h2">
      <div class="wrap">
        <div class="split-2">
          <div>
            <h2 id="act1-h2" class="section-title">Never used an agent task tracker before?</h2>
            <p class="lead" style="margin-top: 16px;">
              Think of Bleeds like a PlayStation 2 memory card for Claude Code, Codex, and every AI coding agent you run. Instead of dumping TODO lists into chat history that vanishes on the next compaction, your agents read and write structured tasks, blockers, and file lanes in one local file inside your repo.
            </p>
            <p style="margin-top: 14px; color: var(--muted);">
              Start a fresh session, run <code>bd prime</code>, and the agent knows immediately what is ready, what is blocked by another task, and which files a second agent is already editing.
            </p>
          </div>
          <figure class="art-plate" style="margin: 0;">
            <img src="/img/acts/act1-brochure.webp" alt="Obsidian PlayStation 2 memory cartridge with glowing ruby task cubes resting on dark brushed aluminum" width="1536" height="864" loading="lazy" decoding="async" />
          </figure>
        </div>

        <div class="card-grid-3">
          <article class="card">
            <span class="step-num">01 / CREATE THE GRAPH</span>
            <h3>Tasks know their blockers</h3>
            <p>Link tasks with <code>bd create "Ship OAuth" --deps blocks:bd-12</code>. Circular dependencies are rejected mathematically before anything touches disk.</p>
          </article>
          <article class="card">
            <span class="step-num">02 / ASK WHAT IS READY</span>
            <h3>Agents pull unblocked work</h3>
            <p><code>bd ready --lanes --json</code> returns only tasks whose blockers are closed, grouped into non-overlapping file paths so parallel agents stay out of each other's way.</p>
          </article>
          <article class="card">
            <span class="step-num">03 / SURVIVE COMPACTION</span>
            <h3>Zero amnesia across restarts</h3>
            <p>Save lasting repo facts with <code>bd remember</code>. When Claude Code starts a fresh session or compacts context, <code>bd prime</code> injects the live graph automatically.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ACT II: PS2 BIOS Crystal Towers Awakening -->
    <section id="act-towers" class="act act-towers" aria-labelledby="act2-h2">
      <div class="act-backdrop" aria-hidden="true">
        <img src="/img/acts/act2-towers.webp" alt="" width="1536" height="864" loading="lazy" decoding="async" />
      </div>
      <div class="ps2-tower-field" aria-hidden="true">
        <div class="ps2-tower t1"></div>
        <div class="ps2-tower t2"></div>
        <div class="ps2-tower t3"></div>
        <div class="ps2-tower t4"></div>
      </div>
      <div class="wrap">
        <div class="centered-head">
          <h2 id="act2-h2" class="section-title">Every repo is its own crystal tower.</h2>
          <p class="lead">
            Remember watching save-game towers rise out of the PlayStation 2 startup mist? Bleeds keeps each repository's entire task graph self-contained in <code>.bleeds/bleeds.db</code>, shared cleanly across linked git worktrees with zero shared server lockups.
          </p>
        </div>

        <div class="card-grid-3">
          <article class="card">
            <span class="step-num">WORKTREES</span>
            <h3>Shared main-repo database</h3>
            <p>Spin up five <code>git worktree</code> folders for parallel agents. Bleeds walks <code>git commondir</code> automatically so every worktree shares one atomic SQLite file.</p>
          </article>
          <article class="card">
            <span class="step-num">WORK LANES</span>
            <h3>Built-in overlap detection</h3>
            <p>Tag tasks with <code>--lane ui --paths "site/**"</code>. Bleeds detects glob overlaps in pure code so two agents never collide on the same module.</p>
          </article>
          <article class="card">
            <span class="step-num">AUTO-MIGRATION</span>
            <h3>Instant upgrade from Beads</h3>
            <p>Open any existing <code>.bleeds/</code> repo. Bleeds atomically imports legacy JSONL backups via temp-DB build and rename on the first command, keeping your original backup untouched.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ACT III: PS2 Red Screen of Death (Shattering the 144 MB Monolith) -->
    <section id="act-rsod" class="act act-rsod" aria-labelledby="act3-h2">
      <div class="act-backdrop" aria-hidden="true">
        <img src="/img/acts/act3-rsod.webp" alt="" width="1536" height="864" loading="lazy" decoding="async" />
      </div>
      <div class="rsod-scanlines" aria-hidden="true"></div>
      <div class="wrap">
        <div class="centered-head">
          <h2 id="act3-h2" class="section-title">Why run a 545 MB database server to track 80 tasks?</h2>
          <p class="lead">
            Already using Beads (<code>bd</code>)? Keep every command, every Claude hook, and every existing repo. Drop Bleeds in as <code>bd</code>, shut down the Dolt server for good, and feel local hardware speed again.
          </p>
        </div>

        <div class="stat-pair">
          <div class="stat-card">
            <div class="stat-big crimson">26x smaller</div>
            <p class="stat-label">5.54 MB native Bleeds binary vs 144.2 MB Go <code>bd</code> plus Dolt stack on disk.</p>
          </div>
          <div class="stat-card">
            <div class="stat-big cyan">0 MB RAM</div>
            <p class="stat-label">Zero background server daemon vs 545 MB idle <code>dolt sql-server</code> memory footprint.</p>
          </div>
          <div class="stat-card">
            <div class="stat-big">122x faster</div>
            <p class="stat-label">Parallel ready plus work-lane planning drops from 823.3 ms to 6.7 ms on an 80-issue repo.</p>
          </div>
        </div>

        <div class="table-shell">
          <table class="cmp-table">
            <thead>
              <tr>
                <th>Benchmark (80-Issue Repo, Median of 7 Runs)</th>
                <th>Beads (bd 0.60 + Dolt)</th>
                <th>Bleeds (Pure Blood + bsqlite)</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td data-label="Benchmark"><code>status --json</code></td>
                <td data-label="Beads (Dolt)" class="old">380.7 ms</td>
                <td data-label="Bleeds" class="win">6.4 ms <span>60x faster</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark"><code>ready --limit 25 --json</code></td>
                <td data-label="Beads (Dolt)" class="old">223.9 ms</td>
                <td data-label="Bleeds" class="win">6.8 ms <span>33x faster</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark"><code>list --all --flat -n 0 --readonly --json</code></td>
                <td data-label="Beads (Dolt)" class="old">259.7 ms</td>
                <td data-label="Bleeds" class="win">8.2 ms <span>32x faster</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark"><code>prime</code> (Claude SessionStart hook)</td>
                <td data-label="Beads (Dolt)" class="old">245.0 ms</td>
                <td data-label="Bleeds" class="win">9.4 ms <span>26x faster</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark">Ready + work-lane planning</td>
                <td data-label="Beads (Dolt)" class="old">823.3 ms (3 commands)</td>
                <td data-label="Bleeds" class="win">6.7 ms <span>122x faster</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark">Install size on disk</td>
                <td data-label="Beads (Dolt)" class="old">144.2 MB</td>
                <td data-label="Bleeds" class="win">5.54 MB <span>26x smaller</span></td>
              </tr>
              <tr>
                <td data-label="Benchmark">Background daemon RAM</td>
                <td data-label="Beads (Dolt)" class="old">545.8 MB</td>
                <td data-label="Bleeds" class="win">0 MB <span>No server</span></td>
              </tr>
            </tbody>
          </table>
        </div>

        <p style="margin-top: 20px; text-align: center;">
          <a class="btn btn-ghost" href="/vs-beads/">Read the full Beads vs Bleeds technical breakdown &rarr;</a>
        </p>
      </div>
    </section>

    <!-- ACT IV: Full Psychoscript Zero-Gravity Cosmos + Live 16-Agent Race Simulator -->
    <section id="act-cosmos" class="act act-cosmos" aria-labelledby="act4-h2">
      <div class="act-backdrop" aria-hidden="true">
        <img src="/img/acts/act4-cosmos.webp" alt="" width="1536" height="864" loading="lazy" decoding="async" />
      </div>
      <div class="wrap">
        <div class="centered-head">
          <h2 id="act4-h2" class="section-title psycho-echo">Sixteen agents enter. One claims the crystal.</h2>
          <p class="lead">
            Written in Bloodlang, every file lock and SQLite handle is a compile-time linear type. The compiler refuses to build if any error path leaks a lock or forgets to close the database. Click below to fire a live 16-process claim race.
          </p>
        </div>

        <div class="race-console cosmos-drift" aria-labelledby="race-heading">
          <div class="race-top">
            <div>
              <h3 id="race-heading" style="font-size: 1.55rem; color: #fff;">Live 16-Agent Claim Race Simulator</h3>
              <p style="margin: 4px 0 0; color: var(--muted); font-size: 0.92rem;">
                Target bead: <code>bd-7f2a</code> · Lock: <code>std.sys.Fs.Lock(.Exclusive)</code> + <code>BEGIN IMMEDIATE</code>
              </p>
            </div>
            <button id="fire-race-btn" type="button" class="btn btn-primary">Fire 16 Parallel Agents</button>
          </div>
          <div id="race-grid" class="race-grid" aria-live="polite"></div>
          <div id="race-log" class="race-log">Press "Fire 16 Parallel Agents" to simulate 16 concurrent OS processes racing <code>bd update bd-7f2a --claim --json</code>.</div>
        </div>

        <div class="card-grid-3">
          <article class="card cosmos-drift-alt">
            <span class="step-num">LINEAR TYPES</span>
            <h3>Locks cannot leak</h3>
            <p><code>std.sys.Fs.Lock</code> and <code>bsqlite.Database</code> are linear structs. Blood enforces exact LIFO teardown on every return and error path.</p>
          </article>
          <article class="card cosmos-drift">
            <span class="step-num">ZERO EFFECTS</span>
            <h3>Pure graph proofs</h3>
            <p>Cycle detection, ready sets, and lane overlap analysis declare <code>needs {}</code> and are fuzz-tested across 400 randomized DAG graphs.</p>
          </article>
          <article class="card cosmos-drift-alt">
            <span class="step-num">READONLY SAFE</span>
            <h3>Works on read-only mounts</h3>
            <p>Pass <code>--readonly</code> to query SQLite directly with zero lock-file creation, zero database auto-creation, and strict write blocking.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- ACT V: Snap Back to Crystal Clarity — Direct-Response Install Deck -->
    <section id="install" class="act act-finale" aria-labelledby="act5-h2">
      <div class="wrap">
        <div class="centered-head">
          <h2 id="act5-h2" class="section-title">Install Bleeds in ten seconds.</h2>
          <p class="lead">
            Verified native macOS Apple Silicon binary via Bunny CDN, or build from source on Linux and macOS with Blood. Roll back anytime.
          </p>
        </div>

        <div class="install-deck" data-tabs>
          <div class="tab-row" role="tablist" aria-label="Install methods">
            <button type="button" class="tab-btn" role="tab" aria-selected="true" aria-controls="tab-mac">macOS (Apple Silicon)</button>
            <button type="button" class="tab-btn" role="tab" aria-selected="false" aria-controls="tab-bd">Drop-In as bd (--as-bd)</button>
            <button type="button" class="tab-btn" role="tab" aria-selected="false" aria-controls="tab-src">Linux &amp; Source (Blood)</button>
          </div>

          <div id="tab-mac" class="tab-panel" role="tabpanel">
            <div class="code-block-head">
              <span>Installs verified native binary to ~/.local/bin/bleeds</span>
              <button type="button" class="copy-btn" data-copy-target="#cmd-mac">Copy</button>
            </div>
            <pre class="code-block"><code id="cmd-mac">curl -fsSL https://bleeds.wynter.ai/install.sh | sh
bleeds init --prefix app
bleeds create "Wire auth flow" -p1 -tfeature --lane auth --paths "src/auth/**"
bleeds ready --lanes</code></pre>
          </div>

          <div id="tab-bd" class="tab-panel" role="tabpanel" hidden>
            <div class="code-block-head">
              <span>Links ~/.local/bin/bd to bleeds (backs up existing bd to ~/.local/bin/bd-dolt)</span>
              <button type="button" class="copy-btn" data-copy-target="#cmd-bd">Copy</button>
            </div>
            <pre class="code-block"><code id="cmd-bd">curl -fsSL https://bleeds.wynter.ai/install.sh | sh -s -- --as-bd
bd --version
bd prime</code></pre>
          </div>

          <div id="tab-src" class="tab-panel" role="tabpanel" hidden>
            <div class="code-block-head">
              <span>Build pure-Blood native binary anywhere Blood 0.0.22+ runs</span>
              <button type="button" class="copy-btn" data-copy-target="#cmd-src">Copy</button>
            </div>
            <pre class="code-block"><code id="cmd-src">git clone https://github.com/WynterJones/bleeds.git
cd bleeds
blood build -o ./bleeds
install -m 755 ./bleeds ~/.local/bin/bleeds</code></pre>
          </div>
        </div>

        <div class="card-grid-3">
          <article class="card">
            <h3>Comparing with Beads?</h3>
            <p>See exact benchmark runs, honest Dolt vs SQLite trade-offs, and one-command rollback steps.</p>
            <p style="margin-top: 14px;"><a href="/vs-beads/">Open Bleeds vs Beads &rarr;</a></p>
          </article>
          <article class="card">
            <h3>Full CLI Reference</h3>
            <p>Every flag, filter, JSON schema, SQLite table, worktree rule, and frequently asked question.</p>
            <p style="margin-top: 14px;"><a href="/docs/">Read Docs &amp; CLI &rarr;</a></p>
          </article>
          <article class="card">
            <h3>Setting up AI Agents?</h3>
            <p>Copy ready-made <code>AGENTS.md</code> blocks, Claude Code hooks, and parallel work-lane templates.</p>
            <p style="margin-top: 14px;"><a href="/agents/">Open Docs for Agents &rarr;</a></p>
          </article>
        </div>
      </div>
    </section>

    <aside class="psycho-hud" aria-hidden="true">
      <span id="psycho-act">ACT 0 · BOOT</span>
      <span class="psycho-meter"><span class="psycho-meter-fill"></span></span>
      <span id="psycho-val">0.00</span>
    </aside>
  </main>`,
});
}
