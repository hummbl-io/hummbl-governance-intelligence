#!/usr/bin/env python3
"""
Build script for hummbl-governance-intelligence edge surface (intelligence.hummbl.dev).
Compiles retroactive tracing architecture, SHA-pinned governance dependencies,
interactive cognition trace simulator, and machine-readable JSON CDN endpoints.
"""

import json
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

TRACERS = [
    {
        "id": "model-cognition",
        "name": "Model Cognition Tracer",
        "category": "Cognition",
        "description": "Traces model reasoning paths, step-by-step thinking tokens, epistemic certainty shifts, and decision-making processes.",
        "metrics": ["Reasoning Depth", "Token Velocity", "Certainty Delta", "Branch Count"]
    },
    {
        "id": "system-architecture",
        "name": "System Architecture Tracer",
        "category": "Structure",
        "description": "Traces codebase evolution, dependency upgrades, structural coupling, and interface drift across all fleet repositories.",
        "metrics": ["Dependency Invariance", "Coupling Index", "Interface Stability", "Schema Drift"]
    },
    {
        "id": "agent-decision",
        "name": "Agent Decision Tracer",
        "category": "Execution",
        "description": "Traces autonomous agent decisions, Crab Protocol cycles (Check, Reason, Act, Bus), tool invocation sequences, and task outcomes.",
        "metrics": ["Crab Cycle Latency", "Tool Call Success", "Contract Fidelity", "Task Receipts"]
    },
    {
        "id": "human-operator",
        "name": "Human Operator Tracer",
        "category": "Authority",
        "description": "Traces human operator steering, non-authoritative reviews, approval delegations, and constitutional overrides.",
        "metrics": ["Delegation Lifespan", "Override Frequency", "Review Latency", "Approval Tokens"]
    }
]

EVOLVERS = [
    {
        "id": "mental-model-evolver",
        "name": "Mental Model Evolver",
        "type": "Evolver",
        "description": "Continuously adapts Base120 mental models and operator lattices based on empirical execution feedback and cognitive variance."
    },
    {
        "id": "pattern-detector",
        "name": "Pattern Detector",
        "type": "Detector",
        "description": "Applies biomimicry and heuristic clustering algorithms to detect recurring anti-patterns, race conditions, and cognitive deadlocks."
    },
    {
        "id": "learning-compounder",
        "name": "Learning Compounder",
        "type": "Compounder",
        "description": "Synthesizes multi-session learnings and retrospective receipts into durable architectural decisions and instruction updates."
    }
]

DEPENDENCIES = [
    {
        "repo": "hummbl-base120-protocol",
        "version": "1.0.0",
        "sha": "f19619c89dc9f3f3b7142740454544e6ae91ba1a",
        "purpose": "Base120 Chat Protocol v1 governance components, SY11 governance pattern, SY17 mode policy, SY18 telemetry schema"
    },
    {
        "repo": "hummbl-basen",
        "version": "1.0.0",
        "sha": "78a20747f69860a208a67384eb2990ff01506abe",
        "purpose": "BaseN transformation schema, validation engine, peer review process, and transformation registry"
    },
    {
        "repo": "hummbl-living-ledgers",
        "version": "1.0.0",
        "sha": "0e5c6e0f46468d4ac6483cd5f039735dccc6b3f9",
        "purpose": "Living ledger templates, attribution rules, and governance component registries"
    },
    {
        "repo": "hummbl-primitives",
        "version": "1.0.0",
        "sha": "eb3933ea33043eeaa2af7afd9b1b6fadc45867a9",
        "purpose": "4-primitive system (README.md, LICENSE, VERSION, AGENTS.md), compliance reporting, and validation pipeline"
    },
    {
        "repo": "hummbl-utf",
        "version": "1.0.0",
        "sha": "03700bb19f1d7c56ee36e61c29c78750e9bb4a7d",
        "purpose": "Unified Tier Framework: Problem Complexity Tiers (Section A) and BaseN/Base120 Integration (Section B)"
    }
]

def generate_html():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL Governance Intelligence — Retroactive Tracing &amp; Cognition</title>
  <meta name="description" content="Retroactive tracing infrastructure for HUMMBL governance intelligence: model cognition, system architecture, agent decisions, and human operators.">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%2312633c'/><text x='50' y='65' font-size='34' font-family='monospace' font-weight='bold' fill='%23ffffff' text-anchor='middle'>INTL</text></svg>">
  <style>
    :root {{
      --grove: #12633c;
      --verderer: #1b7a3d;
      --light-green: #eaf5ee;
      --bg: #0b0f17;
      --card-bg: #111827;
      --card-border: #1f2937;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --accent: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --info: #3b82f6;
      --code-bg: #030712;
      --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font);
      line-height: 1.6;
      padding-bottom: 60px;
    }}
    header {{
      background: #0f172a;
      border-bottom: 1px solid var(--card-border);
      padding: 32px 0 24px;
    }}
    .container {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 20px;
    }}
    .header-content {{
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    .title-group h1 {{
      font-size: 28px;
      font-weight: 800;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 12px;
      letter-spacing: -0.02em;
    }}
    .badge {{
      background: var(--grove);
      color: #fff;
      font-size: 13px;
      font-weight: 600;
      padding: 3px 10px;
      border-radius: 6px;
      border: 1px solid var(--verderer);
      font-family: var(--font-mono);
    }}
    .subhead {{
      font-size: 15px;
      color: var(--text-muted);
      margin-top: 4px;
    }}
    .meta-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      margin-top: 8px;
    }}
    .stat-pill {{
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--card-border);
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 13px;
      color: var(--text-muted);
    }}
    .stat-pill span {{
      color: #fff;
      font-weight: 700;
    }}
    .tabs {{
      display: flex;
      gap: 8px;
      margin: 24px 0 32px;
      border-bottom: 1px solid var(--card-border);
      overflow-x: auto;
      padding-bottom: 8px;
    }}
    .tab-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      font-size: 14px;
      font-weight: 600;
      padding: 8px 18px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .tab-btn:hover {{
      color: var(--text);
      background: rgba(255, 255, 255, 0.05);
    }}
    .tab-btn.active {{
      background: var(--grove);
      color: #fff;
      border-color: var(--verderer);
    }}
    .tab-pane {{
      display: none;
    }}
    .tab-pane.active {{
      display: block;
    }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .card h2 {{
      font-size: 20px;
      margin-bottom: 16px;
      color: #fff;
    }}
    .hero-banner {{
      background: linear-gradient(135deg, rgba(18, 99, 60, 0.25) 0%, rgba(17, 24, 39, 0.8) 100%);
      border: 1px solid var(--verderer);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .hero-banner p.thesis {{
      font-size: 16px;
      font-weight: 500;
      color: #e5e7eb;
      font-style: italic;
      border-left: 4px solid var(--accent);
      padding-left: 16px;
      margin: 12px 0;
    }}
    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 20px;
    }}
    .tracer-card {{
      background: rgba(3, 7, 18, 0.6);
      border: 1px solid var(--card-border);
      border-radius: 10px;
      padding: 20px;
      border-top: 3px solid var(--accent);
    }}
    .tracer-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }}
    .tracer-title {{
      font-size: 16px;
      font-weight: 700;
      color: #fff;
    }}
    .tracer-cat {{
      font-family: var(--font-mono);
      font-size: 11px;
      background: var(--grove);
      padding: 2px 6px;
      border-radius: 4px;
      color: #fff;
    }}
    .metrics-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 12px;
    }}
    .metric-pill {{
      font-family: var(--font-mono);
      font-size: 11px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--card-border);
      padding: 2px 8px;
      border-radius: 4px;
      color: #93c5fd;
    }}
    .dep-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      text-align: left;
    }}
    .dep-table th {{
      background: rgba(3, 7, 18, 0.8);
      color: var(--text-muted);
      font-weight: 600;
      padding: 12px 14px;
      border-bottom: 2px solid var(--card-border);
      text-transform: uppercase;
      font-size: 11px;
      letter-spacing: 0.05em;
    }}
    .dep-table td {{
      padding: 12px 14px;
      border-bottom: 1px solid var(--card-border);
      vertical-align: top;
    }}
    .dep-table tr:hover td {{
      background: rgba(255, 255, 255, 0.02);
    }}
    .sha-badge {{
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--accent);
      background: rgba(16, 185, 129, 0.1);
      padding: 2px 6px;
      border-radius: 4px;
      border: 1px solid rgba(16, 185, 129, 0.3);
    }}
    .sim-form {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 16px;
      margin-bottom: 24px;
    }}
    select, input[type="text"] {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      color: #fff;
      padding: 8px 12px;
      border-radius: 6px;
      font-size: 14px;
      outline: none;
    }}
    .btn {{
      background: var(--grove);
      color: #fff;
      border: 1px solid var(--verderer);
      padding: 10px 20px;
      border-radius: 6px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
      transition: background 0.2s;
      align-self: flex-start;
    }}
    .btn:hover {{
      background: var(--verderer);
    }}
    .result-box {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      padding: 16px;
      font-family: var(--font-mono);
      font-size: 13px;
      white-space: pre-wrap;
      color: #e5e7eb;
    }}
    footer {{
      margin-top: 48px;
      text-align: center;
      color: var(--text-muted);
      font-size: 13px;
      border-top: 1px solid var(--card-border);
      padding-top: 24px;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container header-content">
      <div class="title-group">
        <h1>
          <span>HUMMBL GOVERNANCE INTELLIGENCE</span>
          <span class="badge">intelligence.hummbl.dev</span>
        </h1>
        <p class="subhead">Retroactive Tracing &bull; Cognition Dashboards &bull; Learning Compounding &bull; SHA-Pinned Baselines</p>
      </div>
      <div class="meta-bar">
        <div class="stat-pill">Tracers: <span>4 Active Planes</span></div>
        <div class="stat-pill">Evolvers: <span>3 Compounders</span></div>
        <div class="stat-pill">SHA Pins: <span>5 Pinned Repos</span></div>
        <div class="stat-pill">Compute Floor: <span>$0 Marginal Baseline</span></div>
      </div>
    </div>
  </header>

  <main class="container">
    <nav class="tabs">
      <button class="tab-btn active" onclick="openTab(event, 'tab-tracers')">Retroactive Tracers</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-simulator')">Cognition Simulator</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-dependencies')">SHA-Pinned Dependencies</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-evolvers')">Evolvers &amp; Compounders</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-api')">JSON CDN Endpoints</button>
    </nav>

    <!-- Tab 1: Tracers -->
    <div id="tab-tracers" class="tab-pane active">
      <div class="hero-banner">
        <h2>Multi-Plane Retroactive Tracing Architecture</h2>
        <p class="thesis">"Provides the ability to trace, analyze, and learn from governance decisions, model cognition, system architecture, agent behavior, and human operator actions across the entire HUMMBL fleet."</p>
      </div>

      <div class="grid-2">
        {"".join([f'''<div class="tracer-card">
          <div class="tracer-header">
            <span class="tracer-title">{t["name"]}</span>
            <span class="tracer-cat">{t["category"]}</span>
          </div>
          <p style="font-size: 13px; color: var(--text-muted); margin-bottom: 12px;">{t["description"]}</p>
          <div style="font-size: 12px; border-top: 1px solid var(--card-border); padding-top: 8px;">
            <p style="color: var(--text-muted); font-size: 11px; text-transform: uppercase;">Telemetry Metrics:</p>
            <div class="metrics-bar">
              {"".join([f'<span class="metric-pill">{m}</span>' for m in t["metrics"]])}
            </div>
          </div>
        </div>''' for t in TRACERS])}
      </div>
    </div>

    <!-- Tab 2: Simulator -->
    <div id="tab-simulator" class="tab-pane">
      <div class="card">
        <h2>Interactive Cognition Trace Stream Simulator</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 20px;">
          Simulate a model reasoning trace with epistemic certainty shifts, token velocities, and decision receipts.
        </p>

        <div class="sim-form">
          <div class="grid-2">
            <div>
              <label style="font-size: 13px; color: var(--text-muted); display: block; margin-bottom: 6px;">Target Model Architecture</label>
              <select id="sim-model" style="width: 100%;">
                <option value="gemini-1.5-pro">Gemini 1.5 Pro (Deep Research Context)</option>
                <option value="claude-3.5-sonnet">Claude 3.5 Sonnet (Agentic Coding)</option>
                <option value="deepseek-r1">DeepSeek R1 (Pure Reasoning Chain)</option>
              </select>
            </div>
            <div>
              <label style="font-size: 13px; color: var(--text-muted); display: block; margin-bottom: 6px;">Cognitive Task Complexity</label>
              <select id="sim-task" style="width: 100%;">
                <option value="tier1_direct">Tier 1: Direct Lookup / Translation</option>
                <option value="tier3_multi_agent">Tier 3: Multi-Agent Consensus</option>
                <option value="tier5_constitutional">Tier 5: Constitutional Reversal / Audit</option>
              </select>
            </div>
          </div>

          <button class="btn" onclick="generateTrace()">Generate Trace Event</button>
        </div>

        <div class="result-box" id="sim-output">Simulated cognition trace event will appear here...</div>
      </div>
    </div>

    <!-- Tab 3: Dependencies -->
    <div id="tab-dependencies" class="tab-pane">
      <div class="card">
        <h2>SHA-Pinned Governance Dependencies</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 16px;">
          Governance continuity mandates SHA-pinned baselines across five foundational repositories:
        </p>

        <table class="dep-table">
          <thead>
            <tr>
              <th>Repository</th>
              <th>Version</th>
              <th>Pinned Git SHA</th>
              <th>Governance Scope</th>
            </tr>
          </thead>
          <tbody>
            {"".join([f'''<tr>
              <td style="font-weight: 700; color: #fff;">{d["repo"]}</td>
              <td style="font-family: var(--font-mono); font-size: 12px;">{d["version"]}</td>
              <td><span class="sha-badge">{d["sha"][:12]}...</span></td>
              <td style="font-size: 12px; color: var(--text-muted);">{d["purpose"]}</td>
            </tr>''' for d in DEPENDENCIES])}
          </tbody>
        </table>
      </div>
    </div>

    <!-- Tab 4: Evolvers -->
    <div id="tab-evolvers" class="tab-pane">
      <div class="card">
        <h2>Evolvers, Detectors &amp; Learning Compounders</h2>
        <div class="grid-2" style="margin-top: 16px;">
          {"".join([f'''<div class="tracer-card">
            <div class="tracer-header">
              <span class="tracer-title">{e["name"]}</span>
              <span class="tracer-cat">{e["type"]}</span>
            </div>
            <p style="font-size: 13px; color: var(--text-muted);">{e["description"]}</p>
          </div>''' for e in EVOLVERS])}
        </div>
      </div>
    </div>

    <!-- Tab 5: JSON CDN Endpoints -->
    <div id="tab-api" class="tab-pane">
      <div class="card">
        <h2>Machine-Readable CDN Schemas</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 16px;">
          Distributed at the Cloudflare edge as static JSON endpoints:
        </p>
        <ul style="margin-left: 20px; font-family: var(--font-mono); font-size: 14px; line-height: 2;">
          <li><a href="/api/data.json" target="_blank" style="color: var(--accent);">/api/data.json</a> &mdash; Master governance intelligence bundle</li>
          <li><a href="/api/tracers.json" target="_blank" style="color: var(--accent);">/api/tracers.json</a> &mdash; 4-plane tracer definitions</li>
          <li><a href="/api/dependencies.json" target="_blank" style="color: var(--accent);">/api/dependencies.json</a> &mdash; SHA-pinned dependency registry</li>
          <li><a href="/api/patterns.json" target="_blank" style="color: var(--accent);">/api/patterns.json</a> &mdash; Evolver and detector specifications</li>
        </ul>
      </div>
    </div>
  </main>

  <footer>
    <div class="container">
      HUMMBL Governance Intelligence &bull; Retroactive Tracing &bull; <a href="https://hummbl.dev" style="color: var(--accent); text-decoration: none;">hummbl.dev</a>
    </div>
  </footer>

  <script>
    function openTab(evt, tabName) {{
      const panes = document.getElementsByClassName("tab-pane");
      for (let i = 0; i < panes.length; i++) panes[i].classList.remove("active");
      const btns = document.getElementsByClassName("tab-btn");
      for (let i = 0; i < btns.length; i++) btns[i].classList.remove("active");
      document.getElementById(tabName).classList.add("active");
      evt.currentTarget.classList.add("active");
    }}

    function generateTrace() {{
      const model = document.getElementById("sim-model").value;
      const task = document.getElementById("sim-task").value;

      const traceId = "trc-" + Math.random().toString(36).substring(2, 10);
      const latency = Math.floor(Math.random() * 400) + 120;
      const tokens = Math.floor(Math.random() * 1200) + 200;

      const trace = {{
        "trace_id": traceId,
        "timestamp": new Date().toISOString(),
        "origin_model": model,
        "task_tier": task,
        "reasoning_steps": 4,
        "token_velocity_tps": (tokens / (latency / 1000)).toFixed(1),
        "total_latency_ms": latency,
        "epistemic_certainty": 0.94,
        "crab_phases": [
          {{"phase": "CHECK", "duration_ms": 15, "status": "PASS"}},
          {{"phase": "REASON", "duration_ms": latency - 45, "status": "CONVERGED"}},
          {{"phase": "ACT", "duration_ms": 20, "status": "EXECUTED"}},
          {{"phase": "BUS", "duration_ms": 10, "status": "CHECKPOINTED"}}
        ],
        "evidence_sha256": "3e9b" + Math.random().toString(16).substring(2, 12)
      }};

      document.getElementById("sim-output").innerText = JSON.stringify(trace, null, 2);
    }}

    // Initial run
    generateTrace();
  </script>
</body>
</html>
"""

def main():
    print("[*] Building hummbl-governance-intelligence static SPA and JSON CDN endpoints...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # 1. HTML index
    html_content = generate_html()
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(f"    - public/index.html ({len(html_content)} bytes)")

    # 2. JSON CDN Endpoints
    master_data = {
        "title": "HUMMBL Governance Intelligence",
        "subdomain": "intelligence.hummbl.dev",
        "version": "1.0.0",
        "tracers": TRACERS,
        "evolvers": EVOLVERS,
        "dependencies": DEPENDENCIES
    }
    (API_DIR / "data.json").write_text(json.dumps(master_data, indent=2), encoding="utf-8")
    print("    - public/api/data.json")

    (API_DIR / "tracers.json").write_text(json.dumps(TRACERS, indent=2), encoding="utf-8")
    print("    - public/api/tracers.json")

    (API_DIR / "dependencies.json").write_text(json.dumps(DEPENDENCIES, indent=2), encoding="utf-8")
    print("    - public/api/dependencies.json")

    (API_DIR / "patterns.json").write_text(json.dumps(EVOLVERS, indent=2), encoding="utf-8")
    print("    - public/api/patterns.json")

    # 3. Security headers & manifest
    headers_content = """/*
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: document-domain=(), geolocation=(), microphone=(), camera=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self';
  Cache-Control: public, max-age=3600
"""
    (PUBLIC_DIR / "_headers").write_text(headers_content.strip() + "\n", encoding="utf-8")

    manifest = {
        "name": "HUMMBL Governance Intelligence",
        "short_name": "Intelligence",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b0f17",
        "theme_color": "#12633c",
        "description": "Retroactive tracing infrastructure and cognition dashboards at intelligence.hummbl.dev"
    }
    (PUBLIC_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("    - public/_headers and public/manifest.json")

    print("[+] hummbl-governance-intelligence build complete.")

if __name__ == "__main__":
    main()
