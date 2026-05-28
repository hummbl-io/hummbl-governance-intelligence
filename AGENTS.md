# AGENTS.md

Agent guidance and governance for the governance intelligence infrastructure.

## Identity & Purpose

This repo contains the retroactive tracing infrastructure for HUMMBL governance intelligence. It provides the ability to trace, analyze, and learn from governance decisions, model cognition, system architecture, agent behavior, and human operator actions.

## Machine Identity

- **Hostname**: [Not applicable - this is a governance system, not a runtime service]
- **OS**: [Not applicable - this is a governance system, not a runtime service]
- **Role**: Governance intelligence engine for HUMMBL repos

## Agent Role

Agents working in this repo are responsible for:
- Tracing model cognition patterns, reasoning paths, and decision-making processes
- Tracing system architecture changes, dependency updates, and structural evolution
- Tracing agent decisions, reasoning chains, and outcomes
- Tracing human operator actions, approvals, and overrides
- Evolving mental models based on governance intelligence and learning compounding
- Detecting patterns in governance decisions, model cognition, and system architecture
- Compounding learning from governance intelligence across time and agents
- Generating dashboards for cognition, intelligence, and governance

## Session Rules

1. **Always use SHA-pinned dependencies**: Before any tracing, verify that SHA-pinned dependencies (`hummbl-base120-protocol`, `hummbl-basen`, `hummbl-living-ledgers`, `hummbl-primitives`, `hummbl-utf`) are at expected versions
2. **Preserve data integrity**: Tracing data is append-only and should never be modified or deleted
3. **Apply governance pattern**: Use Base120 Chat Protocol v1 governance pattern (SY11) for decision rights distribution
4. **Use appropriate validation mode**: Select full_canon_mode, selected_model_mode, or fast_answer_mode based on tracing stake/risk
5. **Enforce protected invariants**: Never allow protected invariants to be silently changed
6. **Apply stop/adapt criteria**: Stop tracing when stop criteria are triggered, adapt when appropriate
7. **Maintain data provenance**: All tracing data must have clear provenance (source, timestamp, agent)
8. **Generate trace receipts**: Every tracing run must produce a trace receipt with evidence

## Branching and Commit Conventions

- Branch naming: `type/agent/short-desc` (e.g., `feat/claude/cognition-tracer`, `fix/codex/pattern-detector`)
- Commit format: Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `ci:`)
- Merge strategy: squash-merge to `main`; rebase locally before PR
- CI must be green before merge; no direct pushes to `main`

## Testing Conventions

- Test model cognition tracer (traces model cognition patterns correctly)
- Test system architecture tracer (traces architecture changes correctly)
- Test agent decision tracer (traces agent decisions correctly)
- Test human operator tracer (traces operator actions correctly)
- Test mental model evolver (evolves mental models correctly)
- Test pattern detector (detects patterns correctly)
- Test learning compounder (compounds learning correctly)
- Test cognition dashboard (visualizes cognition data correctly)
- Test intelligence dashboard (visualizes intelligence data correctly)
- Test governance dashboard (visualizes governance data correctly)

## Safety Primitives Usage

This system itself applies safety primitives from Base120 Chat Protocol v1:
- **Governance pattern (SY11)**: Decision rights distribution ensures proper authority
- **Mode policy (SY17)**: Three validation modes enable appropriate governance rigor
- **Telemetry schema (SY18)**: Metrics enable measurement of tracing effectiveness
- **Protected invariants**: Rules prevent governance drift
- **Stop/adapt criteria**: Prevent wasted effort and performative rigor

## Multi-Agent Coordination

Agents coordinate via the coordination bus for:
- Tracing run notifications
- Trace receipt posting
- Pattern detection results
- Mental model evolution updates
- Learning compounding updates
- Dashboard generation notifications

Bus identity: `claude-code` (no parentheticals)

## Conventions

- **Python 3.11+** required for tracing scripts
- **Zero third-party runtime deps** for tracing scripts (stdlib only)
- **Imports must be fully qualified** when writing tracing scripts
- **No secrets in code**: All credentials via environment variables
- **Contracts are canonical**: Breaking changes require SemVer major bump
- **Data is append-only**: Never modify or delete tracing data

## Off-limits

- Never modify or delete tracing data
- Never skip data provenance (source, timestamp, agent)
- Never generate trace receipts without tracing evidence
- Never push to `main` directly — PRs only
- Never expose tracing data outside the HUMMBL tailnet
