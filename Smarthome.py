DASHBOARD_HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Surya'sHome — Smart Dashboard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
/* ══════════════════════════════════════════════════
   DESIGN TOKENS
══════════════════════════════════════════════════ */
:root {
  --bg:          #0a0c13;
  --surface:     #111520;
  --surface2:    #171d2e;
  --border:      rgba(99,120,255,.14);
  --border-glow: rgba(99,120,255,.35);
  --accent:      #6378ff;
  --accent2:     #a78bfa;
  --accent3:     #34d399;
  --text:        #e4e8f5;
  --text-muted:  #6b7a9e;
  --text-dim:    #3d4a6b;
  --danger:      #f87171;
  --warn:        #fbbf24;
  --success:     #34d399;
  --r-sm:        10px;
  --r-md:        16px;
  --r-lg:        22px;
  --r-xl:        30px;
  --shadow:      0 4px 24px rgba(0,0,0,.5);
  --glow:        0 0 24px rgba(99,120,255,.18);
  --font-main:   'Space Grotesk', system-ui, sans-serif;
  --font-mono:   'JetBrains Mono', monospace;
}

/* ══════════════════════════════════════════════════
   RESET & BASE
══════════════════════════════════════════════════ */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { font-size: 15px; scroll-behavior: smooth; }
body {
  font-family: var(--font-main);
  background: var(--bg);
  color: var(--text);
  min-height: 100vh;
  overflow-x: hidden;
  line-height: 1.5;
}
a { color: inherit; text-decoration: none; }
button { font-family: inherit; cursor: pointer; border: none; outline: none; }
input, select, textarea { font-family: inherit; color: inherit; border: none; outline: none; background: none; }

/* ══════════════════════════════════════════════════
   SCROLLBAR
══════════════════════════════════════════════════ */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--surface); }
::-webkit-scrollbar-thumb { background: var(--border-glow); border-radius: 3px; }

/* ══════════════════════════════════════════════════
   AMBIENT GRID BACKGROUND
══════════════════════════════════════════════════ */
body::before {
  content: '';
  position: fixed; inset: 0; z-index: -1;
  background:
    linear-gradient(rgba(99,120,255,.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(99,120,255,.04) 1px, transparent 1px);
  background-size: 40px 40px;
  pointer-events: none;
}
body::after {
  content: '';
  position: fixed; inset: 0; z-index: -1;
  background: radial-gradient(ellipse 80% 60% at 60% -10%, rgba(99,120,255,.12) 0%, transparent 60%),
              radial-gradient(ellipse 50% 40% at 10% 100%, rgba(167,139,250,.08) 0%, transparent 60%);
  pointer-events: none;
}

/* ══════════════════════════════════════════════════
   LAYOUT
══════════════════════════════════════════════════ */
.app { display: flex; height: 100vh; }

/* ── SIDEBAR ── */
.sidebar {
  width: 240px; flex-shrink: 0;
  background: var(--surface);
  border-right: 1px solid var(--border);
  display: flex; flex-direction: column;
  padding: 0;
  position: sticky; top: 0; height: 100vh;
  overflow-y: auto;
}
.sidebar-logo {
  padding: 28px 24px 20px;
  border-bottom: 1px solid var(--border);
}
.logo-mark {
  display: flex; align-items: center; gap: 10px;
}
.logo-icon {
  width: 36px; height: 36px;
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 18px;
  box-shadow: 0 0 16px rgba(99,120,255,.4);
}
.logo-text { font-size: 1.2rem; font-weight: 700; letter-spacing: -.5px; }
.logo-text span { color: var(--accent); }
.logo-sub { font-size: .7rem; color: var(--text-muted); font-weight: 400; margin-top: 2px; letter-spacing: .5px; text-transform: uppercase; }

.sidebar-nav { padding: 16px 12px; flex: 1; }
.nav-section-label {
  font-size: .65rem; font-weight: 600; letter-spacing: 1.2px;
  text-transform: uppercase; color: var(--text-dim);
  padding: 12px 12px 6px;
}
.nav-item {
  display: flex; align-items: center; gap: 10px;
  padding: 10px 12px; border-radius: var(--r-sm);
  font-size: .88rem; font-weight: 500; color: var(--text-muted);
  cursor: pointer; transition: all .18s;
  margin-bottom: 2px;
}
.nav-item:hover { background: rgba(99,120,255,.1); color: var(--text); }
.nav-item.active { background: rgba(99,120,255,.18); color: var(--accent); }
.nav-item .nav-icon { font-size: 1.1rem; width: 22px; text-align: center; }
.nav-badge {
  margin-left: auto; background: var(--accent); color: #fff;
  font-size: .65rem; font-weight: 700; padding: 2px 6px; border-radius: 20px;
}

.sidebar-footer {
  padding: 16px; border-top: 1px solid var(--border);
}
.mqtt-status {
  display: flex; align-items: center; gap: 8px;
  font-size: .78rem; color: var(--text-muted);
}
.dot {
  width: 8px; height: 8px; border-radius: 50%;
  background: var(--success);
  box-shadow: 0 0 8px var(--success);
  animation: pulse 2s infinite;
}
.dot.off { background: var(--danger); box-shadow: 0 0 8px var(--danger); animation: none; }
@keyframes pulse {
  0%, 100% { opacity: 1; } 50% { opacity: .5; }
}

/* ── MAIN ── */
.main {
  flex: 1; overflow-y: auto;
  display: flex; flex-direction: column;
}
.topbar {
  position: sticky; top: 0; z-index: 100;
  background: rgba(10,12,19,.85);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
  padding: 14px 28px;
  display: flex; align-items: center; gap: 16px;
}
.topbar-title { font-size: 1.05rem; font-weight: 600; }
.topbar-sub { font-size: .8rem; color: var(--text-muted); margin-top: 1px; }
.topbar-actions { margin-left: auto; display: flex; gap: 10px; align-items: center; }
.clock {
  font-family: var(--font-mono); font-size: .85rem;
  color: var(--accent); background: rgba(99,120,255,.1);
  padding: 5px 12px; border-radius: 8px;
  border: 1px solid rgba(99,120,255,.2);
}
.btn {
  padding: 8px 16px; border-radius: var(--r-sm);
  font-size: .83rem; font-weight: 600;
  transition: all .18s;
}
.btn-primary {
  background: linear-gradient(135deg, var(--accent), var(--accent2));
  color: #fff;
  box-shadow: 0 2px 12px rgba(99,120,255,.4);
}
.btn-primary:hover { transform: translateY(-1px); box-shadow: 0 4px 20px rgba(99,120,255,.5); }
.btn-ghost {
  background: var(--surface2); color: var(--text-muted);
  border: 1px solid var(--border);
}
.btn-ghost:hover { color: var(--text); border-color: var(--border-glow); }

.page-content { padding: 28px; flex: 1; }

/* ══════════════════════════════════════════════════
   PAGE SECTIONS (tabs)
══════════════════════════════════════════════════ */
.page { display: none; }
.page.active { display: block; animation: fadeIn .25s; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }

/* ══════════════════════════════════════════════════
   STAT CARDS
══════════════════════════════════════════════════ */
.stat-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px,1fr)); gap: 16px; margin-bottom: 28px; }
.stat-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 20px;
  position: relative; overflow: hidden;
  transition: border-color .2s, box-shadow .2s;
}
.stat-card:hover { border-color: var(--border-glow); box-shadow: var(--glow); }
.stat-card::before {
  content: ''; position: absolute;
  inset: 0; opacity: 0;
  background: linear-gradient(135deg, var(--accent), transparent);
  transition: opacity .2s;
}
.stat-card:hover::before { opacity: .05; }
.stat-icon { font-size: 1.8rem; margin-bottom: 10px; }
.stat-value { font-size: 2rem; font-weight: 700; line-height: 1; }
.stat-label { font-size: .78rem; color: var(--text-muted); margin-top: 6px; font-weight: 500; letter-spacing: .3px; }
.stat-delta { font-size: .75rem; margin-top: 4px; }
.stat-delta.up { color: var(--success); }
.stat-delta.down { color: var(--danger); }

/* ══════════════════════════════════════════════════
   DEVICE GRID
══════════════════════════════════════════════════ */
.section-header {
  display: flex; align-items: center; gap: 12px;
  margin-bottom: 18px;
}
.section-title { font-size: 1rem; font-weight: 700; }
.section-count {
  font-size: .75rem; background: var(--surface2); color: var(--text-muted);
  padding: 2px 8px; border-radius: 20px; border: 1px solid var(--border);
}
.filter-bar {
  display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; align-items: center;
}
.filter-input {
  flex: 1; min-width: 200px; max-width: 300px;
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-sm); padding: 8px 14px;
  font-size: .85rem; color: var(--text);
  transition: border-color .18s;
}
.filter-input:focus { border-color: var(--border-glow); }
.filter-input::placeholder { color: var(--text-dim); }
.filter-pill {
  padding: 7px 14px; border-radius: 20px;
  font-size: .8rem; font-weight: 500;
  background: var(--surface2); color: var(--text-muted);
  border: 1px solid var(--border);
  cursor: pointer; transition: all .18s;
}
.filter-pill:hover, .filter-pill.active {
  background: rgba(99,120,255,.15); color: var(--accent);
  border-color: rgba(99,120,255,.35);
}

.device-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 16px; }

.device-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 20px;
  cursor: pointer; transition: all .22s;
  position: relative; overflow: hidden;
  user-select: none;
}
.device-card::after {
  content: ''; position: absolute;
  bottom: 0; left: 0; right: 0; height: 3px;
  background: var(--card-color, var(--accent));
  opacity: 0; transition: opacity .2s;
}
.device-card:hover { transform: translateY(-2px); box-shadow: var(--shadow), var(--glow); border-color: var(--border-glow); }
.device-card:hover::after { opacity: 1; }
.device-card.is-on { border-color: color-mix(in srgb, var(--card-color, var(--accent)) 30%, transparent); }
.device-card.is-on::after { opacity: 1; }

.device-card-top { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 14px; }
.device-icon-wrap {
  width: 46px; height: 46px; border-radius: 14px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.5rem;
  background: color-mix(in srgb, var(--card-color, var(--accent)) 18%, transparent);
}
.device-toggle {
  width: 44px; height: 24px; border-radius: 12px;
  background: var(--surface2); border: 1px solid var(--border);
  position: relative; cursor: pointer; transition: background .25s, border-color .25s;
  flex-shrink: 0;
}
.device-toggle.on { background: var(--card-color, var(--accent)); border-color: transparent; box-shadow: 0 0 12px color-mix(in srgb, var(--card-color, var(--accent)) 60%, transparent); }
.device-toggle::before {
  content: ''; position: absolute;
  top: 3px; left: 3px;
  width: 16px; height: 16px; border-radius: 50%;
  background: #fff; transition: transform .25s;
  box-shadow: 0 1px 4px rgba(0,0,0,.4);
}
.device-toggle.on::before { transform: translateX(20px); }

.device-name { font-size: .93rem; font-weight: 600; }
.device-room { font-size: .75rem; color: var(--text-muted); margin-top: 2px; }
.device-state { margin-top: 12px; display: flex; align-items: center; justify-content: space-between; }
.device-status {
  font-size: .75rem; font-weight: 600; padding: 3px 8px; border-radius: 6px;
  background: rgba(107,122,158,.15); color: var(--text-muted);
}
.device-status.active { background: color-mix(in srgb, var(--card-color, var(--accent)) 20%, transparent); color: var(--card-color, var(--accent)); }
.device-value { font-family: var(--font-mono); font-size: .8rem; color: var(--text-muted); }

/* Slider in expanded card */
.device-slider {
  -webkit-appearance: none; appearance: none;
  width: 100%; height: 4px; border-radius: 2px;
  background: var(--surface2); margin-top: 14px;
  outline: none; cursor: pointer;
}
.device-slider::-webkit-slider-thumb {
  -webkit-appearance: none; appearance: none;
  width: 16px; height: 16px; border-radius: 50%;
  background: var(--card-color, var(--accent));
  box-shadow: 0 0 8px var(--card-color, var(--accent));
  cursor: pointer;
}

.offline-badge {
  position: absolute; top: 10px; right: 10px;
  font-size: .65rem; font-weight: 600;
  background: rgba(248,113,113,.15); color: var(--danger);
  padding: 2px 7px; border-radius: 5px; border: 1px solid rgba(248,113,113,.25);
}

/* ══════════════════════════════════════════════════
   SCHEDULES
══════════════════════════════════════════════════ */
.schedule-list { display: flex; flex-direction: column; gap: 10px; }
.schedule-item {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 16px 20px;
  display: flex; align-items: center; gap: 14px;
  transition: border-color .18s;
}
.schedule-item:hover { border-color: var(--border-glow); }
.schedule-time {
  font-family: var(--font-mono); font-size: 1.3rem; font-weight: 600;
  color: var(--accent); min-width: 60px; text-align: center;
}
.schedule-icon { font-size: 1.4rem; }
.schedule-info { flex: 1; }
.schedule-label { font-size: .9rem; font-weight: 600; }
.schedule-meta { font-size: .75rem; color: var(--text-muted); margin-top: 3px; }
.schedule-days { display: flex; gap: 4px; margin-top: 8px; }
.day-dot {
  width: 22px; height: 22px; border-radius: 50%;
  font-size: .65rem; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  background: var(--surface2); color: var(--text-dim); border: 1px solid var(--border);
}
.day-dot.active { background: rgba(99,120,255,.2); color: var(--accent); border-color: rgba(99,120,255,.4); }
.schedule-toggle {
  padding: 6px 14px; border-radius: 8px; font-size: .8rem; font-weight: 600;
  background: var(--surface2); border: 1px solid var(--border); color: var(--text-muted);
  cursor: pointer; transition: all .18s;
}
.schedule-toggle.enabled { background: rgba(52,211,153,.12); color: var(--success); border-color: rgba(52,211,153,.3); }
.schedule-del { background: none; border: none; color: var(--text-dim); padding: 6px; border-radius: 6px; transition: color .18s, background .18s; }
.schedule-del:hover { color: var(--danger); background: rgba(248,113,113,.1); }

/* ══════════════════════════════════════════════════
   EVENTS / LOG
══════════════════════════════════════════════════ */
.event-list { display: flex; flex-direction: column; gap: 6px; }
.event-item {
  display: flex; align-items: center; gap: 12px;
  padding: 12px 16px; border-radius: var(--r-sm);
  background: var(--surface); border: 1px solid var(--border);
  font-size: .83rem; transition: border-color .18s;
}
.event-item:hover { border-color: var(--border-glow); }
.event-time { font-family: var(--font-mono); font-size: .75rem; color: var(--text-muted); min-width: 130px; }
.event-icon { font-size: 1.1rem; }
.event-text { flex: 1; }
.event-device { color: var(--accent); font-weight: 600; }
.event-detail { color: var(--text-muted); }
.event-badge {
  font-size: .65rem; font-weight: 700; padding: 2px 7px; border-radius: 5px;
  border: 1px solid;
}
.event-badge.manual { background: rgba(99,120,255,.12); color: var(--accent); border-color: rgba(99,120,255,.3); }
.event-badge.scheduled { background: rgba(52,211,153,.12); color: var(--success); border-color: rgba(52,211,153,.3); }

/* ══════════════════════════════════════════════════
   MQTT LOG
══════════════════════════════════════════════════ */
.mqtt-log {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 16px; font-family: var(--font-mono);
  font-size: .75rem; max-height: 340px; overflow-y: auto;
}
.mqtt-msg { padding: 5px 0; border-bottom: 1px solid var(--border); display: flex; gap: 12px; }
.mqtt-msg:last-child { border-bottom: none; }
.mqtt-topic { color: var(--accent); }
.mqtt-payload { color: var(--text-muted); }
.mqtt-ts { color: var(--text-dim); font-size: .7rem; margin-left: auto; }

/* ══════════════════════════════════════════════════
   MODAL
══════════════════════════════════════════════════ */
.modal-backdrop {
  position: fixed; inset: 0; z-index: 200;
  background: rgba(0,0,0,.7); backdrop-filter: blur(8px);
  display: flex; align-items: center; justify-content: center;
  opacity: 0; pointer-events: none; transition: opacity .2s;
}
.modal-backdrop.open { opacity: 1; pointer-events: all; }
.modal {
  background: var(--surface); border: 1px solid var(--border-glow);
  border-radius: var(--r-xl); padding: 32px;
  min-width: 380px; max-width: 480px; width: 95%;
  box-shadow: 0 20px 60px rgba(0,0,0,.6), var(--glow);
  transform: translateY(16px) scale(.97);
  transition: transform .25s;
}
.modal-backdrop.open .modal { transform: none; }
.modal-title { font-size: 1.1rem; font-weight: 700; margin-bottom: 22px; }
.form-group { margin-bottom: 16px; }
.form-label { font-size: .78rem; font-weight: 600; color: var(--text-muted); margin-bottom: 6px; display: block; letter-spacing: .3px; }
.form-input {
  width: 100%; padding: 10px 14px;
  background: var(--surface2); border: 1px solid var(--border);
  border-radius: var(--r-sm); font-size: .88rem; color: var(--text);
  transition: border-color .18s;
}
.form-input:focus { border-color: var(--border-glow); box-shadow: 0 0 0 3px rgba(99,120,255,.12); }
.form-input option { background: var(--surface2); }
.modal-footer { display: flex; gap: 10px; margin-top: 24px; justify-content: flex-end; }
.btn-cancel {
  padding: 9px 18px; border-radius: var(--r-sm); font-size: .88rem; font-weight: 600;
  background: var(--surface2); border: 1px solid var(--border); color: var(--text-muted); cursor: pointer;
}
.btn-cancel:hover { color: var(--text); border-color: var(--border-glow); }
.btn-save {
  padding: 9px 24px; border-radius: var(--r-sm); font-size: .88rem; font-weight: 600;
  background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; cursor: pointer;
  box-shadow: 0 2px 12px rgba(99,120,255,.4); transition: all .18s;
}
.btn-save:hover { transform: translateY(-1px); box-shadow: 0 4px 20px rgba(99,120,255,.5); }

.day-selector { display: flex; gap: 6px; flex-wrap: wrap; }
.day-check { display: none; }
.day-check + label {
  width: 32px; height: 32px; border-radius: 8px;
  font-size: .75rem; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  background: var(--surface2); color: var(--text-muted);
  border: 1px solid var(--border); cursor: pointer; transition: all .18s;
}
.day-check:checked + label { background: rgba(99,120,255,.2); color: var(--accent); border-color: rgba(99,120,255,.5); }

/* ══════════════════════════════════════════════════
   ROOM VIEW
══════════════════════════════════════════════════ */
.rooms-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px,1fr)); gap: 20px; }
.room-card {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-lg); padding: 22px;
  transition: all .2s;
}
.room-card:hover { border-color: var(--border-glow); box-shadow: var(--glow); }
.room-header { display: flex; align-items: center; gap: 12px; margin-bottom: 16px; }
.room-icon { font-size: 1.8rem; }
.room-name { font-size: 1rem; font-weight: 700; }
.room-count { font-size: .75rem; color: var(--text-muted); margin-top: 2px; }
.room-devices { display: flex; flex-direction: column; gap: 8px; }
.room-device-row {
  display: flex; align-items: center; gap: 10px;
  padding: 8px 12px; border-radius: var(--r-sm);
  background: var(--surface2); border: 1px solid var(--border);
  font-size: .83rem; cursor: pointer; transition: all .18s;
}
.room-device-row:hover { border-color: var(--border-glow); }
.room-device-row .toggle-sm {
  margin-left: auto;
  width: 34px; height: 18px; border-radius: 9px;
  background: var(--surface); border: 1px solid var(--border);
  position: relative; cursor: pointer; flex-shrink: 0; transition: background .22s;
}
.room-device-row .toggle-sm.on { background: var(--card-color, var(--accent)); border-color: transparent; }
.room-device-row .toggle-sm::before {
  content: ''; position: absolute; top: 2px; left: 2px;
  width: 12px; height: 12px; border-radius: 50%; background: #fff; transition: transform .22s;
}
.room-device-row .toggle-sm.on::before { transform: translateX(16px); }

/* ══════════════════════════════════════════════════
   ENERGY / CHART PLACEHOLDER
══════════════════════════════════════════════════ */
.chart-box {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 22px;
  margin-bottom: 20px;
}
.chart-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px; }
.chart-title { font-size: .92rem; font-weight: 700; }
.chart-sub { font-size: .75rem; color: var(--text-muted); margin-top: 2px; }
.chart-area { height: 140px; display: flex; align-items: flex-end; gap: 6px; }
.bar-wrap { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.bar {
  width: 100%; border-radius: 4px 4px 0 0;
  background: linear-gradient(0deg, var(--accent), var(--accent2));
  transition: height .4s cubic-bezier(.4,0,.2,1);
  min-height: 4px;
}
.bar-label { font-size: .65rem; color: var(--text-dim); }
.bar-val { font-family: var(--font-mono); font-size: .65rem; color: var(--text-muted); }

/* Sensor temp strip */
.sensor-row { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 20px; }
.sensor-chip {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--r-md); padding: 14px 18px;
  display: flex; align-items: center; gap: 12px;
  flex: 1; min-width: 160px;
}
.sensor-val { font-family: var(--font-mono); font-size: 1.4rem; font-weight: 600; color: var(--accent2); }
.sensor-label { font-size: .78rem; color: var(--text-muted); }

/* ══════════════════════════════════════════════════
   TOAST
══════════════════════════════════════════════════ */
#toast-container { position: fixed; bottom: 24px; right: 24px; z-index: 999; display: flex; flex-direction: column; gap: 8px; }
.toast {
  background: var(--surface2); border: 1px solid var(--border-glow);
  border-radius: var(--r-sm); padding: 12px 18px;
  font-size: .83rem; font-weight: 500;
  box-shadow: var(--shadow), var(--glow);
  display: flex; align-items: center; gap: 8px;
  animation: slideIn .25s; min-width: 220px;
}
.toast.success { border-color: rgba(52,211,153,.4); }
.toast.error { border-color: rgba(248,113,113,.4); }
@keyframes slideIn { from { opacity: 0; transform: translateX(20px); } to { opacity: 1; transform: none; } }

/* ══════════════════════════════════════════════════
   LOADING SKELETON
══════════════════════════════════════════════════ */
.skeleton {
  background: linear-gradient(90deg, var(--surface) 25%, var(--surface2) 50%, var(--surface) 75%);
  background-size: 200% 100%; animation: shimmer 1.4s infinite;
  border-radius: 6px;
}
@keyframes shimmer { to { background-position: -200% 0; } }

/* ══════════════════════════════════════════════════
   RESPONSIVE
══════════════════════════════════════════════════ */
@media (max-width: 900px) {
  .sidebar { width: 64px; }
  .sidebar .nav-item span:not(.nav-icon) { display: none; }
  .sidebar .nav-section-label { display: none; }
  .logo-text, .logo-sub { display: none; }
  .nav-badge { display: none; }
  .sidebar-footer .mqtt-status span { display: none; }
}
@media (max-width: 600px) {
  .sidebar { display: none; }
  .page-content { padding: 16px; }
  .topbar { padding: 12px 16px; }
  .stat-grid { grid-template-columns: repeat(2, 1fr); }
}
</style>
</head>
<body>

<div class="app">
  <!-- ══ SIDEBAR ═════════════════════════════════════════════ -->
  <aside class="sidebar">
    <div class="sidebar-logo">
      <div class="logo-mark">
        <div class="logo-icon">🏠</div>
        <div>
          <div class="logo-text">
    <span style="background:linear-gradient(90deg,#6C63FF,#00D4FF);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    font-weight:800;">
        Surya's
    </span>
    <span style="color:#fff;">Home</span>
</div>
          <div class="logo-sub">Smart Dashboard</div>
        </div>
      </div>
    </div>
    <nav class="sidebar-nav">
      <div class="nav-section-label">Overview</div>
      <div class="nav-item active" data-page="dashboard">
        <span class="nav-icon">⚡</span><span>Dashboard</span>
      </div>
      <div class="nav-item" data-page="devices">
        <span class="nav-icon">💡</span><span>Devices</span>
        <span class="nav-badge" id="nav-devices-count">12</span>
      </div>
      <div class="nav-item" data-page="rooms">
        <span class="nav-icon">🏠</span><span>Rooms</span>
      </div>
      <div class="nav-section-label">Automation</div>
      <div class="nav-item" data-page="schedules">
        <span class="nav-icon">⏰</span><span>Schedules</span>
        <span class="nav-badge" id="nav-sched-count">5</span>
      </div>
      <div class="nav-item" data-page="events">
        <span class="nav-icon">📋</span><span>Event Log</span>
      </div>
      <div class="nav-section-label">System</div>
      <div class="nav-item" data-page="mqtt">
        <span class="nav-icon">📡</span><span>MQTT Log</span>
      </div>
    </nav>
    <div class="sidebar-footer">
      <div class="mqtt-status">
        <div class="dot" id="mqtt-dot"></div>
        <span>Broker Online</span>
      </div>
    </div>
  </aside>

  <!-- ══ MAIN ═══════════════════════════════════════════════ -->
  <div class="main">
    <div class="topbar">
      <div>
        <div class="topbar-title" id="topbar-title">Dashboard</div>
        <div class="topbar-sub" id="topbar-sub">Real-time device control & automation</div>
      </div>
      <div class="topbar-actions">
        <div class="clock" id="clock">--:--:--</div>
        <button class="btn btn-primary" id="topbar-add-btn" onclick="openAddDeviceModal()">+ Add Device</button>
      </div>
    </div>

    <div class="page-content">

      <!-- ── DASHBOARD PAGE ── -->
      <div class="page active" id="page-dashboard">
        <div class="stat-grid" id="stat-grid">
          <div class="stat-card"><div class="stat-icon">📱</div><div class="stat-value" id="s-total">—</div><div class="stat-label">Total Devices</div></div>
          <div class="stat-card"><div class="stat-icon">✅</div><div class="stat-value" id="s-online">—</div><div class="stat-label">Online</div></div>
          <div class="stat-card"><div class="stat-icon">⚡</div><div class="stat-value" id="s-active">—</div><div class="stat-label">Active Now</div></div>
          <div class="stat-card"><div class="stat-icon">⏰</div><div class="stat-value" id="s-sched">—</div><div class="stat-label">Auto Tasks</div></div>
          <div class="stat-card"><div class="stat-icon">🌡️</div><div class="stat-value" id="s-temp">—</div><div class="stat-label">Avg Temp</div></div>
          <div class="stat-card"><div class="stat-icon">📊</div><div class="stat-value" id="s-events">—</div><div class="stat-label">Events (24h)</div></div>
        </div>

        <!-- Sensor strip -->
        <div class="section-header"><div class="section-title">Sensor Readings</div></div>
        <div class="sensor-row" id="sensor-row">
          <div class="sensor-chip"><div>🌡️</div><div><div class="sensor-val" id="temp-val">22.0°C</div><div class="sensor-label">Temperature</div></div></div>
          <div class="sensor-chip"><div>💧</div><div><div class="sensor-val" id="hum-val">47%</div><div class="sensor-label">Humidity</div></div></div>
          <div class="sensor-chip"><div>⚡</div><div><div class="sensor-val" id="power-val">0.8 kW</div><div class="sensor-label">Power Usage</div></div></div>
          <div class="sensor-chip"><div>🔒</div><div><div class="sensor-val" id="security-val">Secure</div><div class="sensor-label">Security</div></div></div>
        </div>

        <!-- Energy mini chart -->
        <div class="chart-box">
          <div class="chart-header">
            <div><div class="chart-title">Activity — Last 7 Hours</div><div class="chart-sub">Device actions per hour</div></div>
          </div>
          <div class="chart-area" id="activity-chart"></div>
        </div>

        <!-- Quick device list -->
        <div class="section-header">
          <div class="section-title">Quick Controls</div>
          <div class="section-count" id="quick-count">0 devices</div>
        </div>
        <div class="device-grid" id="quick-grid"></div>
      </div>

      <!-- ── DEVICES PAGE ── -->
      <div class="page" id="page-devices">
        <div class="filter-bar">
          <input class="filter-input" placeholder="Search devices…" id="device-search" oninput="filterDevices()">
          <div class="filter-pill active" data-room="all" onclick="setRoomFilter(this,'all')">All</div>
          <div id="room-pills"></div>
          <button class="btn btn-primary" style="margin-left:auto" onclick="openAddDeviceModal()">+ Add Device</button>
        </div>
        <div class="section-header">
          <div class="section-title">All Devices</div>
          <div class="section-count" id="devices-count">—</div>
        </div>
        <div class="device-grid" id="device-grid"></div>
      </div>

      <!-- ── ROOMS PAGE ── -->
      <div class="page" id="page-rooms">
        <div class="section-header"><div class="section-title">By Room</div></div>
        <div class="rooms-grid" id="rooms-grid"></div>
      </div>

      <!-- ── SCHEDULES PAGE ── -->
      <div class="page" id="page-schedules">
        <div class="section-header">
          <div class="section-title">Automation Schedules</div>
          <div class="section-count" id="sched-count">—</div>
          <button class="btn btn-primary" style="margin-left:auto" onclick="openAddScheduleModal()">+ New Schedule</button>
        </div>
        <div class="schedule-list" id="schedule-list"></div>
      </div>

      <!-- ── EVENTS PAGE ── -->
      <div class="page" id="page-events">
        <div class="section-header">
          <div class="section-title">Event Log</div>
          <button class="btn btn-ghost" style="margin-left:auto;font-size:.8rem" onclick="loadEvents()">⟳ Refresh</button>
        </div>
        <div class="event-list" id="event-list"></div>
      </div>

      <!-- ── MQTT PAGE ── -->
      <div class="page" id="page-mqtt">
        <div class="section-header">
          <div class="section-title">MQTT Message Log</div>
          <button class="btn btn-ghost" style="margin-left:auto;font-size:.8rem" onclick="loadMqtt()">⟳ Refresh</button>
        </div>
        <div class="sensor-row" style="margin-bottom:16px">
          <div class="sensor-chip">
            <div>📡</div>
            <div><div class="sensor-val" id="mqtt-status-text" style="font-size:1rem">Connected</div><div class="sensor-label">Broker Status</div></div>
          </div>
        </div>
        <div class="mqtt-log" id="mqtt-log"></div>
      </div>

    </div><!-- /page-content -->
  </div><!-- /main -->
</div><!-- /app -->

<!-- ══ ADD DEVICE MODAL ═════════════════════════════════════ -->
<div class="modal-backdrop" id="modal-device">
  <div class="modal">
    <div class="modal-title">Add New Device</div>
    <div class="form-group">
      <label class="form-label">Device Name</label>
      <input class="form-input" id="inp-name" placeholder="e.g. Bedroom Light">
    </div>
    <div class="form-group">
      <label class="form-label">Type</label>
      <select class="form-input" id="inp-type">
        <option value="light">💡 Light</option>
        <option value="fan">🌀 Fan</option>
        <option value="ac">❄️ AC Unit</option>
        <option value="lock">🔒 Lock</option>
        <option value="door">🚗 Door</option>
        <option value="camera">📷 Camera</option>
        <option value="tv">📺 TV</option>
        <option value="thermostat">🌡️ Thermostat</option>
        <option value="sensor">👁️ Sensor</option>
        <option value="speaker">🔊 Speaker</option>
        <option value="appliance">🧺 Appliance</option>
      </select>
    </div>
    <div class="form-group">
      <label class="form-label">Room</label>
      <input class="form-input" id="inp-room" placeholder="e.g. Bedroom" list="room-list">
      <datalist id="room-list"></datalist>
    </div>
    <div class="form-group">
      <label class="form-label">Accent Color</label>
      <input type="color" class="form-input" id="inp-color" value="#6378ff" style="height:38px;padding:4px 8px;cursor:pointer">
    </div>
    <div class="modal-footer">
      <button class="btn-cancel" onclick="closeModal('modal-device')">Cancel</button>
      <button class="btn-save" onclick="saveDevice()">Add Device</button>
    </div>
  </div>
</div>

<!-- ══ ADD SCHEDULE MODAL ═══════════════════════════════════ -->
<div class="modal-backdrop" id="modal-schedule">
  <div class="modal">
    <div class="modal-title">New Schedule</div>
    <div class="form-group">
      <label class="form-label">Device</label>
      <select class="form-input" id="sched-device"></select>
    </div>
    <div class="form-group">
      <label class="form-label">Action</label>
      <select class="form-input" id="sched-action">
        <option value="on">Turn On</option>
        <option value="off">Turn Off</option>
        <option value="locked">Lock</option>
        <option value="unlocked">Unlock</option>
      </select>
    </div>
    <div class="form-group">
      <label class="form-label">Time</label>
      <input type="time" class="form-input" id="sched-time" value="07:00">
    </div>
    <div class="form-group">
      <label class="form-label">Label</label>
      <input class="form-input" id="sched-label" placeholder="e.g. Morning routine">
    </div>
    <div class="form-group">
      <label class="form-label">Days</label>
      <div class="day-selector">
        <input type="checkbox" class="day-check" id="d0" checked><label for="d0">Mo</label>
        <input type="checkbox" class="day-check" id="d1" checked><label for="d1">Tu</label>
        <input type="checkbox" class="day-check" id="d2" checked><label for="d2">We</label>
        <input type="checkbox" class="day-check" id="d3" checked><label for="d3">Th</label>
        <input type="checkbox" class="day-check" id="d4" checked><label for="d4">Fr</label>
        <input type="checkbox" class="day-check" id="d5"><label for="d5">Sa</label>
        <input type="checkbox" class="day-check" id="d6"><label for="d6">Su</label>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn-cancel" onclick="closeModal('modal-schedule')">Cancel</button>
      <button class="btn-save" onclick="saveSchedule()">Save Schedule</button>
    </div>
  </div>
</div>

<div id="toast-container"></div>

<script>
/* ════════════════════════════════════════════════════════════
   STATE
════════════════════════════════════════════════════════════ */
let allDevices = [];
let allSchedules = [];
let currentRoom = 'all';
let refreshInterval = null;

/* ════════════════════════════════════════════════════════════
   NAVIGATION
════════════════════════════════════════════════════════════ */
const pages = {
  dashboard: { title: 'Dashboard', sub: 'Real-time device control & automation' },
  devices:   { title: 'Devices',   sub: 'Manage all connected devices' },
  rooms:     { title: 'Rooms',     sub: 'Control devices by room' },
  schedules: { title: 'Schedules', sub: 'Automate your home' },
  events:    { title: 'Event Log', sub: 'Recent device activity' },
  mqtt:      { title: 'MQTT Log',  sub: 'Real-time broker messages' },
};
document.querySelectorAll('.nav-item').forEach(el => {
  el.addEventListener('click', () => {
    const p = el.dataset.page;
    document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
    el.classList.add('active');
    document.querySelectorAll('.page').forEach(pg => pg.classList.remove('active'));
    document.getElementById('page-' + p).classList.add('active');
    document.getElementById('topbar-title').textContent = pages[p].title;
    document.getElementById('topbar-sub').textContent   = pages[p].sub;
    // Load data for page
    if (p === 'devices')   renderDeviceGrid();
    if (p === 'rooms')     renderRooms();
    if (p === 'schedules') loadSchedules();
    if (p === 'events')    loadEvents();
    if (p === 'mqtt')      loadMqtt();
  });
});

/* ════════════════════════════════════════════════════════════
   CLOCK
════════════════════════════════════════════════════════════ */
function updateClock() {
  document.getElementById('clock').textContent = new Date().toLocaleTimeString('en-IN', {hour12:false});
}
setInterval(updateClock, 1000); updateClock();

/* ════════════════════════════════════════════════════════════
   API HELPERS
════════════════════════════════════════════════════════════ */
async function api(path, method='GET', body=null) {
  const opts = { method, headers: {'Content-Type':'application/json'} };
  if (body) opts.body = JSON.stringify(body);
  const r = await fetch('/api' + path, opts);
  return r.json();
}

/* ════════════════════════════════════════════════════════════
   STATS
════════════════════════════════════════════════════════════ */
async function loadStats() {
  const s = await api('/stats');
  document.getElementById('s-total').textContent  = s.total_devices;
  document.getElementById('s-online').textContent = s.online;
  document.getElementById('s-active').textContent = s.active_devices;
  document.getElementById('s-sched').textContent  = s.scheduled_tasks;
  document.getElementById('s-temp').textContent   = s.avg_temperature + '°C';
  document.getElementById('s-events').textContent = s.events_24h;
  document.getElementById('nav-devices-count').textContent = s.total_devices;
  document.getElementById('nav-sched-count').textContent   = s.scheduled_tasks;
  // sensor strip updates
  document.getElementById('temp-val').textContent = s.avg_temperature + '°C';
  document.getElementById('hum-val').textContent  = Math.round(42 + Math.random()*10) + '%';
  document.getElementById('power-val').textContent = (Math.random()*.6+.5).toFixed(1) + ' kW';
  document.getElementById('security-val').textContent = 'Secure';
  // mqtt dot
  document.getElementById('mqtt-dot').className = 'dot' + (s.mqtt_connected ? '' : ' off');
}

/* ════════════════════════════════════════════════════════════
   ACTIVITY CHART
════════════════════════════════════════════════════════════ */
function renderChart() {
  const el = document.getElementById('activity-chart');
  const hours = ['H-6','H-5','H-4','H-3','H-2','H-1','Now'];
  const vals  = hours.map(() => Math.floor(Math.random()*80+20));
  const max   = Math.max(...vals);
  el.innerHTML = hours.map((h,i) => `
    <div class="bar-wrap">
      <div class="bar-val">${vals[i]}</div>
      <div class="bar" style="height:${Math.round(vals[i]/max*110)+10}px;opacity:${0.5+i*0.08}"></div>
      <div class="bar-label">${h}</div>
    </div>`).join('');
}

/* ════════════════════════════════════════════════════════════
   DEVICES
════════════════════════════════════════════════════════════ */
async function loadDevices() {
  allDevices = await api('/devices');
  renderQuickGrid();
  renderDeviceGrid();
  renderRoomPills();
  renderRooms();
  document.getElementById('quick-count').textContent = allDevices.length + ' devices';
}

function isOn(device) {
  const on_states = ['on','unlocked','open','playing'];
  return on_states.includes((device.state||'').toLowerCase());
}

function deviceCard(d, opts={}) {
  const on    = isOn(d);
  const color = d.color || '#6378ff';
  const hasSlider = ['light','fan','speaker'].includes(d.device_type);
  const showDelete = opts.showDelete || false;
  return `
    <div class="device-card ${on?'is-on':''}" id="card-${d.id}" style="--card-color:${color}"
         onclick="event.stopPropagation()">
      ${d.online===0?'<div class="offline-badge">OFFLINE</div>':''}
      <div class="device-card-top">
        <div class="device-icon-wrap">${d.icon||'💡'}</div>
        <div class="device-toggle ${on?'on':''}" onclick="toggleDevice(${d.id},event)"></div>
      </div>
      <div class="device-name">${d.name}</div>
      <div class="device-room">📍 ${d.room}</div>
      <div class="device-state">
        <div class="device-status ${on?'active':''}">${d.state}</div>
        ${d.value>0?`<div class="device-value">${d.value}${d.device_type==='ac'||d.device_type==='thermostat'?'°C':d.device_type==='fan'?` spd`:'%'}</div>`:''}
      </div>
      ${hasSlider&&on?`
        <input type="range" class="device-slider" min="0" max="100" value="${d.value||50}"
               onclick="event.stopPropagation()"
               onchange="setDeviceValue(${d.id},this.value,event)">
      `:''}
      ${showDelete?`<div style="margin-top:10px;text-align:right">
        <button style="background:rgba(248,113,113,.1);border:1px solid rgba(248,113,113,.25);color:#f87171;padding:4px 10px;border-radius:6px;font-size:.72rem;cursor:pointer" onclick="deleteDevice(${d.id},event)">Remove</button>
      </div>`:''}
    </div>`;
}

function renderQuickGrid() {
  const grid = document.getElementById('quick-grid');
  // Show first 8 devices
  grid.innerHTML = allDevices.slice(0,8).map(d => deviceCard(d)).join('');
}

function renderDeviceGrid() {
  const search = (document.getElementById('device-search')?.value||'').toLowerCase();
  const grid   = document.getElementById('device-grid');
  if (!grid) return;
  let filtered = allDevices;
  if (currentRoom !== 'all') filtered = filtered.filter(d => d.room === currentRoom);
  if (search) filtered = filtered.filter(d =>
    d.name.toLowerCase().includes(search) ||
    d.room.toLowerCase().includes(search) ||
    d.device_type.toLowerCase().includes(search)
  );
  grid.innerHTML = filtered.map(d => deviceCard(d, {showDelete:true})).join('');
  document.getElementById('devices-count').textContent = `${filtered.length} of ${allDevices.length}`;
}

function filterDevices() { renderDeviceGrid(); }

function renderRoomPills() {
  const rooms   = [...new Set(allDevices.map(d => d.room))].sort();
  const pills   = document.getElementById('room-pills');
  const dl      = document.getElementById('room-list');
  if (!pills) return;
  pills.innerHTML = rooms.map(r => `
    <div class="filter-pill" data-room="${r}" onclick="setRoomFilter(this,'${r}')">${r}</div>
  `).join('');
  if (dl) dl.innerHTML = rooms.map(r => `<option value="${r}">`).join('');
}

function setRoomFilter(el, room) {
  currentRoom = room;
  document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
  el.classList.add('active');
  renderDeviceGrid();
}

async function toggleDevice(id, e) {
  e && e.stopPropagation();
  const d   = allDevices.find(x => x.id===id);
  if (!d) return;
  const newState = isOn(d) ? 'off' : 'on';
  const res = await api(`/devices/${id}/control`, 'POST', {state: newState});
  if (res.success) {
    Object.assign(d, res.device);
    refreshCards();
    toast(`${d.name} turned ${newState}`, 'success');
  }
}

async function setDeviceValue(id, value, e) {
  e && e.stopPropagation();
  const d = allDevices.find(x => x.id===id);
  if (!d) return;
  await api(`/devices/${id}/control`, 'POST', {value: parseInt(value)});
  d.value = parseInt(value);
}

async function deleteDevice(id, e) {
  e && e.stopPropagation();
  if (!confirm('Remove this device?')) return;
  await api(`/devices/${id}`, 'DELETE');
  allDevices = allDevices.filter(d => d.id!==id);
  renderDeviceGrid();
  renderQuickGrid();
  toast('Device removed', 'success');
}

function refreshCards() {
  renderQuickGrid();
  renderDeviceGrid();
  renderRooms();
}

/* ════════════════════════════════════════════════════════════
   ROOMS
════════════════════════════════════════════════════════════ */
const ROOM_ICONS = {
  'Living Room':'🛋️', 'Bedroom':'🛏️', 'Kitchen':'🍳', 'Bathroom':'🚿',
  'Entrance':'🚪', 'Garage':'🚗', 'Hallway':'🏃', 'Laundry':'🧺',
};
function renderRooms() {
  const grid = document.getElementById('rooms-grid');
  if (!grid) return;
  const rooms = [...new Set(allDevices.map(d => d.room))].sort();
  grid.innerHTML = rooms.map(room => {
    const devs = allDevices.filter(d => d.room === room);
    const icon = ROOM_ICONS[room] || '🏠';
    const active = devs.filter(d => isOn(d)).length;
    return `
      <div class="room-card">
        <div class="room-header">
          <div class="room-icon">${icon}</div>
          <div>
            <div class="room-name">${room}</div>
            <div class="room-count">${active}/${devs.length} active</div>
          </div>
        </div>
        <div class="room-devices">
          ${devs.map(d => `
            <div class="room-device-row" style="--card-color:${d.color}">
              <span>${d.icon||'💡'}</span>
              <span style="flex:1;font-size:.83rem;font-weight:500">${d.name}</span>
              <div class="toggle-sm ${isOn(d)?'on':''}" onclick="toggleDevice(${d.id},event)"></div>
            </div>
          `).join('')}
        </div>
      </div>`;
  }).join('');
}

/* ════════════════════════════════════════════════════════════
   SCHEDULES
════════════════════════════════════════════════════════════ */
const DAYS = ['Mo','Tu','We','Th','Fr','Sa','Su'];
async function loadSchedules() {
  allSchedules = await api('/schedules');
  const list = document.getElementById('schedule-list');
  document.getElementById('sched-count').textContent = `${allSchedules.length} schedules`;
  if (!allSchedules.length) {
    list.innerHTML = `<div style="text-align:center;padding:40px;color:var(--text-dim)">No schedules yet — add one!</div>`;
    return;
  }
  list.innerHTML = allSchedules.map(s => {
    const days = (s.days||'1111111').split('').map((v,i) =>
      `<div class="day-dot ${v==='1'?'active':''}">${DAYS[i]}</div>`
    ).join('');
    return `
      <div class="schedule-item">
        <div class="schedule-time">${s.schedule_time}</div>
        <div class="schedule-icon">${s.icon||'💡'}</div>
        <div class="schedule-info">
          <div class="schedule-label">${s.label||s.action+' '+s.device_name}</div>
          <div class="schedule-meta">${s.device_name} · ${s.action.toUpperCase()} · ${s.room}</div>
          <div class="schedule-days">${days}</div>
        </div>
        <button class="schedule-toggle ${s.enabled?'enabled':''}"
                onclick="toggleSchedule(${s.id},${s.enabled})">${s.enabled?'Active':'Paused'}</button>
        <button class="schedule-del" title="Delete" onclick="deleteSchedule(${s.id})">✕</button>
      </div>`;
  }).join('');
}

async function toggleSchedule(id, current) {
  await api(`/schedules/${id}`, 'PUT', {enabled: current ? 0 : 1});
  loadSchedules(); loadStats();
  toast('Schedule updated', 'success');
}

async function deleteSchedule(id) {
  if (!confirm('Delete this schedule?')) return;
  await api(`/schedules/${id}`, 'DELETE');
  loadSchedules(); loadStats();
  toast('Schedule deleted');
}

/* ════════════════════════════════════════════════════════════
   EVENTS
════════════════════════════════════════════════════════════ */
const EVENT_ICONS = { manual_control:'🖐️', scheduled:'⏰', register:'🆕' };
async function loadEvents() {
  const events = await api('/events?limit=60');
  const list   = document.getElementById('event-list');
  if (!events.length) { list.innerHTML = `<div style="text-align:center;padding:40px;color:var(--text-dim)">No events yet.</div>`; return; }
  list.innerHTML = events.map(e => {
    const t = new Date(e.ts).toLocaleString('en-IN', {dateStyle:'short',timeStyle:'medium'});
    const badge = e.event_type === 'manual_control' ? 'manual' : 'scheduled';
    return `
      <div class="event-item">
        <div class="event-time">${t}</div>
        <div class="event-icon">${EVENT_ICONS[e.event_type]||'🔔'}</div>
        <div class="event-text">
          <span class="event-device">${e.device_name||'Unknown'}</span>
          <span class="event-detail"> — ${e.details||e.event_type}</span>
        </div>
        <div class="event-badge ${badge}">${badge}</div>
      </div>`;
  }).join('');
}

/* ════════════════════════════════════════════════════════════
   MQTT
════════════════════════════════════════════════════════════ */
async function loadMqtt() {
  const msgs = await api('/mqtt/messages');
  const log  = document.getElementById('mqtt-log');
  if (!msgs.length) { log.innerHTML = `<div style="color:var(--text-dim);padding:8px">No messages yet.</div>`; return; }
  log.innerHTML = msgs.map(m => `
    <div class="mqtt-msg">
      <div class="mqtt-topic">${m.topic}</div>
      <div class="mqtt-payload">${typeof m.payload==='object'?JSON.stringify(m.payload):m.payload}</div>
      <div class="mqtt-ts">${new Date(m.ts).toLocaleTimeString()}</div>
    </div>`).join('');
}

/* ════════════════════════════════════════════════════════════
   ADD DEVICE MODAL
════════════════════════════════════════════════════════════ */
function openAddDeviceModal() {
  document.getElementById('modal-device').classList.add('open');
  // populate datalist
  const dl = document.getElementById('room-list');
  if (dl) {
    const rooms = [...new Set(allDevices.map(d => d.room))];
    dl.innerHTML = rooms.map(r => `<option value="${r}">`).join('');
  }
}
function openAddScheduleModal() {
  const sel = document.getElementById('sched-device');
  sel.innerHTML = allDevices.map(d => `<option value="${d.id}">${d.icon} ${d.name} (${d.room})</option>`).join('');
  document.getElementById('modal-schedule').classList.add('open');
}
function closeModal(id) { document.getElementById(id).classList.remove('open'); }
document.querySelectorAll('.modal-backdrop').forEach(b =>
  b.addEventListener('click', e => { if (e.target===b) b.classList.remove('open'); })
);

async function saveDevice() {
  const name  = document.getElementById('inp-name').value.trim();
  const type  = document.getElementById('inp-type').value;
  const room  = document.getElementById('inp-room').value.trim();
  const color = document.getElementById('inp-color').value;
  if (!name||!room) { toast('Fill in all fields','error'); return; }
  const res = await api('/devices','POST',{name,device_type:type,room,color});
  if (res.success) {
    allDevices.push(res.device);
    closeModal('modal-device');
    renderDeviceGrid(); renderQuickGrid(); renderRoomPills(); loadStats();
    document.getElementById('inp-name').value = '';
    document.getElementById('inp-room').value = '';
    toast(`${res.device.name} added!`,'success');
  }
}

async function saveSchedule() {
  const did   = document.getElementById('sched-device').value;
  const act   = document.getElementById('sched-action').value;
  const time  = document.getElementById('sched-time').value;
  const label = document.getElementById('sched-label').value.trim();
  const days  = [0,1,2,3,4,5,6].map(i => document.getElementById('d'+i).checked?'1':'0').join('');
  if (!time) { toast('Set a time','error'); return; }
  const res = await api('/schedules','POST',{device_id:parseInt(did),action:act,schedule_time:time,days,label,enabled:1});
  if (res.success) {
    closeModal('modal-schedule');
    loadSchedules(); loadStats();
    document.getElementById('sched-label').value = '';
    toast('Schedule saved!','success');
  }
}

/* ════════════════════════════════════════════════════════════
   TOAST
════════════════════════════════════════════════════════════ */
function toast(msg, type='info') {
  const el = document.createElement('div');
  const icons = {success:'✅',error:'❌',info:'ℹ️'};
  el.className = `toast ${type}`;
  el.innerHTML = `<span>${icons[type]||'ℹ️'}</span> ${msg}`;
  document.getElementById('toast-container').appendChild(el);
  setTimeout(() => el.remove(), 3000);
}

/* ════════════════════════════════════════════════════════════
   INIT & AUTO-REFRESH
════════════════════════════════════════════════════════════ */
async function init() {
  await loadDevices();
  await loadStats();
  renderChart();
  // Auto refresh every 15s
  setInterval(async () => {
    allDevices = await api('/devices');
    await loadStats();
    const activePage = document.querySelector('.page.active')?.id;
    if (activePage === 'page-dashboard') { renderQuickGrid(); }
    if (activePage === 'page-devices')   renderDeviceGrid();
    if (activePage === 'page-rooms')     renderRooms();
    if (activePage === 'page-mqtt')      loadMqtt();
  }, 15000);
  // Refresh chart every 60s
  setInterval(renderChart, 60000);
}

init();
</script>
</body>
</html>

"""

"""
Smart Home Automation System
Flask + MQTT (simulated) + SQLite
Run: python app.py
"""

import os
import json
import time
import random
import threading
import sqlite3
import logging
from datetime import datetime, timedelta
from flask import Flask, jsonify, request, Response

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smarthome.db")

# ─── MQTT Simulation Layer ───────────────────────────────────────────────────

class MQTTSimulator:
    """Simulates MQTT broker + device communication without real hardware."""
    def __init__(self):
        self.connected = True
        self.subscriptions = {}
        self.message_log = []

    def publish(self, topic, payload, retain=False):
        msg = {"topic": topic, "payload": payload, "ts": datetime.now().isoformat(), "retain": retain}
        self.message_log.append(msg)
        if len(self.message_log) > 500:
            self.message_log = self.message_log[-500:]
        if topic in self.subscriptions:
            for cb in self.subscriptions[topic]:
                cb(topic, payload)
        logger.info(f"MQTT → {topic}: {payload}")
        return True

    def subscribe(self, topic, callback):
        self.subscriptions.setdefault(topic, []).append(callback)

    def recent_messages(self, n=50):
        return list(reversed(self.message_log[-n:]))

mqtt = MQTTSimulator()

# ─── Database ────────────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        device_type TEXT NOT NULL,
        room TEXT NOT NULL,
        state TEXT DEFAULT 'off',
        value REAL DEFAULT 0,
        icon TEXT DEFAULT '💡',
        color TEXT DEFAULT '#6366f1',
        last_seen TEXT,
        online INTEGER DEFAULT 1,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS schedules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id INTEGER,
        action TEXT NOT NULL,
        value REAL DEFAULT 0,
        schedule_time TEXT NOT NULL,
        days TEXT DEFAULT '1111111',
        enabled INTEGER DEFAULT 1,
        label TEXT,
        last_run TEXT,
        FOREIGN KEY (device_id) REFERENCES devices(id)
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id INTEGER,
        event_type TEXT NOT NULL,
        details TEXT,
        ts TEXT DEFAULT CURRENT_TIMESTAMP
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS sensor_readings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id INTEGER,
        reading_type TEXT,
        value REAL,
        unit TEXT,
        ts TEXT DEFAULT CURRENT_TIMESTAMP
    )""")

    # Seed demo devices if empty
    c.execute("SELECT COUNT(*) FROM devices")
    if c.fetchone()[0] == 0:
        devices = [
            ("Living Room Light",  "light",       "Living Room", "on",  100, "💡", "#f59e0b"),
            ("Ceiling Fan",        "fan",          "Bedroom",     "on",  3,   "🌀", "#06b6d4"),
            ("AC Unit",            "ac",           "Bedroom",     "off", 24,  "❄️", "#3b82f6"),
            ("Front Door Lock",    "lock",         "Entrance",    "locked", 0, "🔒", "#ef4444"),
            ("Garage Door",        "door",         "Garage",      "closed", 0, "🚗", "#8b5cf6"),
            ("Security Camera",    "camera",       "Entrance",    "on",  0,   "📷", "#10b981"),
            ("Smart TV",           "tv",           "Living Room", "off", 45,  "📺", "#f97316"),
            ("Thermostat",         "thermostat",   "Living Room", "on",  22,  "🌡️", "#ec4899"),
            ("Kitchen Light",      "light",        "Kitchen",     "off", 80,  "💡", "#84cc16"),
            ("Motion Sensor",      "sensor",       "Hallway",     "on",  0,   "👁️", "#14b8a6"),
            ("Smart Speaker",      "speaker",      "Living Room", "on",  60,  "🔊", "#a855f7"),
            ("Washing Machine",    "appliance",    "Laundry",     "off", 0,   "🧺", "#64748b"),
        ]
        c.executemany("""INSERT INTO devices (name, device_type, room, state, value, icon, color, last_seen)
                         VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))""", devices)

        # Demo schedules
        schedules = [
            (1, "on",  100, "07:00", "1111100", 1, "Morning lights"),
            (1, "off", 0,   "23:30", "1111111", 1, "Bedtime lights"),
            (3, "on",  21,  "18:00", "1111100", 1, "Evening AC"),
            (3, "off", 0,   "00:00", "1111111", 1, "AC sleep off"),
            (9, "on",  100, "07:30", "1111100", 1, "Kitchen morning"),
        ]
        c.executemany("""INSERT INTO schedules (device_id, action, value, schedule_time, days, enabled, label)
                         VALUES (?, ?, ?, ?, ?, ?, ?)""", schedules)

    conn.commit()
    conn.close()

# ─── Sensor Simulation ───────────────────────────────────────────────────────

def simulate_sensors():
    """Background thread: generate realistic sensor data every 30 s."""
    while True:
        try:
            conn = get_db()
            c = conn.cursor()
            sensors = c.execute(
                "SELECT id FROM devices WHERE device_type IN ('thermostat','sensor','ac')"
            ).fetchall()
            now = datetime.now().isoformat()
            for row in sensors:
                did = row["id"]
                temp = round(20 + random.gauss(2, 0.5), 1)
                hum  = round(45 + random.gauss(5, 2), 1)
                c.execute("INSERT INTO sensor_readings (device_id, reading_type, value, unit, ts) VALUES (?,?,?,?,?)",
                          (did, "temperature", temp, "°C", now))
                c.execute("INSERT INTO sensor_readings (device_id, reading_type, value, unit, ts) VALUES (?,?,?,?,?)",
                          (did, "humidity", hum, "%", now))
                c.execute("UPDATE devices SET last_seen=? WHERE id=?", (now, did))
                mqtt.publish(f"home/sensor/{did}/temp", json.dumps({"value": temp, "unit": "°C"}))
            # Prune old readings > 24h
            c.execute("DELETE FROM sensor_readings WHERE ts < datetime('now', '-1 day')")
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Sensor sim error: {e}")
        time.sleep(30)

# ─── Scheduler ───────────────────────────────────────────────────────────────

def run_scheduler():
    """Background thread: fire scheduled device actions."""
    while True:
        try:
            now = datetime.now()
            day_idx = now.weekday()  # Mon=0 … Sun=6
            hm = now.strftime("%H:%M")
            conn = get_db()
            c = conn.cursor()
            rows = c.execute(
                "SELECT * FROM schedules WHERE enabled=1 AND schedule_time=?", (hm,)
            ).fetchall()
            for row in rows:
                days = row["days"]
                if len(days) > day_idx and days[day_idx] == "1":
                    last = row["last_run"] or ""
                    if last[:16] != now.strftime("%Y-%m-%d %H:%M"):
                        c.execute("UPDATE devices SET state=?, value=?, last_seen=? WHERE id=?",
                                  (row["action"], row["value"], now.isoformat(), row["device_id"]))
                        c.execute("UPDATE schedules SET last_run=? WHERE id=?",
                                  (now.isoformat(), row["id"]))
                        c.execute("INSERT INTO events (device_id, event_type, details) VALUES (?,?,?)",
                                  (row["device_id"], "scheduled", f"Auto {row['action']} via schedule '{row['label']}'"))
                        mqtt.publish(f"home/device/{row['device_id']}/set",
                                     json.dumps({"state": row["action"], "value": row["value"]}))
                        logger.info(f"Schedule fired: device {row['device_id']} → {row['action']}")
            conn.commit()
            conn.close()
        except Exception as e:
            logger.error(f"Scheduler error: {e}")
        time.sleep(60)

# ─── API Routes ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return Response(DASHBOARD_HTML, mimetype='text/html')

@app.route("/api/devices", methods=["GET"])
def get_devices():
    conn = get_db()
    rows = conn.execute("SELECT * FROM devices ORDER BY room, name").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/api/devices/<int:did>", methods=["GET"])
def get_device(did):
    conn = get_db()
    row = conn.execute("SELECT * FROM devices WHERE id=?", (did,)).fetchone()
    conn.close()
    if not row: return jsonify({"error": "Not found"}), 404
    return jsonify(dict(row))

@app.route("/api/devices/<int:did>/control", methods=["POST"])
def control_device(did):
    data = request.get_json() or {}
    state = data.get("state")
    value = data.get("value")
    conn = get_db()
    c = conn.cursor()
    device = c.execute("SELECT * FROM devices WHERE id=?", (did,)).fetchone()
    if not device:
        conn.close()
        return jsonify({"error": "Not found"}), 404

    updates, params = [], []
    if state is not None:
        updates.append("state=?"); params.append(state)
    if value is not None:
        updates.append("value=?"); params.append(value)
    updates.append("last_seen=?"); params.append(datetime.now().isoformat())
    params.append(did)
    c.execute(f"UPDATE devices SET {', '.join(updates)} WHERE id=?", params)

    details = f"state={state}" + (f", value={value}" if value is not None else "")
    c.execute("INSERT INTO events (device_id, event_type, details) VALUES (?,?,?)",
              (did, "manual_control", details))
    conn.commit()

    mqtt.publish(f"home/device/{did}/set", json.dumps({"state": state, "value": value}))
    row = c.execute("SELECT * FROM devices WHERE id=?", (did,)).fetchone()
    conn.close()
    return jsonify({"success": True, "device": dict(row)})

@app.route("/api/devices", methods=["POST"])
def add_device():
    data = request.get_json() or {}
    required = ["name", "device_type", "room"]
    if not all(k in data for k in required):
        return jsonify({"error": "Missing fields"}), 400
    icons = {"light":"💡","fan":"🌀","ac":"❄️","lock":"🔒","door":"🚗","camera":"📷",
             "tv":"📺","thermostat":"🌡️","sensor":"👁️","speaker":"🔊","appliance":"🧺"}
    icon  = icons.get(data["device_type"], "🏠")
    conn = get_db()
    c = conn.cursor()
    c.execute("""INSERT INTO devices (name, device_type, room, state, value, icon, color, last_seen)
                 VALUES (?,?,?,?,?,?,?,datetime('now'))""",
              (data["name"], data["device_type"], data["room"],
               data.get("state","off"), data.get("value",0), icon,
               data.get("color","#6366f1")))
    did = c.lastrowid
    conn.commit()
    row = c.execute("SELECT * FROM devices WHERE id=?", (did,)).fetchone()
    conn.close()
    mqtt.publish(f"home/device/{did}/register", json.dumps(dict(row)))
    return jsonify({"success": True, "device": dict(row)}), 201

@app.route("/api/devices/<int:did>", methods=["DELETE"])
def delete_device(did):
    conn = get_db()
    conn.execute("DELETE FROM devices WHERE id=?", (did,))
    conn.execute("DELETE FROM schedules WHERE device_id=?", (did,))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route("/api/schedules", methods=["GET"])
def get_schedules():
    conn = get_db()
    rows = conn.execute("""
        SELECT s.*, d.name as device_name, d.icon, d.room
        FROM schedules s JOIN devices d ON s.device_id=d.id
        ORDER BY s.schedule_time
    """).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/api/schedules", methods=["POST"])
def add_schedule():
    data = request.get_json() or {}
    required = ["device_id", "action", "schedule_time"]
    if not all(k in data for k in required):
        return jsonify({"error": "Missing fields"}), 400
    conn = get_db()
    c = conn.cursor()
    c.execute("""INSERT INTO schedules (device_id, action, value, schedule_time, days, enabled, label)
                 VALUES (?,?,?,?,?,?,?)""",
              (data["device_id"], data["action"], data.get("value",0),
               data["schedule_time"], data.get("days","1111111"),
               data.get("enabled",1), data.get("label","")))
    sid = c.lastrowid
    conn.commit()
    row = c.execute("SELECT * FROM schedules WHERE id=?", (sid,)).fetchone()
    conn.close()
    return jsonify({"success": True, "schedule": dict(row)}), 201

@app.route("/api/schedules/<int:sid>", methods=["PUT"])
def update_schedule(sid):
    data = request.get_json() or {}
    conn = get_db()
    c = conn.cursor()
    updates, params = [], []
    for field in ["action","value","schedule_time","days","enabled","label"]:
        if field in data:
            updates.append(f"{field}=?"); params.append(data[field])
    if updates:
        params.append(sid)
        c.execute(f"UPDATE schedules SET {', '.join(updates)} WHERE id=?", params)
        conn.commit()
    row = c.execute("SELECT * FROM schedules WHERE id=?", (sid,)).fetchone()
    conn.close()
    return jsonify({"success": True, "schedule": dict(row)})

@app.route("/api/schedules/<int:sid>", methods=["DELETE"])
def delete_schedule(sid):
    conn = get_db()
    conn.execute("DELETE FROM schedules WHERE id=?", (sid,))
    conn.commit()
    conn.close()
    return jsonify({"success": True})

@app.route("/api/events", methods=["GET"])
def get_events():
    limit = int(request.args.get("limit", 50))
    conn = get_db()
    rows = conn.execute("""
        SELECT e.*, d.name as device_name, d.icon, d.room
        FROM events e LEFT JOIN devices d ON e.device_id=d.id
        ORDER BY e.ts DESC LIMIT ?
    """, (limit,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/api/sensors/<int:did>", methods=["GET"])
def get_sensor_data(did):
    hours = int(request.args.get("hours", 6))
    since = (datetime.now() - timedelta(hours=hours)).isoformat()
    conn = get_db()
    rows = conn.execute("""
        SELECT * FROM sensor_readings WHERE device_id=? AND ts>?
        ORDER BY ts DESC LIMIT 200
    """, (did, since)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/api/stats", methods=["GET"])
def get_stats():
    conn = get_db()
    c = conn.cursor()
    total      = c.execute("SELECT COUNT(*) FROM devices").fetchone()[0]
    online     = c.execute("SELECT COUNT(*) FROM devices WHERE online=1").fetchone()[0]
    active     = c.execute("SELECT COUNT(*) FROM devices WHERE state NOT IN ('off','locked','closed')").fetchone()[0]
    schedules  = c.execute("SELECT COUNT(*) FROM schedules WHERE enabled=1").fetchone()[0]
    events_24h = c.execute("SELECT COUNT(*) FROM events WHERE ts > datetime('now','-1 day')").fetchone()[0]
    rooms      = c.execute("SELECT DISTINCT room FROM devices").fetchall()
    by_room    = {}
    for r in rooms:
        room = r[0]
        cnt  = c.execute("SELECT COUNT(*) FROM devices WHERE room=?", (room,)).fetchone()[0]
        on   = c.execute("SELECT COUNT(*) FROM devices WHERE room=? AND state NOT IN ('off','locked','closed')", (room,)).fetchone()[0]
        by_room[room] = {"total": cnt, "active": on}
    # Average temp
    avg_temp = c.execute("""SELECT AVG(value) FROM sensor_readings
                            WHERE reading_type='temperature' AND ts > datetime('now','-1 hour')""").fetchone()[0]
    conn.close()
    return jsonify({
        "total_devices": total,
        "online": online,
        "active_devices": active,
        "scheduled_tasks": schedules,
        "events_24h": events_24h,
        "avg_temperature": round(avg_temp, 1) if avg_temp else 22.0,
        "by_room": by_room,
        "mqtt_connected": mqtt.connected,
    })

@app.route("/api/mqtt/messages", methods=["GET"])
def get_mqtt_messages():
    return jsonify(mqtt.recent_messages(30))

@app.route("/api/rooms", methods=["GET"])
def get_rooms():
    conn = get_db()
    rows = conn.execute("SELECT DISTINCT room FROM devices ORDER BY room").fetchall()
    conn.close()
    return jsonify([r[0] for r in rows])

# ─── Entry Point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    threading.Thread(target=simulate_sensors, daemon=True).start()
    threading.Thread(target=run_scheduler, daemon=True).start()
    logger.info("🏠 Smart Home System starting on http://localhost:5000")
    app.run(debug=True, use_reloader=False, host="0.0.0.0", port=5000)