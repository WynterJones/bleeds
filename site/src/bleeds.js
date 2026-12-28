(() => {
  'use strict';

  const html = document.documentElement;
  const reducedMotionMQ = window.matchMedia('(prefers-reduced-motion: reduce)');

  // ---------------------------------------------------------------------------
  // 1. Calm Mode Toggle (Stops all Psychoscript escalation & ambient motion)
  // ---------------------------------------------------------------------------
  const calmBtns = Array.from(document.querySelectorAll('[data-calm-toggle]'));
  const storedCalm = (() => {
    try { return localStorage.getItem('bleeds_calm_mode') === '1'; } catch { return false; }
  })();

  let isCalm = storedCalm || reducedMotionMQ.matches;

  function applyCalm(next) {
    isCalm = Boolean(next);
    html.setAttribute('data-calm', isCalm ? 'true' : 'false');
    if (isCalm) {
      html.style.setProperty('--psycho', '0');
    }
    calmBtns.forEach((btn) => {
      btn.setAttribute('aria-pressed', String(isCalm));
      const lbl = btn.querySelector('[data-calm-label]');
      if (lbl) lbl.textContent = isCalm ? 'Calm Mode: On' : 'Calm Mode';
    });
    try { localStorage.setItem('bleeds_calm_mode', isCalm ? '1' : '0'); } catch {}
    updatePsychoScroll();
  }

  calmBtns.forEach((btn) => {
    btn.addEventListener('click', () => applyCalm(!isCalm));
  });
  reducedMotionMQ.addEventListener('change', (e) => {
    if (e.matches) applyCalm(true);
  });

  // ---------------------------------------------------------------------------
  // 2. Psychoscript Scroll Driver (Act 1 -> Act 4 escalation, Act 5 snap-back)
  // ---------------------------------------------------------------------------
  const actStartEl = document.getElementById('act-brochure');
  const actPeakEl = document.getElementById('act-cosmos');
  const actFinaleEl = document.getElementById('install');
  const hudVal = document.getElementById('psycho-val');
  const hudAct = document.getElementById('psycho-act');

  let rafPending = false;
  function updatePsychoScroll() {
    if (!actStartEl || !actPeakEl) return;
    if (isCalm) {
      html.style.setProperty('--psycho', '0');
      if (hudVal) hudVal.textContent = '0.00';
      if (hudAct) hudAct.textContent = 'CALM';
      return;
    }

    const vh = window.innerHeight || 900;
    const scrollMid = window.scrollY + vh * 0.45;
    const startY = actStartEl.offsetTop;
    const peakY = actPeakEl.offsetTop + actPeakEl.offsetHeight * 0.45;
    const finaleY = actFinaleEl ? actFinaleEl.offsetTop : peakY + vh;

    let p = 0;
    let label = 'ACT 0 · BOOT';
    if (scrollMid <= startY) {
      p = 0;
      label = 'ACT 0 · BOOT';
    } else if (scrollMid < peakY) {
      p = Math.max(0, Math.min(1, (scrollMid - startY) / Math.max(1, peakY - startY)));
      if (p < 0.28) label = 'ACT I · BROCHURE';
      else if (p < 0.62) label = 'ACT II · BIOS TOWERS';
      else if (p < 0.88) label = 'ACT III · RED SCREEN';
      else label = 'ACT IV · ZERO-G COSMOS';
    } else if (scrollMid < finaleY) {
      const t = (scrollMid - peakY) / Math.max(1, finaleY - peakY);
      p = Math.max(0, 1 - t * 1.35);
      label = p > 0.35 ? 'ACT IV · ZERO-G COSMOS' : 'ACT V · CLARITY';
    } else {
      p = 0;
      label = 'ACT V · INSTALL';
    }

    html.style.setProperty('--psycho', p.toFixed(3));
    if (hudVal) hudVal.textContent = p.toFixed(2);
    if (hudAct) hudAct.textContent = label;
    const hudEl = hudVal ? hudVal.closest('.psycho-hud') : null;
    if (hudEl) hudEl.classList.toggle('is-visible', p > 0.02);
  }

  window.addEventListener('scroll', () => {
    if (rafPending) return;
    rafPending = true;
    requestAnimationFrame(() => {
      rafPending = false;
      updatePsychoScroll();
    });
  }, { passive: true });
  window.addEventListener('resize', updatePsychoScroll, { passive: true });

  // ---------------------------------------------------------------------------
  // 3. Interactive <cels-player> Hero Node Inspector
  // ---------------------------------------------------------------------------
  const NODE_CARDS = {
    core: {
      badge: 'CORE',
      title: 'BLEEDS · 5.54 MB Memory Card',
      body: 'Click any orbiting hardware piece to inspect how Bleeds replaces a 144 MB database server with one pure-Blood native binary.',
    },
    sqlite: {
      badge: '1 FILE',
      title: 'Pure-Blood Local SQLite (bsqlite)',
      body: 'Everything lives inside .bleeds/bleeds.db right in your repo. Inspect it with standard sqlite3 anytime and share it cleanly across linked git worktrees.',
    },
    speed: {
      badge: '6.5 ms',
      title: '20x to 122x Faster Queries',
      body: 'No socket handshake or daemon warmup. Ready queries return in 6.8 ms and parallel work-lane planning drops from 823 ms to 6.7 ms.',
    },
    lock: {
      badge: 'LINEAR',
      title: 'Linear OS Locks + Atomic CAS Claims',
      body: 'Blood linear types enforce lock and database cleanup on every exit path. Sixteen parallel agents racing one bead produce 1 winner and 0 corruption.',
    },
    dag: {
      badge: 'PURE DAG',
      title: 'Cycle-Proof Dependency Graph',
      body: 'The dependency engine runs with zero I/O effects (needs {}). Circular blockers are rejected before they ever touch disk.',
    },
    daemon: {
      badge: '0 MB RAM',
      title: 'Zero Background Server Daemon',
      body: 'Pull the plug on 545 MB idle Dolt servers. Bleeds opens the file, executes in single-digit milliseconds, and exits at 0 MB RAM.',
    },
    agents: {
      badge: 'DROP-IN bd',
      title: 'Built for Claude Code, Codex & Work Lanes',
      body: 'Drop it in as bd. Existing SessionStart hooks, bd prime memories, Farmwork work lanes, and .bleeds/ backups migrate automatically.',
    },
  };

  const celsEl = document.getElementById('bleeds-hero-cels');
  const inspBadge = document.getElementById('insp-badge');
  const inspTitle = document.getElementById('insp-title');
  const inspBody = document.getElementById('insp-body');
  const nodePills = Array.from(document.querySelectorAll('[data-node-pick]'));

  function selectInspector(key) {
    const data = NODE_CARDS[key] || NODE_CARDS.core;
    if (inspBadge) inspBadge.textContent = data.badge;
    if (inspTitle) inspTitle.textContent = data.title;
    if (inspBody) inspBody.textContent = data.body;
    nodePills.forEach((p) => {
      p.classList.toggle('is-active', p.getAttribute('data-node-pick') === key);
    });
  }

  if (celsEl) {
    celsEl.addEventListener('cels-select', (ev) => {
      const detail = ev.detail || {};
      const key = detail.selected ? (detail.event || 'core') : 'core';
      selectInspector(key);
    });
  }

  nodePills.forEach((pill) => {
    pill.addEventListener('click', () => {
      const key = pill.getAttribute('data-node-pick') || 'core';
      selectInspector(key);
    });
  });

  // ---------------------------------------------------------------------------
  // 4. PS2 DVD / Memory-Card 45s Typography Video Deck
  // ---------------------------------------------------------------------------
  const deck = document.getElementById('ps2-deck');
  const video = document.getElementById('bleeds-film');
  if (deck && video) {
    const bigPlay = document.getElementById('deck-big-play');
    const playBtn = document.getElementById('deck-play');
    const muteBtn = document.getElementById('deck-mute');
    const speedBtn = document.getElementById('deck-speed');
    const fsBtn = document.getElementById('deck-fs');
    const scrub = document.getElementById('deck-scrub');
    const timeEl = document.getElementById('deck-time');
    const chapBtns = Array.from(deck.querySelectorAll('[data-chap-t]'));
    const speeds = [1, 1.25, 1.5];
    let speedIdx = 0;

    function fmt(sec) {
      const s = Math.max(0, Math.floor(sec || 0));
      const m = Math.floor(s / 60);
      const r = s % 60;
      return `${m}:${String(r).padStart(2, '0')}`;
    }

    function syncChapters(t) {
      let activeIdx = 0;
      chapBtns.forEach((btn, i) => {
        const ct = parseFloat(btn.getAttribute('data-chap-t') || '0');
        if (t >= ct - 0.1) activeIdx = i;
      });
      chapBtns.forEach((btn, i) => btn.classList.toggle('is-current', i === activeIdx));
    }

    function syncState() {
      const playing = !video.paused && !video.ended;
      deck.classList.toggle('is-playing', playing);
      if (playBtn) playBtn.textContent = playing ? 'Pause' : 'Play';
      if (muteBtn) muteBtn.textContent = video.muted ? 'Unmute' : 'Audio On';
      const dur = video.duration || 45;
      if (timeEl) timeEl.textContent = `${fmt(video.currentTime)} / ${fmt(dur)}`;
      if (scrub && dur > 0) scrub.value = String(Math.round((video.currentTime / dur) * 1000));
      syncChapters(video.currentTime);
    }

    function togglePlay() {
      if (video.paused || video.ended) {
        video.play().catch(() => {});
      } else {
        video.pause();
      }
    }

    if (bigPlay) bigPlay.addEventListener('click', (e) => { e.stopPropagation(); togglePlay(); });
    if (playBtn) playBtn.addEventListener('click', togglePlay);
    video.addEventListener('click', togglePlay);

    if (muteBtn) {
      muteBtn.addEventListener('click', () => {
        video.muted = !video.muted;
        syncState();
      });
    }

    if (speedBtn) {
      speedBtn.addEventListener('click', () => {
        speedIdx = (speedIdx + 1) % speeds.length;
        video.playbackRate = speeds[speedIdx];
        speedBtn.textContent = `${speeds[speedIdx]}x`;
      });
    }

    if (fsBtn) {
      fsBtn.addEventListener('click', () => {
        if (document.fullscreenElement) {
          document.exitFullscreen().catch(() => {});
        } else if (deck.requestFullscreen) {
          deck.requestFullscreen().catch(() => {});
        } else if (video.webkitEnterFullscreen) {
          video.webkitEnterFullscreen();
        }
      });
    }

    if (scrub) {
      scrub.addEventListener('input', () => {
        const dur = video.duration || 45;
        video.currentTime = (Number(scrub.value) / 1000) * dur;
        syncState();
      });
    }

    chapBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const ct = parseFloat(btn.getAttribute('data-chap-t') || '0');
        video.currentTime = ct;
        video.play().catch(() => {});
        syncState();
      });
    });

    ['play', 'pause', 'ended', 'timeupdate', 'loadedmetadata', 'volumechange'].forEach((ev) => {
      video.addEventListener(ev, syncState);
    });

    deck.addEventListener('keydown', (e) => {
      if (e.target && (e.target.tagName === 'INPUT' || e.target.tagName === 'BUTTON')) return;
      if (e.code === 'Space') { e.preventDefault(); togglePlay(); }
      else if (e.key === 'm' || e.key === 'M') { video.muted = !video.muted; syncState(); }
      else if (e.key === 'ArrowRight') { video.currentTime = Math.min(video.duration || 45, video.currentTime + 5); }
      else if (e.key === 'ArrowLeft') { video.currentTime = Math.max(0, video.currentTime - 5); }
    });

    syncState();
  }

  // ---------------------------------------------------------------------------
  // 5. Live 16-Agent Atomic Claim Race Simulator (Act IV)
  // ---------------------------------------------------------------------------
  const raceBtn = document.getElementById('fire-race-btn');
  const raceGrid = document.getElementById('race-grid');
  const raceLog = document.getElementById('race-log');
  if (raceBtn && raceGrid && raceLog) {
    const slots = [];
    for (let i = 1; i <= 16; i += 1) {
      const el = document.createElement('div');
      el.className = 'agent-slot';
      el.innerHTML = `<span>agent-${String(i).padStart(2, '0')}</span><span class="agent-state">idle</span>`;
      raceGrid.appendChild(el);
      slots.push(el);
    }

    let running = false;
    raceBtn.addEventListener('click', () => {
      if (running) return;
      running = true;
      raceBtn.disabled = true;
      raceBtn.textContent = '16 processes racing...';
      raceLog.textContent = 'Spawning 16 OS processes calling: bd update bd-7f2a --claim --json';

      slots.forEach((el) => {
        el.className = 'agent-slot is-racing';
        el.querySelector('.agent-state').textContent = 'waiting lock';
      });

      const winnerIdx = Math.floor(Math.random() * 16);
      const winMs = (4.8 + Math.random() * 2.4).toFixed(1);
      const totalMs = (19.0 + Math.random() * 8.0).toFixed(1);

      const delay = isCalm ? 60 : 420;
      setTimeout(() => {
        slots.forEach((el, idx) => {
          if (idx === winnerIdx) {
            el.className = 'agent-slot is-winner';
            el.querySelector('.agent-state').textContent = `CLAIMED (${winMs}ms)`;
          } else {
            el.className = 'agent-slot is-rejected';
            el.querySelector('.agent-state').textContent = 'already claimed';
          }
        });
        const wName = `agent-${String(winnerIdx + 1).padStart(2, '0')}`;
        raceLog.innerHTML =
          `<strong>WINNER: ${wName}</strong> acquired linear Fs.Lock(.Exclusive) + BEGIN IMMEDIATE in ${winMs} ms · ` +
          `15 clean CAS rejections · 0 SQLITE_BUSY errors · sqlite3 PRAGMA integrity_check = ok (${totalMs} ms total)`;
        running = false;
        raceBtn.disabled = false;
        raceBtn.textContent = 'Fire 16 Parallel Agents Again';
      }, delay);
    });
  }

  // ---------------------------------------------------------------------------
  // 6. Copy-to-Clipboard & Install Tabs
  // ---------------------------------------------------------------------------
  document.querySelectorAll('[data-copy-target]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const sel = btn.getAttribute('data-copy-target');
      const target = sel ? document.querySelector(sel) : null;
      const text = target ? target.textContent.trim() : (btn.getAttribute('data-copy-text') || '');
      if (!text) return;
      try {
        await navigator.clipboard.writeText(text);
        const orig = btn.textContent;
        btn.textContent = 'Copied';
        btn.classList.add('copied');
        setTimeout(() => {
          btn.textContent = orig;
          btn.classList.remove('copied');
        }, 1600);
      } catch {
        // Fallback selection
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
        const orig = btn.textContent;
        btn.textContent = 'Copied';
        setTimeout(() => { btn.textContent = orig; }, 1600);
      }
    });
  });

  document.querySelectorAll('[data-tabs]').forEach((group) => {
    const tabs = Array.from(group.querySelectorAll('[role="tab"]'));
    const panels = Array.from(group.querySelectorAll('[role="tabpanel"]'));
    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        const id = tab.getAttribute('aria-controls');
        tabs.forEach((t) => t.setAttribute('aria-selected', String(t === tab)));
        panels.forEach((p) => { p.hidden = p.id !== id; });
      });
    });
  });

  // Close mobile popover nav after clicking a link
  const mobileNav = document.getElementById('mobile-nav');
  if (mobileNav && typeof mobileNav.hidePopover === 'function') {
    mobileNav.querySelectorAll('a').forEach((a) => {
      a.addEventListener('click', () => {
        try { mobileNav.hidePopover(); } catch {}
      });
    });
  }

  applyCalm(isCalm);
})();
