# KOTHA S3-W — budget ledger

Date (UTC): see `evidence/w0_timestamp_utc.txt`. Limit set by the author: **10 USD, hard; no increase to 15 USD**.

| Item | Value | Source |
|---|---|---|
| Billing unit | ACU | Devin documentation / tool descriptions |
| Per-ACU price for this organisation | **NOT AVAILABLE** | not in any tool output or document available to this session; the price is set by the account's plan/contract |
| USD usage of this session | **NOT AVAILABLE** | `devin_session_interact get`: no `on_demand_usage_usd` field (only present on Teams plans) |
| ACUs consumed by this session | reported `acus_consumed: 0.0` | `devin_session_interact get`, 2026-11-22 ~10:27 UTC; this value is not credible for a session that has run since 2026-11-21 22:22 UTC, so it cannot be used to monitor spend |
| Remaining quota / balance | **NOT AVAILABLE** | no tool output exposes it |
| Windows machine availability | the environment note says this organisation can run Windows Devin machines (child session, `platform: "windows"`); not exercised | system note |
| Spend in this Gate on Windows | 0 (no Windows session created) | — |
| Usable ACUs = floor((10 USD − spent) / USD per ACU) | **cannot be computed** | price unknown |

## Stop decision

Prompt §0: if the price or usage cannot be determined exactly, do not start billable work, record that it cannot be estimated, ask the author, and stop. Both the price and a reliable usage reading are missing, so **no Windows child session was created**. Verdict: **BUDGET/ACCESS BLOCKED**. No dollar figure is estimated here.

## What is needed to resume (author)

1. The organisation's per-ACU price in USD (from the Devin admin billing page or the contract owner), or an explicit ACU cap the author accepts as ≤ 10 USD.
2. A way to read the Windows child session's consumption during the run (the child's `acus_consumed` in `devin_session_interact get`, or the usage page). If the child also reports 0.0, spend cannot be monitored and the run should be time-boxed by the author instead.
3. Explicit instruction to start. Not resumed automatically, including after any quota reset.

## Update 2026-11-22 ~11:50 UTC — author-supplied billing information and decision

Source: screenshot of Settings > Usage & limits sent by the author (20:45 JST).

| Item | Value |
|---|---|
| Plan | Max, 200 USD/month (renews 2026-12-04); self-serve, no per-ACU price exists for this plan |
| Weekly included quota before S3-W | 5 % used, resets in 7 days |
| On-demand usage (cumulative) before S3-W | 304.01 USD; balance 34.96 USD; auto-reload this cycle 238 / 250 USD |
| How the 10 USD limit is applied | on-demand usage must not rise above 314.01 USD; work inside the weekly quota adds 0 USD on-demand but reduces this week's quota |
| Monitoring | this session cannot read the usage page; the run is time-boxed instead |
| Author decision | start within the quota, time box **60 minutes** (one Windows child session) |

The author is asked to read the same page after the run; the difference is the measured cost.

## Run record

One Windows child session, 11:47:47–12:12 UTC (~25 min, inside the 60-minute box), then put to sleep. Its `acus_consumed` reads 0.0, which is not a usable reading. The cost is the change the author sees on Settings > Usage & limits compared with the values before the run (5 % weekly quota, 304.01 USD on-demand). No dollar figure is estimated here.

## Measured cost (author screenshot, 2026-11-22 21:26 JST; `evidence/author_usage_after_run_IMG_8083.png`)

| Item | Before (20:46 JST) | After (21:26 JST) | Change |
|---|---|---|---|
| Weekly quota used | 5 % | 7 % | +2 percentage points |
| On-demand usage | 304.01 USD | 304.01 USD | 0 USD |
| Balance | 34.96 USD | 34.96 USD | 0 USD |
| Auto-reload this cycle | 238 / 250 USD | 238 / 250 USD | 0 USD |

Additional charge: 0 USD; S3-W stayed inside the included weekly quota. The +2 points cover all of the account's usage in that interval, which includes this parent session as well as the Windows child, so it is an upper bound for the child alone.
