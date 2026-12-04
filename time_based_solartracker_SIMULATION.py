<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>INNOSAI 1.0 // Dual-Axis Solar Tracker HUD Simulation</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    :root {
      --bg-void: #04070d;
      --bg-panel: rgba(7, 13, 25, 0.84);
      --neon-cyan: #00f3ff;
      --neon-amber: #ffb703;
      --neon-emerald: #00ff88;
      --neon-crimson: #ff2a5f;
    }

    * {
      font-family: 'Verdana', Geneva, sans-serif;
    }

    body {
      font-family: 'Verdana', Geneva, sans-serif;
      background-color: var(--bg-void);
      color: #e2e8f0;
      background-image:
        radial-gradient(circle at 50% 0%, rgba(0, 243, 255, 0.08) 0%, transparent 55%),
        linear-gradient(rgba(0, 243, 255, 0.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 243, 255, 0.035) 1px, transparent 1px);
      background-size: 100% 100%, 36px 36px, 36px 36px;
      overflow-x: hidden;
    }

    .font-hud {
      font-family: 'Verdana', Geneva, sans-serif;
      letter-spacing: 0.03em;
    }
    .font-mono-tech {
      font-family: 'Verdana', Geneva, sans-serif;
      font-variant-numeric: tabular-nums;
    }
    code {
      font-family: 'Verdana', Geneva, sans-serif;
    }

    /* Glassmorphic HUD Panel with Glowing Corner Reticles */
    .hud-panel {
      background: var(--bg-panel);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(0, 243, 255, 0.24);
      box-shadow: 0 0 24px rgba(0, 243, 255, 0.06), inset 0 0 16px rgba(0, 243, 255, 0.03);
      position: relative;
    }
    .hud-panel::before, .hud-panel::after {
      content: '';
      position: absolute;
      width: 10px;
      height: 10px;
      pointer-events: none;
    }
    .hud-panel::before {
      top: -1px;
      left: -1px;
      border-top: 2px solid var(--neon-cyan);
      border-left: 2px solid var(--neon-cyan);
    }
    .hud-panel::after {
      bottom: -1px;
      right: -1px;
      border-bottom: 2px solid var(--neon-cyan);
      border-right: 2px solid var(--neon-cyan);
    }

    /* Subtle CRT Scanline Overlay */
    .scanlines {
      background: linear-gradient(
        rgba(18, 16, 16, 0) 50%,
        rgba(0, 0, 0, 0.22) 50%
      );
      background-size: 100% 4px;
    }

    /* Neon Glow Utilities */
    .glow-cyan {
      text-shadow: 0 0 10px rgba(0, 243, 255, 0.65);
    }
    .glow-amber {
      text-shadow: 0 0 10px rgba(255, 183, 3, 0.65);
    }
    .glow-emerald {
      text-shadow: 0 0 10px rgba(0, 255, 136, 0.65);
    }
    .glow-crimson {
      text-shadow: 0 0 10px rgba(255, 42, 95, 0.7);
    }

    /* Virtual 16x2 I2C LCD Matrix */
    .lcd-bezel {
      background: linear-gradient(145deg, #09111e, #040811);
      border: 1px solid rgba(0, 243, 255, 0.35);
      box-shadow: 0 0 20px rgba(0, 243, 255, 0.12), inset 0 2px 6px rgba(0, 0, 0, 0.8);
    }
    .lcd-screen {
      background: radial-gradient(circle at center, #062b38 0%, #031722 100%);
      border: 1px solid rgba(0, 255, 136, 0.4);
      box-shadow: inset 0 0 14px rgba(0, 243, 255, 0.25);
      color: #00ff88;
      text-shadow: 0 0 8px rgba(0, 255, 136, 0.85);
    }

    /* Sci-Fi Tactical Range Slider */
    input[type=range] {
      -webkit-appearance: none;
      background: transparent;
    }
    input[type=range]::-webkit-slider-runnable-track {
      height: 6px;
      border-radius: 999px;
      background: rgba(0, 243, 255, 0.2);
      border: 1px solid rgba(0, 243, 255, 0.4);
    }
    input[type=range]::-webkit-slider-thumb {
      -webkit-appearance: none;
      height: 18px;
      width: 18px;
      border-radius: 50%;
      background: #04070d;
      border: 2px solid #00f3ff;
      box-shadow: 0 0 12px #00f3ff;
      margin-top: -7px;
      cursor: pointer;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    input[type=range]::-webkit-slider-thumb:hover {
      transform: scale(1.18);
      box-shadow: 0 0 18px #ffb703;
      border-color: #ffb703;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col selection:bg-cyan-500/30 selection:text-cyan-200">

  <!-- Futuristic Tactical HUD Top Header -->
  <header class="border-b border-cyan-500/30 bg-[#050a14]/90 backdrop-blur-md sticky top-0 z-30 shadow-[0_4px_25px_rgba(0,243,255,0.08)]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 py-3.5 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
      <div class="flex items-center gap-3.5">
        <!-- SolarSync 360 Orbital Sun SVG Emblem -->
        <div class="shrink-0 w-12 h-12 sm:w-14 sm:h-14 rounded-2xl bg-[#090d14] border border-cyan-500/35 shadow-[0_0_18px_rgba(255,183,3,0.18)] flex items-center justify-center p-1">
          <svg viewBox="0 0 120 120" class="w-full h-full" xmlns="http://www.w3.org/2000/svg" aria-label="SolarSync 360 Logo">
            <defs>
              <linearGradient id="solarOrbitGrad" x1="15%" y1="85%" x2="85%" y2="15%">
                <stop offset="0%" stop-color="#f59e0b" />
                <stop offset="50%" stop-color="#fbbf24" />
                <stop offset="100%" stop-color="#ff9e00" />
              </linearGradient>
              <filter id="sunGlow" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="2.5" result="blur" />
                <feMerge>
                  <feMergeNode in="blur" />
                  <feMergeNode in="SourceGraphic" />
                </feMerge>
              </filter>
            </defs>
            <!-- Left & Right Horizontal Horizon Tick Marks -->
            <line x1="12" y1="60" x2="21" y2="60" stroke="#64748b" stroke-width="2.2" stroke-linecap="round" />
            <line x1="99" y1="60" x2="108" y2="60" stroke="#64748b" stroke-width="2.2" stroke-linecap="round" />
            <!-- Tilted Slate-Grey Perpendicular Orbital Ellipse -->
            <ellipse cx="60" cy="60" rx="18" ry="44" transform="rotate(-34 60 60)" fill="none" stroke="#334155" stroke-width="2.2" />
            <!-- Subtle Inner Concentric Ring -->
            <circle cx="60" cy="60" r="19" fill="none" stroke="#fbbf24" stroke-opacity="0.22" stroke-width="1" />
            <!-- Tilted Orange-Amber Solar Orbital Ellipse -->
            <ellipse cx="60" cy="60" rx="46" ry="18" transform="rotate(-34 60 60)" fill="none" stroke="url(#solarOrbitGrad)" stroke-width="3.2" />
            <!-- Bright Yellow Sun Core -->
            <circle cx="60" cy="60" r="12.5" fill="#fcd34d" filter="url(#sunGlow)" />
            <!-- Glowing Yellow Planet Node on Upper-Right Amber Orbit -->
            <circle cx="96" cy="36" r="3.8" fill="#fde047" filter="url(#sunGlow)" />
            <!-- Silver-Blue Satellite Dot on Lower-Left Slate Orbit -->
            <circle cx="43" cy="96" r="2.6" fill="#94a3b8" />
          </svg>
        </div>

        <div>
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="font-hud text-[10px] sm:text-xs font-extrabold tracking-widest uppercase px-2.5 py-0.5 rounded bg-amber-500/15 text-[#ffb703] border border-[#ffb703]/50 shadow-[0_0_10px_rgba(255,183,3,0.2)]">
              SOLARSYNC 360
            </span>
            <span class="font-hud text-[10px] sm:text-xs font-bold tracking-widest uppercase px-2.5 py-0.5 rounded bg-cyan-500/15 text-[#00f3ff] border border-[#00f3ff]/50 shadow-[0_0_10px_rgba(0,243,255,0.25)]">
              INNOSAI 1.0 // DUAL-AXIS RTC SOLAR TRACKER
            </span>
          </div>
          <h1 class="font-hud text-base sm:text-xl lg:text-2xl font-extrabold tracking-wide text-white glow-cyan">
            TIME-BASED DUAL-AXIS SOLAR TRACKER
          </h1>
        </div>
      </div>

      <!-- HUD Navigation Deck -->
      <nav class="flex flex-wrap gap-1.5 bg-[#03060c] p-1.5 rounded-xl border border-cyan-500/30 self-start lg:self-center">
        <button onclick="switchTab('sim')" id="tab-btn-sim"
          class="font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all bg-cyan-500/20 text-[#00f3ff] border border-[#00f3ff]/60 shadow-[0_0_12px_rgba(0,243,255,0.25)]">
          01 // LIVE 3D HUD SIM
        </button>
        <button onclick="switchTab('physics')" id="tab-btn-physics"
          class="font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all text-slate-400 hover:text-cyan-200 hover:bg-cyan-500/10 border border-transparent">
          02 // PHYSICS &amp; MATH
        </button>
        <button onclick="switchTab('circuit')" id="tab-btn-circuit"
          class="font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all text-slate-400 hover:text-cyan-200 hover:bg-cyan-500/10 border border-transparent">
          03 // HARDWARE &amp; WIRING
        </button>
        <button onclick="switchTab('benchmark')" id="tab-btn-benchmark"
          class="font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all text-slate-400 hover:text-cyan-200 hover:bg-cyan-500/10 border border-transparent">
          04 // NET ENERGY BENCHMARK
        </button>
      </nav>
    </div>
  </header>

  <!-- Main Command Console -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-5">

    <!-- ===================================================================== -->
    <!-- TAB 01: LIVE 3D HOLOGRAPHIC SIMULATION & EMBEDDED TELEMETRY HUD       -->
    <!-- ===================================================================== -->
    <section id="tab-sim" class="space-y-4">

      <!-- Command Deck Control Bar -->
      <div class="hud-panel rounded-2xl p-3.5 sm:p-4 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        
        <!-- Play/Pause & Exhibition Speed Selectors -->
        <div class="flex flex-wrap items-center gap-2.5">
          <button id="playPauseBtn" onclick="togglePlay()"
            class="font-hud flex items-center gap-2 bg-cyan-500/20 hover:bg-cyan-500/30 text-[#00f3ff] border border-[#00f3ff]/60 font-bold px-4 py-2 rounded-xl text-xs tracking-wider shadow-[0_0_12px_rgba(0,243,255,0.2)] transition">
            <span id="playIcon">⏸</span>
            <span id="playLabel">PAUSE</span>
          </button>

          <div class="flex flex-wrap items-center bg-[#03060c] p-1 rounded-xl border border-cyan-500/25 gap-1">
            <button onclick="setSpeed('step')" id="spd-step"
              class="font-mono-tech px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition text-slate-400 hover:text-cyan-200">
              10-MIN RTC STEP
            </button>
            <button onclick="setSpeed('sweep')" id="spd-sweep"
              class="font-mono-tech px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition bg-cyan-500/25 text-[#00f3ff] border border-[#00f3ff]/50">
              SMOOTH DAY SWEEP
            </button>
            <button onclick="setSpeed('jury')" id="spd-jury"
              class="font-mono-tech px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition text-slate-400 hover:text-amber-300">
              30s INNOSAI JURY DEMO
            </button>
          </div>
        </div>

        <!-- Celestial Solar Time Scrubber -->
        <div class="flex-1 flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-3 min-w-[260px]">
          <div class="flex items-center justify-between sm:justify-start gap-2">
            <span class="font-hud text-[11px] font-bold uppercase tracking-wider text-cyan-300/80">SOLAR CLOCK:</span>
            <span id="timeBadge" class="font-mono-tech text-xs sm:text-sm font-bold bg-amber-500/15 text-[#ffb703] px-2.5 py-0.5 rounded-lg border border-[#ffb703]/50 shadow-[0_0_10px_rgba(255,183,3,0.2)]">
              10:30 AM
            </span>
          </div>
          <input type="range" id="timeSlider" min="5.5" max="20.0" step="0.02" value="10.5"
            oninput="onManualTimeScrub(this.value)" class="flex-1 w-full" />
        </div>

        <!-- Atmospheric & Ghost Reference Toggles -->
        <div class="flex flex-wrap items-center gap-2.5">
          <button id="cloudBtn" onclick="toggleClouds()"
            class="font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-cyan-950/50 text-cyan-200 border-cyan-500/40 hover:border-cyan-400">
            <span id="cloudIcon">☀️</span>
            <span id="cloudText">TRIGGER CLOUD COVER</span>
          </button>

          <button id="ghostBtn" onclick="toggleGhostFixed()"
            class="font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-amber-500/15 text-[#ffb703] border-[#ffb703]/50">
            <span>📐</span>
            <span id="ghostText">FIXED 13° GHOST: ON</span>
          </button>
        </div>
      </div>

      <!-- Tracking Architecture Mode Cards -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
        <button onclick="setTrackerMode('rtc')" id="mode-rtc"
          class="text-left p-3.5 rounded-2xl border-2 border-[#00f3ff] bg-[#071324]/90 shadow-[0_0_20px_rgba(0,243,255,0.18)] transition relative">
          <div class="flex items-center justify-between mb-1">
            <span class="font-hud text-[10px] font-extrabold uppercase tracking-widest text-[#00f3ff]">PROPOSED ARCHITECTURE (OURS)</span>
            <span class="font-mono-tech text-[11px] font-bold bg-emerald-500/20 text-[#00ff88] border border-[#00ff88]/50 px-2 py-0.5 rounded-full">+27.9% NET GAIN</span>
          </div>
          <div class="font-hud font-bold text-sm text-white">TIME-BASED DS3231 RTC TRACKER</div>
          <p class="text-xs text-slate-300 mt-1">Deterministic astronomical path + 10-min PWM detach. 100% immune to clouds; 0.026 Wh/day servo drain.</p>
        </button>

        <button onclick="setTrackerMode('ldr')" id="mode-ldr"
          class="text-left p-3.5 rounded-2xl border border-slate-700/80 bg-[#070d19]/75 hover:border-rose-500/60 transition">
          <div class="flex items-center justify-between mb-1">
            <span class="font-hud text-[10px] font-bold uppercase tracking-widest text-[#ff2a5f]">OPTICAL FEEDBACK BASELINE</span>
            <span class="font-mono-tech text-[11px] font-bold bg-rose-500/20 text-[#ff2a5f] border border-[#ff2a5f]/50 px-2 py-0.5 rounded-full">CLOUD HUNTING RISK</span>
          </div>
          <div class="font-hud font-bold text-sm text-slate-200">CONVENTIONAL 4-LDR SENSOR TRACKER</div>
          <p class="text-xs text-slate-400 mt-1">Oscillates erratically under passing clouds &amp; burns ~2.40 Wh/day holding continuous servo PWM.</p>
        </button>

        <button onclick="setTrackerMode('fixed')" id="mode-fixed"
          class="text-left p-3.5 rounded-2xl border border-slate-700/80 bg-[#070d19]/75 hover:border-amber-500/60 transition">
          <div class="flex items-center justify-between mb-1">
            <span class="font-hud text-[10px] font-bold uppercase tracking-widest text-slate-400">STATIC REFERENCE</span>
            <span class="font-mono-tech text-[11px] font-bold bg-slate-800 text-slate-300 border border-slate-600 px-2 py-0.5 rounded-full">0.0% GAIN (23.68 Wh)</span>
          </div>
          <div class="font-hud font-bold text-sm text-slate-200">STATIC FIXED PANEL (13° SOUTH)</div>
          <p class="text-xs text-slate-400 mt-1">Locked at Chennai latitude (13°). Suffers 25%–50% morning/evening cosine incidence loss.</p>
        </button>
      </div>

      <!-- Main Split Viewport: Left = 3D Holographic Canvas | Right = Embedded LCD & Physics Telemetry -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-4">

        <!-- Left 7 Columns: 3D Holographic Viewport -->
        <div class="lg:col-span-7 hud-panel rounded-2xl overflow-hidden flex flex-col">
          <div class="px-4 py-2.5 bg-[#050b16] border-b border-cyan-500/25 flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="w-2.5 h-2.5 rounded-full bg-[#00f3ff] animate-ping"></span>
              <span class="font-hud text-[11px] font-bold uppercase tracking-widest text-[#00f3ff]">
                HOLOGRAPHIC 3D KINEMATICS &amp; CELESTIAL ARC
              </span>
            </div>
            <!-- Live Servo PWM Detachment Pill -->
            <div id="pwmBadge" class="font-mono-tech text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-[#00ff88] border border-[#00ff88]/50">
              PWM DETACHED // 0 mA IDLE HOLD
            </div>
          </div>

          <div class="relative w-full flex-1 min-h-[400px] sm:min-h-[450px]" id="canvasWrapper">
            <canvas id="simCanvas" class="w-full h-full block"></canvas>

            <!-- Tactical HUD Corner Coordinates -->
            <div class="absolute top-3 right-3 text-right pointer-events-none font-mono-tech text-[10px] text-cyan-400/75 leading-tight">
              <div>LAT: 13.0827° N</div>
              <div>LON: 80.2707° E</div>
              <div>LOC: CHENNAI // IN</div>
            </div>

            <!-- Floating Holographic Legend -->
            <div class="absolute bottom-3 left-3 right-3 flex flex-wrap items-center justify-between gap-2 bg-[#040812]/90 backdrop-blur-md px-3 py-2 rounded-xl border border-cyan-500/30 text-[11px] font-mono-tech text-slate-300">
              <div class="flex flex-wrap items-center gap-3">
                <span class="flex items-center gap-1.5"><span class="w-3 h-1 bg-[#ffb703] inline-block shadow-[0_0_6px_#ffb703]"></span> Normal Vector</span>
                <span class="flex items-center gap-1.5"><span class="w-3 h-1 bg-[#00f3ff] inline-block shadow-[0_0_6px_#00f3ff]"></span> Azimuth Axis (D9)</span>
                <span class="flex items-center gap-1.5"><span class="w-3 h-1 bg-[#00ff88] inline-block shadow-[0_0_6px_#00ff88]"></span> Elevation Axis (D10)</span>
                <span class="flex items-center gap-1.5"><span class="w-3 h-1 border border-dashed border-amber-400/70 inline-block"></span> Fixed 13° Ghost</span>
              </div>
              <span class="text-[#00f3ff] font-bold">6V • 5W PV</span>
            </div>
          </div>
        </div>

        <!-- Right 5 Columns: Virtual 16x2 I2C LCD, Live Physics Readouts & Real-Time Curve -->
        <div class="lg:col-span-5 flex flex-col gap-4">

          <!-- Virtual 16x2 I2C LCD Telemetry Module -->
          <div class="lcd-bezel rounded-2xl p-4 relative">
            <div class="flex items-center justify-between mb-2">
              <span class="font-hud text-[10px] sm:text-[11px] font-bold uppercase tracking-widest text-[#00f3ff] flex items-center gap-1.5">
                <span class="w-2 h-2 rounded-full bg-[#00ff88] shadow-[0_0_8px_#00ff88]"></span>
                16×2 I2C LCD + INA219 TELEMETRY
              </span>
              <span id="opStateLabel" class="font-mono-tech text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-500/20 text-[#00ff88] border border-[#00ff88]/50">
                RTC TRACKING
              </span>
            </div>
            <div class="lcd-screen rounded-xl p-3.5 font-mono-tech text-sm sm:text-base tracking-wider select-none relative overflow-hidden">
              <div class="scanlines absolute inset-0 pointer-events-none"></div>
              <div id="lcdLine1" class="whitespace-pre relative z-10">V:5.82V A:0.74A </div>
              <div id="lcdLine2" class="whitespace-pre mt-1 relative z-10">10:30 A:072 E:075</div>
            </div>
            <div class="mt-2 flex items-center justify-between font-mono-tech text-[10px] text-cyan-300/70">
              <span>BUS: I2C (A4/A5) • DS3231 (0x68)</span>
              <span>PWM: D9 (AZ) • D10 (EL)</span>
            </div>
          </div>

          <!-- Live Physics & Lambert's Cosine Law Metrics -->
          <div class="hud-panel rounded-2xl p-4 space-y-3 flex-1 flex flex-col justify-between">
            <div class="flex items-center justify-between border-b border-cyan-500/20 pb-2">
              <h2 class="font-hud text-xs font-extrabold uppercase tracking-wider text-[#00f3ff]">
                LAMBERT'S COSINE LAW TELEMETRY
              </h2>
              <span class="font-mono-tech text-[11px] font-bold text-[#ffb703]">I_eff = I_0 · cos(θ)</span>
            </div>

            <div class="grid grid-cols-2 gap-2.5">
              <div class="bg-[#040812]/90 p-3 rounded-xl border border-cyan-500/25">
                <div class="text-[11px] font-semibold text-cyan-300/80 uppercase">Incidence Error (θ)</div>
                <div class="flex items-baseline gap-2 mt-0.5">
                  <span id="statIncidence" class="text-lg font-extrabold text-[#00f3ff] font-mono-tech glow-cyan">0.8°</span>
                  <span id="statCosFactor" class="text-xs font-bold text-[#00ff88]">cos = 1.00</span>
                </div>
                <div id="statFixedAngle" class="font-mono-tech text-[10px] text-slate-400 mt-0.5">Fixed 13°: 34.2° (0.83)</div>
              </div>

              <div class="bg-[#040812]/90 p-3 rounded-xl border border-amber-500/30">
                <div class="text-[11px] font-semibold text-amber-300/90 uppercase">Harvested Power</div>
                <div class="flex items-baseline gap-2 mt-0.5">
                  <span id="statPowerW" class="text-lg font-extrabold text-[#ffb703] font-mono-tech glow-amber">4.28 W</span>
                  <span id="statGainPct" class="text-xs font-bold text-[#00ff88]">+20.6%</span>
                </div>
                <div id="statFixedPowerW" class="font-mono-tech text-[10px] text-slate-400 mt-0.5">Fixed Baseline: 3.55 W</div>
              </div>

              <div class="bg-[#040812]/90 p-3 rounded-xl border border-emerald-500/25">
                <div class="text-[11px] font-semibold text-emerald-300/80 uppercase">Servo Parasitic Drain</div>
                <div class="flex items-baseline gap-2 mt-0.5">
                  <span id="statDrain" class="text-base font-extrabold text-[#00ff88] font-mono-tech glow-emerald">0.026 Wh/d</span>
                </div>
                <div id="statDrainNote" class="font-mono-tech text-[10px] text-slate-400 mt-0.5">-98.9% vs Continuous LDR</div>
              </div>

              <div class="bg-[#040812]/90 p-3 rounded-xl border border-cyan-500/25">
                <div class="text-[11px] font-semibold text-cyan-300/80 uppercase">Net Daily Yield</div>
                <div class="flex items-baseline gap-2 mt-0.5">
                  <span id="statNetWh" class="text-base font-extrabold text-white font-mono-tech">30.29 Wh</span>
                </div>
                <div class="font-mono-tech text-[10px] text-[#00ff88] mt-0.5">Fixed: 23.68 Wh (+6.61 Wh)</div>
              </div>
            </div>

            <!-- Live Power Curve Mini-Oscilloscope -->
            <div class="pt-1">
              <div class="flex items-center justify-between font-mono-tech text-[10px] text-slate-400 mb-1">
                <span>SOLAR IRRADIANCE CURVE (06:00 – 18:00)</span>
                <span class="flex items-center gap-2.5">
                  <span class="inline-flex items-center gap-1 text-[#ffb703]"><span class="w-2 h-2 rounded-full bg-[#ffb703]"></span>ACTIVE</span>
                  <span class="inline-flex items-center gap-1 text-[#00f3ff]"><span class="w-2 h-2 rounded-full bg-[#00f3ff]"></span>FIXED 13°</span>
                </span>
              </div>
              <div class="w-full h-32 bg-[#03060c] rounded-xl border border-cyan-500/30 overflow-hidden">
                <canvas id="chartCanvas" class="w-full h-full block"></canvas>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB 02: PHYSICS & MATHEMATICAL MODELING                               -->
    <!-- ===================================================================== -->
    <section id="tab-physics" class="hidden space-y-5">
      <div class="hud-panel rounded-2xl p-6">
        <div class="max-w-3xl">
          <span class="font-hud text-xs font-extrabold uppercase tracking-widest text-[#ffb703]">24BSPH101 // ENGINEERING PHYSICS FOUNDATION</span>
          <h2 class="font-hud text-xl sm:text-2xl font-extrabold text-white glow-cyan mt-1">
            Astronomical Trajectory &amp; Lambert's Cosine Law Optimization
          </h2>
          <p class="text-sm text-slate-300 mt-2 leading-relaxed">
            Optical LDR trackers fail in outdoor environments because diffuse cloud scattering induces servo oscillations ("cloud hunting") while continuous PWM holding drains up to <strong class="text-[#ff2a5f]">2.40 Wh/day</strong>. By replacing optical sensors with a temperature-compensated <strong class="text-[#00f3ff]">DS3231 Real-Time Clock (±2 ppm)</strong>, our system computes exact solar coordinates deterministically.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
          <div class="p-5 rounded-2xl bg-[#040812]/90 border border-cyan-500/30">
            <div class="flex items-center gap-3 mb-2">
              <span class="font-hud w-8 h-8 rounded-lg bg-cyan-500/20 border border-[#00f3ff] text-[#00f3ff] font-bold flex items-center justify-center text-xs">01</span>
              <h3 class="font-hud font-bold text-sm text-[#00f3ff]">LAMBERT'S COSINE LAW &amp; 10-MIN STEPPING</h3>
            </div>
            <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
              Effective irradiance on a PV surface follows <code class="text-[#ffb703]">I_eff = I_direct · cos(θ)</code>. Because Earth rotates 15°/hour, the Sun shifts just <strong class="text-white">2.5° every 10 minutes</strong>. Since <code class="text-[#00ff88]">cos(2.5°) = 0.9990</code>, discrete 10-minute updates capture <strong class="text-[#00ff88]">99.9%</strong> of continuous-tracking energy while cutting actuator duty cycle by <strong class="text-[#00ff88]">98.3%</strong>.
            </p>
          </div>

          <div class="p-5 rounded-2xl bg-[#040812]/90 border border-amber-500/30">
            <div class="flex items-center gap-3 mb-2">
              <span class="font-hud w-8 h-8 rounded-lg bg-amber-500/20 border border-[#ffb703] text-[#ffb703] font-bold flex items-center justify-center text-xs">02</span>
              <h3 class="font-hud font-bold text-sm text-[#ffb703]">DUAL-AXIS KINEMATIC EQUATIONS</h3>
            </div>
            <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
              Across the active daylight window (<code class="text-cyan-300">06:00 – 18:00</code>), normalized solar day progress <code class="text-cyan-300">p = (t - 6.0) / 12.0</code> drives both orthogonal axes:
              <br>• <strong class="text-[#00f3ff]">Azimuth (D9):</strong> <code class="text-slate-200">γ(p) = 20° + p · (160° - 20°)</code> (East → West)
              <br>• <strong class="text-[#00ff88]">Elevation (D10):</strong> <code class="text-slate-200">α(p) = 20° + sin(p · π) · (80° - 20°)</code>
            </p>
          </div>

          <div class="p-5 rounded-2xl bg-[#040812]/90 border border-emerald-500/30">
            <div class="flex items-center gap-3 mb-2">
              <span class="font-hud w-8 h-8 rounded-lg bg-emerald-500/20 border border-[#00ff88] text-[#00ff88] font-bold flex items-center justify-center text-xs">03</span>
              <h3 class="font-hud font-bold text-sm text-[#00ff88]">PWM DETACHMENT &amp; CoG TORQUE BALANCE</h3>
            </div>
            <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
              After each 10-minute step (<code class="text-cyan-300">600 ms</code> actuation), firmware invokes <code class="text-[#00ff88]">servo.detach()</code>. By mounting the solar panel's <strong class="text-white">Center of Gravity (CoG)</strong> directly over the elevation pivot (<code class="text-amber-300">τ = m·g·d ≈ 0</code>), internal metal gear friction holds the panel rigid with <strong class="text-[#00ff88]">0 mA idle current</strong>.
            </p>
          </div>

          <div class="p-5 rounded-2xl bg-[#040812]/90 border border-rose-500/30">
            <div class="flex items-center gap-3 mb-2">
              <span class="font-hud w-8 h-8 rounded-lg bg-rose-500/20 border border-[#ff2a5f] text-[#ff2a5f] font-bold flex items-center justify-center text-xs">04</span>
              <h3 class="font-hud font-bold text-sm text-[#ff2a5f]">ANTI-TANGLE NIGHT STOW &amp; ISOLATED RAIL</h3>
            </div>
            <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
              After 18:00, the azimuth axis unwinds back to <code class="text-cyan-300">20° East</code> so wiring harnesses never twist. Meanwhile, a dedicated <strong class="text-[#ff2a5f]">5–6V, 3A external supply</strong> isolates MG996R stall currents from the Arduino Uno 5V logic rail via a shared common ground.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB 03: HARDWARE SCHEMATIC & UNIFIED BILL OF MATERIALS                -->
    <!-- ===================================================================== -->
    <section id="tab-circuit" class="hidden space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">

        <!-- Interactive Holographic Circuit Schematic -->
        <div class="lg:col-span-7 hud-panel rounded-2xl p-4 flex flex-col">
          <div class="flex items-center justify-between mb-3">
            <div>
              <h2 class="font-hud text-sm sm:text-base font-extrabold text-[#00f3ff]">
                HARDWARE ARCHITECTURE &amp; COMMON-GROUND RAIL
              </h2>
              <p class="font-mono-tech text-xs text-slate-400">Shared I2C Bus (A4/A5) + Isolated 3A Servo Supply</p>
            </div>
            <span class="font-mono-tech text-[11px] font-bold bg-emerald-500/15 text-[#00ff88] px-2.5 py-1 rounded-full border border-[#00ff88]/50">
              ZERO LDR SENSORS
            </span>
          </div>
          <div class="w-full h-[370px] sm:h-[410px] bg-[#03060c] rounded-xl border border-cyan-500/30 overflow-hidden">
            <canvas id="circuitCanvas" class="w-full h-full block"></canvas>
          </div>
        </div>

        <!-- Pin Matrix & Unified BOM -->
        <div class="lg:col-span-5 space-y-4">
          <div class="hud-panel rounded-2xl p-4">
            <h3 class="font-hud text-xs font-extrabold text-[#00f3ff] uppercase tracking-wider mb-2.5">
              PIN-TO-PIN INTERFACE MATRIX
            </h3>
            <div class="overflow-x-auto">
              <table class="w-full text-left text-xs border-collapse">
                <thead>
                  <tr class="bg-cyan-500/10 text-cyan-300 border-b border-cyan-500/30 font-hud text-[10px]">
                    <th class="p-2">MODULE</th>
                    <th class="p-2">PIN</th>
                    <th class="p-2">TARGET BUS</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-800 font-mono-tech text-[11px]">
                  <tr><td class="p-2 text-slate-200">DS3231 RTC (0x68)</td><td class="p-2 text-slate-400">SDA / SCL</td><td class="p-2 text-[#00f3ff]">Arduino A4 / A5</td></tr>
                  <tr><td class="p-2 text-slate-200">16×2 I2C LCD (0x27)</td><td class="p-2 text-slate-400">SDA / SCL</td><td class="p-2 text-[#00f3ff]">Arduino A4 / A5</td></tr>
                  <tr><td class="p-2 text-slate-200">INA219 Sensor (0x40)</td><td class="p-2 text-slate-400">SDA / SCL</td><td class="p-2 text-[#00f3ff]">Arduino A4 / A5</td></tr>
                  <tr><td class="p-2 text-slate-200">Azimuth MG996R</td><td class="p-2 text-slate-400">Signal</td><td class="p-2 text-[#ffb703]">Arduino D9 (PWM)</td></tr>
                  <tr><td class="p-2 text-slate-200">Elevation MG996R</td><td class="p-2 text-slate-400">Signal</td><td class="p-2 text-[#00ff88]">Arduino D10 (PWM)</td></tr>
                  <tr><td class="p-2 text-slate-200">External Power Rail</td><td class="p-2 text-slate-400">V+ / GND</td><td class="p-2 text-[#ff2a5f]">5–6V 3A + Common GND</td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="hud-panel rounded-2xl p-4">
            <div class="flex items-center justify-between mb-2.5">
              <h3 class="font-hud text-xs font-extrabold text-[#ffb703] uppercase tracking-wider">PROTOTYPE BILL OF MATERIALS</h3>
              <span class="font-mono-tech text-xs font-extrabold bg-emerald-500/20 text-[#00ff88] border border-[#00ff88]/50 px-2.5 py-0.5 rounded-full">
                TOTAL: ₹2,915
              </span>
            </div>
            <ul class="space-y-1.5 text-xs text-slate-300 font-mono-tech text-[11px]">
              <li class="flex justify-between py-1 border-b border-slate-800"><span>01. Arduino Uno R3 ATmega328P</span><span class="text-cyan-300 font-bold">₹550</span></li>
              <li class="flex justify-between py-1 border-b border-slate-800"><span>02. DS3231 TCXO RTC + CR2032</span><span class="text-cyan-300 font-bold">₹220</span></li>
              <li class="flex justify-between py-1 border-b border-slate-800"><span>03. Dual MG996R Metal-Gear Servos</span><span class="text-cyan-300 font-bold">₹550</span></li>
              <li class="flex justify-between py-1 border-b border-slate-800"><span>04. 6V, 5W Monocrystalline PV Panel</span><span class="text-cyan-300 font-bold">₹650</span></li>
              <li class="flex justify-between py-1 border-b border-slate-800"><span>05. Regulated 5–6V, 3A DC Supply</span><span class="text-cyan-300 font-bold">₹450</span></li>
              <li class="flex justify-between py-1"><span>06. 16×2 I2C LCD + INA219 + Wires</span><span class="text-cyan-300 font-bold">₹495</span></li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB 04: NET ENERGY BENCHMARK & COMPARATIVE DATA                       -->
    <!-- ===================================================================== -->
    <section id="tab-benchmark" class="hidden space-y-5">
      <div class="hud-panel rounded-2xl p-6 space-y-6">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-cyan-500/20 pb-4">
          <div>
            <span class="font-hud text-xs font-extrabold uppercase tracking-widest text-[#00ff88]">EXPERIMENTAL &amp; ANALYTICAL EVALUATION</span>
            <h2 class="font-hud text-xl sm:text-2xl font-extrabold text-white glow-cyan mt-1">
              Net Daily Energy Yield Benchmark (8-Hour Solar Window)
            </h2>
          </div>
          <div class="bg-emerald-500/15 border border-[#00ff88]/50 px-4 py-2 rounded-xl text-right">
            <div class="font-hud text-[10px] text-[#00ff88] uppercase">NET RETENTION EFFICIENCY</div>
            <div class="font-mono-tech text-xl font-extrabold text-white">99.6% <span class="text-xs text-[#00ff88]">(+6.61 Wh/day)</span></div>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 items-center">
          <!-- Neon Bar Chart Canvas -->
          <div class="lg:col-span-6 bg-[#03060c] rounded-2xl border border-cyan-500/30 p-4">
            <div class="font-hud text-xs font-bold text-cyan-300 mb-2">GROSS HARVEST vs. PARASITIC SERVO DRAIN (Wh/DAY)</div>
            <div class="w-full h-64">
              <canvas id="benchmarkCanvas" class="w-full h-full block"></canvas>
            </div>
          </div>

          <!-- Detailed Comparative Matrix -->
          <div class="lg:col-span-6 overflow-x-auto rounded-2xl border border-cyan-500/30">
            <table class="w-full text-left border-collapse text-xs sm:text-sm">
              <thead>
                <tr class="bg-cyan-950/80 text-[#00f3ff] font-hud text-[11px] border-b border-cyan-500/30">
                  <th class="p-3">METRIC</th>
                  <th class="p-3">FIXED 13° S</th>
                  <th class="p-3">4-LDR TRACKER</th>
                  <th class="p-3 text-[#00ff88]">RTC TRACKER (OURS)</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-800 bg-[#040812]/90 font-mono-tech text-xs">
                <tr>
                  <td class="p-3 font-sans font-semibold text-slate-300">Avg. Output Power</td>
                  <td class="p-3 text-slate-400">2.96 W</td>
                  <td class="p-3 text-slate-300">3.79 W</td>
                  <td class="p-3 text-[#ffb703] font-bold">3.79 W</td>
                </tr>
                <tr>
                  <td class="p-3 font-sans font-semibold text-slate-300">Gross Daily Harvest</td>
                  <td class="p-3 text-slate-400">23.68 Wh</td>
                  <td class="p-3 text-slate-300">30.32 Wh</td>
                  <td class="p-3 text-[#00f3ff] font-bold">30.32 Wh</td>
                </tr>
                <tr>
                  <td class="p-3 font-sans font-semibold text-slate-300">Servo Parasitic Drain</td>
                  <td class="p-3 text-slate-400">0.000 Wh</td>
                  <td class="p-3 text-[#ff2a5f] font-bold">-2.400 Wh</td>
                  <td class="p-3 text-[#00ff88] font-bold">-0.026 Wh</td>
                </tr>
                <tr class="bg-cyan-500/10">
                  <td class="p-3 font-sans font-bold text-white">Net Usable Energy</td>
                  <td class="p-3 text-slate-300">23.68 Wh</td>
                  <td class="p-3 text-amber-300">27.92 Wh</td>
                  <td class="p-3 text-[#00ff88] font-extrabold text-sm">30.29 Wh</td>
                </tr>
                <tr>
                  <td class="p-3 font-sans font-semibold text-slate-300">Net Gain vs. Fixed</td>
                  <td class="p-3 text-slate-400">0.0% (Base)</td>
                  <td class="p-3 text-amber-300">+17.9%</td>
                  <td class="p-3 text-[#00ff88] font-extrabold">+27.9%</td>
                </tr>
                <tr>
                  <td class="p-3 font-sans font-semibold text-slate-300">Cloud Cover Stability</td>
                  <td class="p-3 text-slate-400">Static</td>
                  <td class="p-3 text-[#ff2a5f]">Erratic Hunting</td>
                  <td class="p-3 text-[#00ff88] font-bold">100% Locked</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

  </main>

  <script>
    // =========================================================================
    // SIMULATION STATE & CONFIGURATION
    // =========================================================================
    const state = {
      simHour: 10.5,          // 5.5 (05:30) to 20.0 (20:00)
      isPlaying: true,
      speedMode: 'sweep',     // 'step' (10-min RTC), 'sweep' (smooth), 'jury' (30s InnoSAI demo)
      trackerMode: 'rtc',     // 'rtc' (Ours), 'ldr' (Conventional 4-LDR), 'fixed' (13 deg South)
      cloudCover: false,
      showFixedGhost: true,
      juryTimer: 0,
      lastRtcStepHour: -1,
      pwmPulseTimer: 0,
      clouds: [
        { x: 0.18, y: 0.17, r: 36, speed: 0.018 },
        { x: 0.56, y: 0.13, r: 44, speed: 0.014 },
        { x: 0.84, y: 0.21, r: 32, speed: 0.022 }
      ],
      animTime: 0
    };

    const AZ_MIN = 20, AZ_MAX = 160;
    const EL_MIN = 20, EL_MAX = 80;
    const FIXED_TILT_DEG = 13;

    // =========================================================================
    // NAVIGATION & CONTROL HANDLERS
    // =========================================================================
    function switchTab(tabId) {
      ['sim', 'physics', 'circuit', 'benchmark'].forEach(id => {
        document.getElementById(`tab-${id}`).classList.add('hidden');
        const btn = document.getElementById(`tab-btn-${id}`);
        btn.className = "font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all text-slate-400 hover:text-cyan-200 hover:bg-cyan-500/10 border border-transparent";
      });
      document.getElementById(`tab-${tabId}`).classList.remove('hidden');
      const activeBtn = document.getElementById(`tab-btn-${tabId}`);
      activeBtn.className = "font-hud px-3 py-2 rounded-lg text-[11px] sm:text-xs font-bold tracking-wider transition-all bg-cyan-500/20 text-[#00f3ff] border border-[#00f3ff]/60 shadow-[0_0_12px_rgba(0,243,255,0.25)]";

      if (tabId === 'circuit') drawCircuitDiagram();
      if (tabId === 'benchmark') drawBenchmarkBarChart();
      if (tabId === 'sim') resizeCanvases();
    }

    function togglePlay() {
      state.isPlaying = !state.isPlaying;
      document.getElementById('playIcon').textContent = state.isPlaying ? '⏸' : '▶️';
      document.getElementById('playLabel').textContent = state.isPlaying ? 'PAUSE' : 'RESUME';
    }

    function setSpeed(mode) {
      state.speedMode = mode;
      ['step', 'sweep', 'jury'].forEach(m => {
        const el = document.getElementById(`spd-${m}`);
        if (m === mode) {
          el.className = "font-mono-tech px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition bg-cyan-500/25 text-[#00f3ff] border border-[#00f3ff]/50";
        } else {
          el.className = "font-mono-tech px-2.5 py-1.5 rounded-lg text-[11px] font-bold transition text-slate-400 hover:text-cyan-200";
        }
      });
      if (mode === 'jury') {
        state.juryTimer = 0;
        state.isPlaying = true;
        document.getElementById('playIcon').textContent = '⏸';
        document.getElementById('playLabel').textContent = 'PAUSE';
      }
    }

    function onManualTimeScrub(val) {
      state.simHour = parseFloat(val);
      if (state.speedMode === 'jury') setSpeed('sweep');
      state.pwmPulseTimer = 0.55;
    }

    function toggleClouds() {
      state.cloudCover = !state.cloudCover;
      const btn = document.getElementById('cloudBtn');
      const icon = document.getElementById('cloudIcon');
      const txt = document.getElementById('cloudText');
      if (state.cloudCover) {
        btn.className = "font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-rose-500/20 text-[#ff2a5f] border-[#ff2a5f]/60 shadow-[0_0_14px_rgba(255,42,95,0.25)]";
        icon.textContent = "⛈️";
        txt.textContent = "CLOUD COVER: ACTIVE";
      } else {
        btn.className = "font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-cyan-950/50 text-cyan-200 border-cyan-500/40 hover:border-cyan-400";
        icon.textContent = "☀️";
        txt.textContent = "TRIGGER CLOUD COVER";
      }
    }

    function toggleGhostFixed() {
      state.showFixedGhost = !state.showFixedGhost;
      const btn = document.getElementById('ghostBtn');
      const txt = document.getElementById('ghostText');
      if (state.showFixedGhost) {
        btn.className = "font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-amber-500/15 text-[#ffb703] border-[#ffb703]/50";
        txt.textContent = "FIXED 13° GHOST: ON";
      } else {
        btn.className = "font-mono-tech flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border transition bg-slate-900 text-slate-400 border-slate-700";
        txt.textContent = "FIXED 13° GHOST: OFF";
      }
    }

    function setTrackerMode(mode) {
      state.trackerMode = mode;
      ['rtc', 'ldr', 'fixed'].forEach(m => {
        const card = document.getElementById(`mode-${m}`);
        if (m === mode) {
          const borderCol = m === 'rtc' ? 'border-[#00f3ff] shadow-[0_0_20px_rgba(0,243,255,0.18)]'
                          : m === 'ldr' ? 'border-[#ff2a5f] shadow-[0_0_20px_rgba(255,42,95,0.18)]'
                          : 'border-[#ffb703] shadow-[0_0_20px_rgba(255,183,3,0.18)]';
          card.className = `text-left p-3.5 rounded-2xl border-2 ${borderCol} bg-[#071324]/90 transition relative`;
        } else {
          card.className = "text-left p-3.5 rounded-2xl border border-slate-700/80 bg-[#070d19]/75 hover:border-cyan-500/40 transition";
        }
      });
    }

    // =========================================================================
    // ASTRONOMICAL & KINEMATIC PHYSICS ENGINE
    // =========================================================================
    function computeSolarAndTrackerState() {
      let effectiveHour = state.simHour;
      let demoPhaseLabel = "";

      // 30-Second InnoSAI Jury Demo Routine (Anti-Tangle 180° Sweep + Full Sun Arc)
      if (state.speedMode === 'jury') {
        const t = state.juryTimer % 30;
        if (t < 8) {
          const p = t / 8;
          effectiveHour = 6.0 + p * 6.0;
          demoPhaseLabel = "1/3 MORNING->NOON";
        } else if (t < 16) {
          const p = (t - 8) / 8;
          effectiveHour = 12.0 + p * 6.0;
          demoPhaseLabel = "2/3 NOON->SUNSET ";
        } else if (t < 26) {
          const p = (t - 16) / 10;
          effectiveHour = 18.0 - p * 12.0;
          demoPhaseLabel = "3/3 NIGHT RESET  ";
        } else {
          effectiveHour = 6.0;
          demoPhaseLabel = "INNOSAI 1.0 DEMO ";
        }
      }

      const isDaylight = effectiveHour >= 6.0 && effectiveHour <= 18.0;
      const rawDayProgress = Math.max(0, Math.min(1, (effectiveHour - 6.0) / 12.0));
      const trueSunAz = AZ_MIN + rawDayProgress * (AZ_MAX - AZ_MIN);
      const trueSunEl = isDaylight ? (EL_MIN + Math.sin(rawDayProgress * Math.PI) * (EL_MAX - EL_MIN)) : 0;

      // Discrete 10-Min RTC Quantization
      let rtcEvalHour = effectiveHour;
      if (state.speedMode === 'step') {
        rtcEvalHour = Math.floor(effectiveHour * 6) / 6;
        if (Math.abs(rtcEvalHour - state.lastRtcStepHour) > 0.001) {
          state.lastRtcStepHour = rtcEvalHour;
          state.pwmPulseTimer = 0.65;
        }
      }

      let panelAz = 90;
      let panelEl = FIXED_TILT_DEG;
      let statusLabel = "RTC TRACKING";
      let pwmActive = false;

      if (state.trackerMode === 'fixed') {
        panelAz = 90;
        panelEl = FIXED_TILT_DEG;
        statusLabel = "FIXED 13° SOUTH";
        pwmActive = false;
      } else if (state.trackerMode === 'rtc') {
        if (state.speedMode === 'jury' && (state.juryTimer % 30) >= 16) {
          panelAz = Math.round(trueSunAz);
          panelEl = EL_MIN;
          statusLabel = (state.juryTimer % 30) < 26 ? "NIGHT STOW RESET" : "SUNRISE READY";
          pwmActive = (state.juryTimer % 30) < 26;
        } else if (rtcEvalHour >= 6.0 && rtcEvalHour <= 18.0) {
          const p = (rtcEvalHour - 6.0) / 12.0;
          panelAz = Math.round(AZ_MIN + p * (AZ_MAX - AZ_MIN));
          panelEl = Math.round(EL_MIN + Math.sin(p * Math.PI) * (EL_MAX - EL_MIN));
          statusLabel = "RTC TRACKING";
          pwmActive = state.speedMode === 'step' ? (state.pwmPulseTimer > 0) : state.isPlaying;
        } else {
          panelAz = AZ_MIN;
          panelEl = EL_MIN;
          statusLabel = "NIGHT STOW (EAST)";
          pwmActive = false;
        }
      } else if (state.trackerMode === 'ldr') {
        pwmActive = true;
        if (!isDaylight) {
          panelAz = 90;
          panelEl = 45;
          statusLabel = "LDR DARK DRIFT";
        } else if (state.cloudCover) {
          const huntAz = Math.sin(state.animTime * 6.2) * 32 + Math.cos(state.animTime * 10.5) * 16;
          const huntEl = Math.cos(state.animTime * 5.4) * 20;
          panelAz = Math.round(Math.max(AZ_MIN, Math.min(AZ_MAX, trueSunAz + huntAz)));
          panelEl = Math.round(Math.max(EL_MIN, Math.min(EL_MAX, trueSunEl + huntEl)));
          statusLabel = "CLOUD HUNTING!";
        } else {
          panelAz = Math.round(trueSunAz + Math.sin(state.animTime * 9) * 1.5);
          panelEl = Math.round(trueSunEl + Math.cos(state.animTime * 8) * 1.5);
          statusLabel = "LDR CONTINUOUS";
        }
      }

      // 3D Unit Vectors for Lambert's Cosine Law
      function getUnitVector(azDeg, elDeg) {
        const azRad = ((azDeg - 90) * Math.PI) / 180;
        const elRad = (elDeg * Math.PI) / 180;
        const cosEl = Math.cos(elRad);
        return {
          x: Math.sin(azRad) * cosEl,
          y: Math.sin(elRad),
          z: Math.cos(azRad) * cosEl
        };
      }

      const sunVec = getUnitVector(trueSunAz, trueSunEl);
      const panelVec = getUnitVector(panelAz, panelEl);
      const fixedVec = getUnitVector(90, FIXED_TILT_DEG);

      const dotActive = Math.max(0, sunVec.x * panelVec.x + sunVec.y * panelVec.y + sunVec.z * panelVec.z);
      const dotFixed = Math.max(0, sunVec.x * fixedVec.x + sunVec.y * fixedVec.y + sunVec.z * fixedVec.z);

      const incidenceDeg = isDaylight ? (Math.acos(Math.min(1, dotActive)) * 180 / Math.PI) : 90;
      const fixedIncidenceDeg = isDaylight ? (Math.acos(Math.min(1, dotFixed)) * 180 / Math.PI) : 90;

      // 6V, 5W Monocrystalline PV Electrical Model (INA219 Telemetry)
      const airMassFactor = isDaylight ? Math.pow(Math.sin(rawDayProgress * Math.PI), 0.35) : 0;
      const cloudAttenuation = state.cloudCover ? 0.42 : 1.0;
      const peakAvailableW = 4.65 * airMassFactor * cloudAttenuation;

      const activePowerW = isDaylight ? (peakAvailableW * dotActive) : 0;
      const fixedPowerW = isDaylight ? (peakAvailableW * dotFixed) : 0;

      // Realistic 6V PV Voltage & Current derivation for INA219 LCD display
      const busVoltage = isDaylight ? (5.25 + 0.72 * Math.pow(dotActive * cloudAttenuation, 0.3)) : 0.00;
      const currentAmps = busVoltage > 0.1 ? (activePowerW / busVoltage) : 0.00;

      return {
        effectiveHour,
        isDaylight,
        rawDayProgress,
        trueSunAz,
        trueSunEl,
        panelAz,
        panelEl,
        statusLabel,
        demoPhaseLabel,
        pwmActive,
        dotActive,
        dotFixed,
        incidenceDeg,
        fixedIncidenceDeg,
        activePowerW,
        fixedPowerW,
        busVoltage,
        currentAmps
      };
    }

    // =========================================================================
    // HOLOGRAPHIC 3D ISOMETRIC VIEWPORT RENDERER
    // =========================================================================
    const simCanvas = document.getElementById('simCanvas');
    const simCtx = simCanvas.getContext('2d');
    const chartCanvas = document.getElementById('chartCanvas');
    const chartCtx = chartCanvas.getContext('2d');

    function resizeCanvases() {
      const dpr = window.devicePixelRatio || 1;
      const rect = simCanvas.parentElement.getBoundingClientRect();
      simCanvas.width = rect.width * dpr;
      simCanvas.height = rect.height * dpr;
      simCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const cRect = chartCanvas.parentElement.getBoundingClientRect();
      chartCanvas.width = cRect.width * dpr;
      chartCanvas.height = cRect.height * dpr;
      chartCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    window.addEventListener('resize', resizeCanvases);

    function project3D(x, y, z, cx, cy, scale) {
      const isoX = (x - z * 0.42) * scale;
      const isoY = (-y + z * 0.32) * scale;
      return { x: cx + isoX, y: cy + isoY };
    }

    function drawSimulationScene(sim) {
      const w = simCanvas.clientWidth;
      const h = simCanvas.clientHeight;
      simCtx.clearRect(0, 0, w, h);

      // 1. Deep Space Atmospheric Backdrop
      const skyGrad = simCtx.createRadialGradient(w * 0.5, h * 0.32, 20, w * 0.5, h * 0.5, w * 0.75);
      if (!sim.isDaylight) {
        skyGrad.addColorStop(0, '#091224');
        skyGrad.addColorStop(1, '#03060c');
      } else {
        skyGrad.addColorStop(0, state.cloudCover ? '#111b2e' : '#0b223d');
        skyGrad.addColorStop(0.6, '#060e1d');
        skyGrad.addColorStop(1, '#03060c');
      }
      simCtx.fillStyle = skyGrad;
      simCtx.fillRect(0, 0, w, h);

      // Subtle Starfield & Tactical Crosshairs
      simCtx.fillStyle = 'rgba(0, 243, 255, 0.35)';
      for (let i = 0; i < 34; i++) {
        const sx = (i * 113) % w;
        const sy = (i * 67) % (h * 0.65);
        simCtx.beginPath();
        simCtx.arc(sx, sy, (i % 3 === 0 ? 1.3 : 0.7), 0, Math.PI * 2);
        simCtx.fill();
      }

      // 2. Glowing Celestial Solar Arc (East -> Zenith -> West)
      const arcCx = w * 0.5;
      const arcCy = h * 0.66;
      const arcRx = Math.min(w * 0.41, 270);
      const arcRy = h * 0.50;

      simCtx.save();
      simCtx.strokeStyle = sim.isDaylight ? 'rgba(0, 243, 255, 0.32)' : 'rgba(100, 116, 139, 0.2)';
      simCtx.setLineDash([5, 5]);
      simCtx.lineWidth = 1.5;
      simCtx.beginPath();
      simCtx.ellipse(arcCx, arcCy, arcRx, arcRy, 0, Math.PI, 0, false);
      simCtx.stroke();
      simCtx.restore();

      // Horizon Line & Cardinal Markers
      simCtx.strokeStyle = 'rgba(0, 243, 255, 0.22)';
      simCtx.lineWidth = 1;
      simCtx.beginPath();
      simCtx.moveTo(arcCx - arcRx - 20, arcCy);
      simCtx.lineTo(arcCx + arcRx + 20, arcCy);
      simCtx.stroke();

      simCtx.font = 'bold 9.5px Verdana, Geneva, sans-serif';
      simCtx.fillStyle = '#00f3ff';
      simCtx.textAlign = 'center';
      simCtx.fillText('EAST [06:00]', arcCx - arcRx, arcCy + 15);
      simCtx.fillStyle = '#ffb703';
      simCtx.fillText('SOLAR NOON [12:00]', arcCx, arcCy + 15);
      simCtx.fillStyle = '#00f3ff';
      simCtx.fillText('WEST [18:00]', arcCx + arcRx, arcCy + 15);

      // 3. Render Neon Solar Orb
      let sunScreenX = arcCx;
      let sunScreenY = arcCy;
      if (sim.isDaylight) {
        const theta = Math.PI * (1 - sim.rawDayProgress);
        sunScreenX = arcCx + arcRx * Math.cos(theta);
        sunScreenY = arcCy - arcRy * Math.sin(theta);

        const glow = simCtx.createRadialGradient(sunScreenX, sunScreenY, 4, sunScreenX, sunScreenY, 54);
        glow.addColorStop(0, 'rgba(255, 240, 150, 1)');
        glow.addColorStop(0.35, 'rgba(255, 183, 3, 0.55)');
        glow.addColorStop(1, 'rgba(255, 183, 3, 0)');
        simCtx.fillStyle = glow;
        simCtx.beginPath();
        simCtx.arc(sunScreenX, sunScreenY, 54, 0, Math.PI * 2);
        simCtx.fill();

        // Target reticle ring around Sun
        simCtx.strokeStyle = 'rgba(255, 183, 3, 0.8)';
        simCtx.lineWidth = 1.5;
        simCtx.beginPath();
        simCtx.arc(sunScreenX, sunScreenY, 22, 0, Math.PI * 2);
        simCtx.stroke();

        simCtx.fillStyle = '#fffbeb';
        simCtx.beginPath();
        simCtx.arc(sunScreenX, sunScreenY, 13, 0, Math.PI * 2);
        simCtx.fill();
      }

      // 4. Holographic Perspective Floor Grid
      const floorY = h * 0.72;
      simCtx.fillStyle = 'rgba(4, 10, 22, 0.85)';
      simCtx.fillRect(0, floorY, w, h - floorY);

      simCtx.strokeStyle = 'rgba(0, 243, 255, 0.14)';
      simCtx.lineWidth = 1;
      for (let gx = -40; gx < w + 60; gx += 34) {
        simCtx.beginPath();
        simCtx.moveTo(gx, floorY);
        simCtx.lineTo(gx - 35, h);
        simCtx.stroke();
      }
      for (let gy = floorY + 18; gy < h; gy += 22) {
        simCtx.beginPath();
        simCtx.moveTo(0, gy);
        simCtx.lineTo(w, gy);
        simCtx.stroke();
      }

      // =====================================================================
      // 5. 3D ISOMETRIC DUAL-AXIS SOLAR TRACKER RIG
      // =====================================================================
      const baseCx = w * 0.50;
      const baseCy = h * 0.76;
      const scale = Math.min(w, h) * 0.24;

      function draw3DPanelAssembly(offsetX, offsetZ, azDeg, elDeg, isGhost) {
        simCtx.save();
        simCtx.globalAlpha = isGhost ? 0.35 : 1.0;

        // Base Pedestal Ring (Azimuth Axis D9)
        const pBase = project3D(offsetX, 0, offsetZ, baseCx, baseCy, scale);
        simCtx.fillStyle = isGhost ? 'rgba(255,183,3,0.1)' : 'rgba(0, 243, 255, 0.12)';
        simCtx.strokeStyle = isGhost ? '#ffb703' : '#00f3ff';
        simCtx.lineWidth = isGhost ? 1.2 : 2;
        simCtx.beginPath();
        simCtx.ellipse(pBase.x, pBase.y, scale * 0.38, scale * 0.14, 0, 0, Math.PI * 2);
        simCtx.fill();
        simCtx.stroke();

        // Azimuth Turret Collar
        const pTurret = project3D(offsetX, 0.14, offsetZ, baseCx, baseCy, scale);
        simCtx.fillStyle = isGhost ? '#94a3b8' : '#00f3ff';
        simCtx.beginPath();
        simCtx.ellipse(pTurret.x, pTurret.y, scale * 0.20, scale * 0.08, 0, 0, Math.PI * 2);
        simCtx.fill();

        // Vertical Support Column
        const pPivot = project3D(offsetX, 0.62, offsetZ, baseCx, baseCy, scale);
        simCtx.strokeStyle = isGhost ? '#64748b' : '#38bdf8';
        simCtx.lineWidth = isGhost ? 4 : 7;
        simCtx.lineCap = 'round';
        simCtx.beginPath();
        simCtx.moveTo(pTurret.x, pTurret.y);
        simCtx.lineTo(pPivot.x, pPivot.y);
        simCtx.stroke();

        // Elevation Gimbal Node (Elevation Axis D10 - Neon Green)
        simCtx.fillStyle = isGhost ? '#94a3b8' : '#00ff88';
        simCtx.beginPath();
        simCtx.arc(pPivot.x, pPivot.y, isGhost ? 4 : 7, 0, Math.PI * 2);
        simCtx.fill();

        // 3D Basis Vectors
        const yaw = ((azDeg - 90) * Math.PI) / 180;
        const tiltFromHoriz = ((90 - elDeg) * Math.PI) / 180;

        const right = { x: Math.cos(yaw), y: 0, z: -Math.sin(yaw) };
        const normal = {
          x: Math.sin(yaw) * Math.sin(tiltFromHoriz),
          y: Math.cos(tiltFromHoriz),
          z: Math.cos(yaw) * Math.sin(tiltFromHoriz)
        };
        const upSlope = {
          x: -Math.sin(yaw) * Math.cos(tiltFromHoriz),
          y: Math.sin(tiltFromHoriz),
          z: -Math.cos(yaw) * Math.cos(tiltFromHoriz)
        };

        const halfW = 0.68;
        const halfH = 0.44;

        function corner(sx, sy) {
          return project3D(
            offsetX + right.x * sx * halfW + upSlope.x * sy * halfH,
            0.62 + right.y * sx * halfW + upSlope.y * sy * halfH,
            offsetZ + right.z * sx * halfW + upSlope.z * sy * halfH,
            baseCx, baseCy, scale
          );
        }

        const c1 = corner(-1, -1);
        const c2 = corner(1, -1);
        const c3 = corner(1, 1);
        const c4 = corner(-1, 1);

        // Photovoltaic Array Plane
        simCtx.beginPath();
        simCtx.moveTo(c1.x, c1.y);
        simCtx.lineTo(c2.x, c2.y);
        simCtx.lineTo(c3.x, c3.y);
        simCtx.lineTo(c4.x, c4.y);
        simCtx.closePath();

        if (isGhost) {
          simCtx.fillStyle = 'rgba(255, 183, 3, 0.12)';
          simCtx.fill();
          simCtx.setLineDash([4, 4]);
          simCtx.strokeStyle = '#ffb703';
          simCtx.lineWidth = 1.5;
          simCtx.stroke();
          simCtx.setLineDash([]);
        } else {
          const panelGrad = simCtx.createLinearGradient(c1.x, c1.y, c3.x, c3.y);
          panelGrad.addColorStop(0, 'rgba(6, 40, 75, 0.92)');
          panelGrad.addColorStop(0.5, 'rgba(12, 74, 110, 0.92)');
          panelGrad.addColorStop(1, 'rgba(4, 24, 48, 0.95)');
          simCtx.fillStyle = panelGrad;
          simCtx.fill();

          simCtx.shadowColor = '#00f3ff';
          simCtx.shadowBlur = 12;
          simCtx.strokeStyle = '#00f3ff';
          simCtx.lineWidth = 2.2;
          simCtx.stroke();
          simCtx.shadowBlur = 0;

          // Neon PV Cell Grid Lines
          simCtx.strokeStyle = 'rgba(0, 243, 255, 0.35)';
          simCtx.lineWidth = 1;
          for (let gx = -0.5; gx <= 0.5; gx += 0.5) {
            const gTop = corner(gx, 1);
            const gBot = corner(gx, -1);
            simCtx.beginPath();
            simCtx.moveTo(gTop.x, gTop.y);
            simCtx.lineTo(gBot.x, gBot.y);
            simCtx.stroke();
          }
          const gMidL = corner(-1, 0);
          const gMidR = corner(1, 0);
          simCtx.beginPath();
          simCtx.moveTo(gMidL.x, gMidL.y);
          simCtx.lineTo(gMidR.x, gMidR.y);
          simCtx.stroke();
        }

        // Surface Normal Vector Arrow (Neon Solar Gold)
        const normTip = project3D(
          offsetX + normal.x * 0.74,
          0.62 + normal.y * 0.74,
          offsetZ + normal.z * 0.74,
          baseCx, baseCy, scale
        );

        simCtx.strokeStyle = isGhost ? '#94a3b8' : '#ffb703';
        simCtx.lineWidth = isGhost ? 1.4 : 2.8;
        simCtx.beginPath();
        simCtx.moveTo(pPivot.x, pPivot.y);
        simCtx.lineTo(normTip.x, normTip.y);
        simCtx.stroke();

        const ang = Math.atan2(normTip.y - pPivot.y, normTip.x - pPivot.x);
        simCtx.fillStyle = isGhost ? '#94a3b8' : '#ffb703';
        simCtx.beginPath();
        simCtx.moveTo(normTip.x, normTip.y);
        simCtx.lineTo(normTip.x - 10 * Math.cos(ang - 0.38), normTip.y - 10 * Math.sin(ang - 0.38));
        simCtx.lineTo(normTip.x - 10 * Math.cos(ang + 0.38), normTip.y - 10 * Math.sin(ang + 0.38));
        simCtx.closePath();
        simCtx.fill();

        // Pedestal Readout Label
        simCtx.textAlign = 'center';
        if (isGhost) {
          simCtx.fillStyle = '#ffb703';
          simCtx.font = 'bold 9.5px Verdana, Geneva, sans-serif';
          simCtx.fillText('FIXED 13° SOUTH', pBase.x, pBase.y + 18);
        } else {
          simCtx.fillStyle = '#00f3ff';
          simCtx.font = 'bold 10.5px Verdana, Geneva, sans-serif';
          simCtx.fillText(`AZ: ${azDeg}°  //  EL: ${elDeg}°`, pBase.x, pBase.y + 22);
        }

        simCtx.restore();
        return pPivot;
      }

      if (state.showFixedGhost && state.trackerMode !== 'fixed') {
        draw3DPanelAssembly(1.25, -0.25, 90, FIXED_TILT_DEG, true);
      }

      const activePivot = draw3DPanelAssembly(
        state.showFixedGhost && state.trackerMode !== 'fixed' ? -0.25 : 0,
        0,
        sim.panelAz,
        sim.panelEl,
        false
      );

      // 6. Volumetric Incident Light Beams
      if (sim.isDaylight) {
        simCtx.save();
        simCtx.strokeStyle = state.cloudCover ? 'rgba(255, 183, 3, 0.22)' : 'rgba(255, 183, 3, 0.55)';
        simCtx.setLineDash([7, 5]);
        simCtx.lineWidth = 1.8;
        [-24, 0, 24].forEach(offset => {
          simCtx.beginPath();
          simCtx.moveTo(sunScreenX + offset * 0.4, sunScreenY + 20);
          simCtx.lineTo(activePivot.x + offset, activePivot.y - 8);
          simCtx.stroke();
        });
        simCtx.restore();
      }

      // 7. Passing Storm Clouds & Weather Immunity HUD Alert
      if (state.cloudCover) {
        state.clouds.forEach(c => {
          const cx = c.x * w;
          const cy = c.y * h;
          simCtx.fillStyle = 'rgba(148, 163, 184, 0.28)';
          simCtx.strokeStyle = 'rgba(0, 243, 255, 0.35)';
          simCtx.lineWidth = 1.2;
          simCtx.beginPath();
          simCtx.arc(cx, cy, c.r, 0, Math.PI * 2);
          simCtx.arc(cx + c.r * 0.75, cy + 4, c.r * 0.8, 0, Math.PI * 2);
          simCtx.arc(cx - c.r * 0.75, cy + 6, c.r * 0.72, 0, Math.PI * 2);
          simCtx.fill();
          simCtx.stroke();
        });

        const isLdrError = state.trackerMode === 'ldr';
        simCtx.fillStyle = isLdrError ? 'rgba(255, 42, 95, 0.22)' : 'rgba(0, 255, 136, 0.16)';
        simCtx.strokeStyle = isLdrError ? '#ff2a5f' : '#00ff88';
        simCtx.lineWidth = 1.5;
        simCtx.beginPath();
        simCtx.roundRect(12, 12, Math.min(w - 24, 415), 34, 8);
        simCtx.fill();
        simCtx.stroke();

        simCtx.fillStyle = isLdrError ? '#ff2a5f' : '#00ff88';
        simCtx.font = 'bold 10px Verdana, Geneva, sans-serif';
        simCtx.textAlign = 'left';
        const bannerMsg = isLdrError
          ? '⚠️ ALERT: LDR CLOUD HUNTING // ERRATIC SERVO JITTER!'
          : '🛡️ WEATHER IMMUNE: DS3231 RTC TRAJECTORY LOCKED';
        simCtx.fillText(bannerMsg, 22, 33);
      }
    }

    // =========================================================================
    // MINI POWER CURVE OSCILLOSCOPE
    // =========================================================================
    function drawPowerCurveChart(sim) {
      const w = chartCanvas.clientWidth;
      const h = chartCanvas.clientHeight;
      chartCtx.clearRect(0, 0, w, h);

      const padL = 32, padR = 14, padT = 10, padB = 20;
      const plotW = w - padL - padR;
      const plotH = h - padT - padB;

      chartCtx.strokeStyle = 'rgba(0, 243, 255, 0.12)';
      chartCtx.lineWidth = 1;
      for (let i = 0; i <= 4; i++) {
        const y = padT + (plotH * i) / 4;
        chartCtx.beginPath();
        chartCtx.moveTo(padL, y);
        chartCtx.lineTo(w - padR, y);
        chartCtx.stroke();
      }

      chartCtx.fillStyle = '#64748b';
      chartCtx.font = 'bold 8.5px Verdana, Geneva, sans-serif';
      chartCtx.textAlign = 'right';
      chartCtx.fillText('5W', padL - 4, padT + 6);
      chartCtx.fillText('2.5', padL - 4, padT + plotH * 0.5 + 3);
      chartCtx.fillText('0W', padL - 4, padT + plotH);

      chartCtx.textAlign = 'center';
      chartCtx.fillText('06:00', padL, h - 5);
      chartCtx.fillText('12:00', padL + plotW * 0.5, h - 5);
      chartCtx.fillText('18:00', padL + plotW, h - 5);

      const cloudFactor = state.cloudCover ? 0.42 : 1.0;

      function evalCurve(hr, mode) {
        const p = (hr - 6) / 12;
        const airMass = Math.pow(Math.sin(p * Math.PI), 0.35);
        const peak = 4.65 * airMass * cloudFactor;
        const sunAz = AZ_MIN + p * (AZ_MAX - AZ_MIN);
        const sunEl = EL_MIN + Math.sin(p * Math.PI) * (EL_MAX - EL_MIN);

        const sAz = ((sunAz - 90) * Math.PI) / 180;
        const sEl = (sunEl * Math.PI) / 180;
        const sy = Math.sin(sEl);
        const sz = Math.cos(sAz) * Math.cos(sEl);

        if (mode === 'fixed') {
          const fEl = (FIXED_TILT_DEG * Math.PI) / 180;
          const dot = Math.max(0, sy * Math.sin(fEl) + sz * Math.cos(fEl));
          return peak * dot;
        }
        if (mode === 'ldr' && state.cloudCover) {
          return peak * (0.65 + 0.22 * Math.sin(hr * 11));
        }
        return peak * 0.999;
      }

      // Fixed 13 deg Curve (Electric Cyan Dashed)
      chartCtx.save();
      chartCtx.strokeStyle = '#00f3ff';
      chartCtx.setLineDash([4, 3]);
      chartCtx.lineWidth = 1.6;
      chartCtx.beginPath();
      for (let i = 0; i <= 48; i++) {
        const hr = 6 + (12 * i) / 48;
        const val = evalCurve(hr, 'fixed');
        const x = padL + (plotW * i) / 48;
        const y = padT + plotH * (1 - val / 5.0);
        if (i === 0) chartCtx.moveTo(x, y);
        else chartCtx.lineTo(x, y);
      }
      chartCtx.stroke();
      chartCtx.restore();

      // Active Mode Curve (Neon Solar Gold)
      chartCtx.strokeStyle = state.trackerMode === 'ldr' && state.cloudCover ? '#ff2a5f' : '#ffb703';
      chartCtx.lineWidth = 2.2;
      chartCtx.beginPath();
      for (let i = 0; i <= 48; i++) {
        const hr = 6 + (12 * i) / 48;
        const val = evalCurve(hr, state.trackerMode);
        const x = padL + (plotW * i) / 48;
        const y = padT + plotH * (1 - val / 5.0);
        if (i === 0) chartCtx.moveTo(x, y);
        else chartCtx.lineTo(x, y);
      }
      chartCtx.stroke();

      if (sim.isDaylight) {
        const curX = padL + plotW * sim.rawDayProgress;
        const curY = padT + plotH * (1 - sim.activePowerW / 5.0);
        chartCtx.strokeStyle = 'rgba(0, 243, 255, 0.35)';
        chartCtx.lineWidth = 1;
        chartCtx.beginPath();
        chartCtx.moveTo(curX, padT);
        chartCtx.lineTo(curX, padT + plotH);
        chartCtx.stroke();

        chartCtx.fillStyle = '#ffb703';
        chartCtx.beginPath();
        chartCtx.arc(curX, curY, 4.5, 0, Math.PI * 2);
        chartCtx.fill();
      }
    }

    // =========================================================================
    // TAB 03: NEON HARDWARE SCHEMATIC RENDERER
    // =========================================================================
    function drawCircuitDiagram() {
      const canvas = document.getElementById('circuitCanvas');
      const dpr = window.devicePixelRatio || 1;
      const rect = canvas.parentElement.getBoundingClientRect();
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      const ctx = canvas.getContext('2d');
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const w = rect.width;
      const h = rect.height;
      ctx.clearRect(0, 0, w, h);

      function drawNode(x, y, bw, bh, title, lines, borderCol) {
        ctx.fillStyle = 'rgba(7, 15, 28, 0.95)';
        ctx.strokeStyle = borderCol;
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.roundRect(x, y, bw, bh, 10);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = borderCol;
        ctx.font = 'bold 9.5px Verdana, Geneva, sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(title, x + bw / 2, y + 18);

        ctx.fillStyle = '#cbd5e1';
        ctx.font = 'normal 9px Verdana, Geneva, sans-serif';
        ctx.textAlign = 'left';
        lines.forEach((ln, idx) => {
          ctx.fillText(ln, x + 8, y + 36 + idx * 15);
        });
      }

      const col1X = w * 0.03, col1W = w * 0.27;
      const col2X = w * 0.36, col2W = w * 0.28;
      const col3X = w * 0.70, col3W = w * 0.27;

      drawNode(col1X, h * 0.06, col1W, h * 0.26, 'DS3231 RTC (0x68)',
        ['VCC → Uno 5V', 'GND → Uno GND', 'SDA/SCL → A4/A5'], '#00f3ff');

      drawNode(col1X, h * 0.36, col1W, h * 0.26, '16×2 LCD (0x27)',
        ['VCC → Uno 5V', 'GND → Uno GND', 'SDA/SCL → A4/A5'], '#00ff88');

      drawNode(col1X, h * 0.66, col1W, h * 0.26, 'INA219 (0x40)',
        ['VIN+/VIN- → PV Load', 'SDA/SCL → A4/A5'], '#ffb703');

      drawNode(col2X, h * 0.08, col2W, h * 0.46, 'ARDUINO UNO R3',
        ['5V  : I2C Logic Rail', 'GND : Common Ground', 'A4  : Shared I2C SDA', 'A5  : Shared I2C SCL', 'D9  : Azimuth PWM', 'D10 : Elevation PWM'], '#00f3ff');

      drawNode(col2X, h * 0.62, col2W, h * 0.28, 'EXT. 5–6V 3A RAIL',
        ['+V  → Servo Red V+', 'GND → Servo + Uno GND'], '#ff2a5f');

      drawNode(col3X, h * 0.10, col3W, h * 0.34, 'AZIMUTH MG996R',
        ['Signal → Arduino D9', 'V+     → Ext. +5–6V', 'GND    → Common GND'], '#ffb703');

      drawNode(col3X, h * 0.52, col3W, h * 0.34, 'ELEVATION MG996R',
        ['Signal → Arduino D10', 'V+     → Ext. +5–6V', 'GND    → Common GND'], '#00ff88');

      // I2C Bus Lines
      ctx.strokeStyle = '#00f3ff';
      ctx.lineWidth = 1.6;
      [0.19, 0.49, 0.79].forEach(yf => {
        ctx.beginPath();
        ctx.moveTo(col1X + col1W, h * yf);
        ctx.lineTo(col2X - 10, h * yf);
        ctx.lineTo(col2X - 10, h * 0.28);
        ctx.lineTo(col2X, h * 0.28);
        ctx.stroke();
      });

      // PWM Signal Lines
      ctx.strokeStyle = '#ffb703';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(col2X + col2W, h * 0.38);
      ctx.lineTo(col3X, h * 0.24);
      ctx.stroke();

      ctx.strokeStyle = '#00ff88';
      ctx.beginPath();
      ctx.moveTo(col2X + col2W, h * 0.44);
      ctx.lineTo(col3X, h * 0.66);
      ctx.stroke();

      // Isolated 3A Power Lines
      ctx.strokeStyle = '#ff2a5f';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(col2X + col2W, h * 0.74);
      ctx.lineTo(col3X - 12, h * 0.74);
      ctx.lineTo(col3X - 12, h * 0.32);
      ctx.lineTo(col3X, h * 0.32);
      ctx.moveTo(col3X - 12, h * 0.74);
      ctx.lineTo(col3X, h * 0.74);
      ctx.stroke();

      // Common Ground Tie
      ctx.save();
      ctx.strokeStyle = '#94a3b8';
      ctx.setLineDash([4, 4]);
      ctx.beginPath();
      ctx.moveTo(col2X + col2W * 0.5, h * 0.54);
      ctx.lineTo(col2X + col2W * 0.5, h * 0.62);
      ctx.stroke();
      ctx.restore();
    }

    // =========================================================================
    // TAB 04: NET ENERGY BENCHMARK BAR CHART
    // =========================================================================
    function drawBenchmarkBarChart() {
      const canvas = document.getElementById('benchmarkCanvas');
      const dpr = window.devicePixelRatio || 1;
      const rect = canvas.parentElement.getBoundingClientRect();
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      const ctx = canvas.getContext('2d');
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

      const w = rect.width;
      const h = rect.height;
      ctx.clearRect(0, 0, w, h);

      const padL = 46, padR = 20, padT = 24, padB = 42;
      const plotW = w - padL - padR;
      const plotH = h - padT - padB;
      const maxWh = 36;

      // Grid lines
      ctx.strokeStyle = 'rgba(0, 243, 255, 0.14)';
      ctx.lineWidth = 1;
      for (let v = 0; v <= 36; v += 6) {
        const y = padT + plotH * (1 - v / maxWh);
        ctx.beginPath();
        ctx.moveTo(padL, y);
        ctx.lineTo(w - padR, y);
        ctx.stroke();

        ctx.fillStyle = '#64748b';
        ctx.font = 'bold 9.5px Verdana, Geneva, sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(`${v}Wh`, padL - 6, y + 3);
      }

      const bars = [
        { label: 'FIXED 13° S', net: 23.68, drain: 0.0, col: '#00f3ff' },
        { label: '4-LDR TRACKER', net: 27.92, drain: 2.40, col: '#ffb703' },
        { label: 'RTC TRACKER (OURS)', net: 30.29, drain: 0.026, col: '#00ff88' }
      ];

      const barW = Math.min(68, plotW / 5);
      bars.forEach((b, i) => {
        const cx = padL + (plotW * (i + 0.5)) / 3;
        const netH = (b.net / maxWh) * plotH;
        const drainH = (b.drain / maxWh) * plotH;
        const netY = padT + plotH - netH;

        // Net Energy Bar
        ctx.fillStyle = b.col;
        ctx.shadowColor = b.col;
        ctx.shadowBlur = 10;
        ctx.beginPath();
        ctx.roundRect(cx - barW / 2, netY, barW, netH, [6, 6, 0, 0]);
        ctx.fill();
        ctx.shadowBlur = 0;

        // Parasitic Drain Stacked Bar
        if (b.drain > 0.1) {
          ctx.fillStyle = '#ff2a5f';
          ctx.fillRect(cx - barW / 2, netY - drainH, barW, drainH);
          ctx.fillStyle = '#ff2a5f';
          ctx.font = 'bold 8.5px Verdana, Geneva, sans-serif';
          ctx.textAlign = 'center';
          ctx.fillText(`-${b.drain.toFixed(2)}Wh Drain`, cx, netY - drainH - 6);
        }

        // Value Label
        ctx.fillStyle = '#ffffff';
        ctx.font = 'bold 10px Verdana, Geneva, sans-serif';
        ctx.textAlign = 'center';
        ctx.fillText(`${b.net.toFixed(2)} Wh`, cx, netY + 18);

        // X-Axis Category
        ctx.fillStyle = b.col;
        ctx.font = 'bold 9.5px Verdana, Geneva, sans-serif';
        ctx.fillText(b.label, cx, h - 14);
      });
    }

    // =========================================================================
    // LIVE TELEMETRY UI SYNCHRONIZATION
    // =========================================================================
    function formatTime12And24(decHour) {
      const totalSec = Math.floor(decHour * 3600);
      const hh = Math.floor(totalSec / 3600) % 24;
      const mm = Math.floor((totalSec % 3600) / 60);
      const pad = n => String(n).padStart(2, '0');
      const ampm = hh >= 12 ? 'PM' : 'AM';
      const hh12 = hh % 12 === 0 ? 12 : hh % 12;
      return {
        str24: `${pad(hh)}:${pad(mm)}`,
        str12: `${pad(hh12)}:${pad(mm)} ${ampm}`
      };
    }

    function updateTelemetryUI(sim) {
      const tFmt = formatTime12And24(sim.effectiveHour);
      document.getElementById('timeBadge').textContent = tFmt.str12;
      document.getElementById('timeSlider').value = sim.effectiveHour.toFixed(2);

      // Update Virtual 16x2 I2C LCD (INA219 Volts/Amps + Time/Angles)
      const azStr = String(sim.panelAz).padStart(3, '0');
      const elStr = String(sim.panelEl).padStart(3, '0');
      if (state.speedMode === 'jury' && sim.demoPhaseLabel) {
        document.getElementById('lcdLine1').textContent = sim.demoPhaseLabel.padEnd(16, ' ');
      } else {
        document.getElementById('lcdLine1').textContent = `V:${sim.busVoltage.toFixed(2)}V A:${sim.currentAmps.toFixed(2)}A `;
      }
      document.getElementById('lcdLine2').textContent = `${tFmt.str24} A:${azStr} E:${elStr}`;

      // Operational State & PWM Detach Pill
      const opEl = document.getElementById('opStateLabel');
      opEl.textContent = sim.statusLabel;
      const isError = state.trackerMode === 'ldr' && state.cloudCover;
      opEl.className = isError
        ? 'font-mono-tech text-[10px] font-bold px-2 py-0.5 rounded bg-rose-500/20 text-[#ff2a5f] border border-[#ff2a5f]/50'
        : 'font-mono-tech text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-500/20 text-[#00ff88] border border-[#00ff88]/50';

      const pwmBadge = document.getElementById('pwmBadge');
      if (state.trackerMode === 'fixed') {
        pwmBadge.textContent = 'STATIC MOUNT // NO ACTUATORS';
        pwmBadge.className = 'font-mono-tech text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-600';
      } else if (sim.pwmActive) {
        pwmBadge.textContent = state.trackerMode === 'ldr'
          ? 'PWM CONTINUOUS // HIGH DRAIN'
          : 'PWM ACTIVE // 600ms STEP';
        pwmBadge.className = state.trackerMode === 'ldr'
          ? 'font-mono-tech text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-rose-500/20 text-[#ff2a5f] border border-[#ff2a5f]/50'
          : 'font-mono-tech text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-amber-500/20 text-[#ffb703] border border-[#ffb703]/50';
      } else {
        pwmBadge.textContent = 'PWM DETACHED // 0 mA IDLE HOLD';
        pwmBadge.className = 'font-mono-tech text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-emerald-500/15 text-[#00ff88] border border-[#00ff88]/50';
      }

      // Physics Metrics
      document.getElementById('statIncidence').textContent = `${sim.incidenceDeg.toFixed(1)}°`;
      document.getElementById('statCosFactor').textContent = `cos = ${sim.dotActive.toFixed(2)}`;
      document.getElementById('statFixedAngle').textContent = `Fixed 13°: ${sim.fixedIncidenceDeg.toFixed(1)}° (${sim.dotFixed.toFixed(2)})`;

      document.getElementById('statPowerW').textContent = `${sim.activePowerW.toFixed(2)} W`;
      document.getElementById('statFixedPowerW').textContent = `Fixed Baseline: ${sim.fixedPowerW.toFixed(2)} W`;

      const gainPct = sim.fixedPowerW > 0.05
        ? (((sim.activePowerW - sim.fixedPowerW) / sim.fixedPowerW) * 100)
        : 0;
      const gainEl = document.getElementById('statGainPct');
      gainEl.textContent = `${gainPct >= 0 ? '+' : ''}${gainPct.toFixed(1)}%`;
      gainEl.className = gainPct >= 0 ? 'text-xs font-bold text-[#00ff88]' : 'text-xs font-bold text-[#ff2a5f]';

      const drainEl = document.getElementById('statDrain');
      const drainNoteEl = document.getElementById('statDrainNote');
      if (state.trackerMode === 'rtc') {
        drainEl.textContent = '0.026 Wh/d';
        drainEl.className = 'text-base font-extrabold text-[#00ff88] font-mono-tech glow-emerald';
        drainNoteEl.textContent = '-98.9% vs Continuous LDR';
        document.getElementById('statNetWh').textContent = state.cloudCover ? '12.72 Wh' : '30.29 Wh';
      } else if (state.trackerMode === 'ldr') {
        drainEl.textContent = '2.400 Wh/d';
        drainEl.className = 'text-base font-extrabold text-[#ff2a5f] font-mono-tech glow-crimson';
        drainNoteEl.textContent = 'Continuous PWM Holding Loss';
        document.getElementById('statNetWh').textContent = state.cloudCover ? '7.85 Wh' : '27.92 Wh';
      } else {
        drainEl.textContent = '0.000 Wh/d';
        drainEl.className = 'text-base font-extrabold text-cyan-300 font-mono-tech';
        drainNoteEl.textContent = 'No Servo Actuators';
        document.getElementById('statNetWh').textContent = state.cloudCover ? '9.95 Wh' : '23.68 Wh';
      }
    }

    // =========================================================================
    // MAIN REAL-TIME RENDERING LOOP
    // =========================================================================
    let lastFrameTime = performance.now();

    function animate(now) {
      const dt = Math.min(0.1, (now - lastFrameTime) / 1000);
      lastFrameTime = now;
      state.animTime += dt;

      if (state.pwmPulseTimer > 0) {
        state.pwmPulseTimer = Math.max(0, state.pwmPulseTimer - dt);
      }

      if (state.isPlaying) {
        if (state.speedMode === 'jury') {
          state.juryTimer = (state.juryTimer + dt) % 30;
        } else {
          const rate = state.speedMode === 'step' ? 0.55 : 0.45;
          state.simHour += dt * rate;
          if (state.simHour > 20.0) state.simHour = 5.5;
        }
      }

      if (state.cloudCover) {
        state.clouds.forEach(c => {
          c.x += c.speed * dt;
          if (c.x > 1.15) c.x = -0.15;
        });
      }

      const sim = computeSolarAndTrackerState();
      updateTelemetryUI(sim);
      drawSimulationScene(sim);
      drawPowerCurveChart(sim);

      requestAnimationFrame(animate);
    }

    window.onload = function () {
      resizeCanvases();
      requestAnimationFrame(animate);
    };
  </script>
</body>
</html>
