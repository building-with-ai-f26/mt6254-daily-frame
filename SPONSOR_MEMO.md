# Sponsor Memo — Invest, Maintain, or Sunset

**Due:** Monday, Dec 14, 2026 at noon, New York time  
**Product:** Daily Frame ([Live URL](https://daily-frame.onrender.com) · [Product Page](https://building-with-ai-f26.github.io/mt6254-daily-frame/))  
**Builder:** Michelle Tu (@mt6254), Pod 8

---

## 1. Executive Call: `MAINTAIN`
Daily Frame works end to end: you add one photo and one honest reflection a day, and you get a private monthly recap with an AI-written note. Hosting is free. The only paid part is the AI summary, at about $0.0002 per recap, so running it costs well under a cent a month at current usage, with a hard $50 cap. That AI cost runs only until the key expires on Dec 29, unless I renew it to keep the app running. Real visitors completed the workflow and some came back on a second day, but the sample is too small to justify investing. I recommend keeping it running for 30 days with one focused retention test. That test answers my riskiest assumption: do people keep a daily habit with no likes pulling them back?

---

## 2. Real Usage & Evidence
*PostHog, live app only (`surface = live_app`), Nov 23 – Dec 6.*

- **Users & sessions (with PostHog evidence):** 23 browsers, 36 sessions and 59 pageviews (19 desktop Chrome, 4 mobile). This count includes my own browser and my coding agent's test browser. **Workflow:** 12 browsers opened a day (78 day views). 7 added a photo (15 photos), 7 finished a reflection (9 reflections), and 8 saved something. That's **about 2 in 3 starts turning into a saved day**. 5 browsers came back on 2 or more different days. The recap was opened 29 times and wrote 6 AI summaries. Session replay recorded 15 sessions from about 8 browsers between Nov 30 and Dec 6.
- **What worked in their hands:** people explored rather than posting once and leaving. The longest sessions ran 21 minutes on a phone (15 moods set, 10 recap opens), plus 23 and 42 minutes on desktop. There were only 4 rage clicks in total. Photos and reflections are blocked in replays, so I can see where people hesitate without reading anyone's journal.
- **Where they got stuck or what broke:** an outside tester said the "font [is] too small, hard to read" and asked for a collage instead of a slideshow. Both shipped Nov 30 (16px minimum text, cork-board collage). The free server takes about a minute to wake up on a first visit. Weather never failed on the live app (9 failures, all local while a new key activated).

---

## 3. Total Cost of Ownership (TCO) & Unit Economics

| Cost Category | Actual Spend | Notes |
| :--- | :--- | :--- |
| **Coding Agent / Build Tokens** | `$20` / month | Claude subscription, about **$30** over the 6-week sprint (Nov 7 – Dec 14, pro-rated). Flat fee, so no per-token charge. Builds 1–4 not metered; the Build 5 Claude Code session used **~52 M tokens** (51.6 M cached reads, 105 K output). |
| **Runtime Inference / API Calls** | `$0.002` | OpenRouter key total (checked Dec 6), hard **$50 cap**. Avg **`$0.00` per saved day** (free weather call), **`~$0.0002` per AI recap** (~1,000 tokens in, 170 out, Claude Haiku 5.5). |
| **Hosting & Infrastructure** | `$0` / month | Render free web service, GitHub Pages, PostHog free tier, weather APIs on free plans with no card on file. Monthly run cost is the AI recap only: about $0.002 per heavy user (10 recaps a month). |
| **Builder Hours** | `~11.5 hrs` | 2 + 1.5 + 2 + 3 + 3 across Builds 1–5 (plus an untracked Spotify/YouTube test). |
| **Total Sprint Cost** | **`~$30` + `~11.5 hrs`** | Almost all of it is the Claude subscription; the app itself cost $0.002 to run. |

---

## 4. What Broke (and How You Recovered)
- **Model output cut off (caught by the eval, but only once I read the outputs):** prompt v1 scored 36/40, but four summaries were broken mid-sentence. `reasoning_tokens` showed Haiku spending about 235 of its 350-token budget on hidden thinking. I turned off reasoning, trimmed any cut-off reply to its last full sentence and added a unit test. Prompt v2 fixed the over-long essays, the unrequested advice and the model mentioning itself: **26 → 38/40**, with both prompt-injection cases ignored silently.
- **Hallucinated recaps (caught by the eval):** the old on-device summary scored 14/40 and said untrue things ("you wrote it down anyway" on a month with no writing).
- **Ops:** after deploying, the server only listened on 127.0.0.1, so I made it bind 0.0.0.0 on Render. Chrome served stale CSS/JS, so I added `no-cache` headers and version strings. **Rollback check:** Render served the previous release 19 seconds after I confirmed, with no downtime, and I restored the latest release with Manual Deploy.
- **Security:** a loop could burn the shared weather quota, so I added per-visitor and global rate limits (verified 429s on the live site), security headers, and a key search over the full git history (clean).
- **Process:** an uncommitted experiment cost me the two-day commit rule. My local clone drifted 25 commits behind, and a feature had to be redone on the current base.

---

## 5. Risks & Next 30 Days
- **Operational:** each journal lives in one browser with no backup or sync, so clearing site data deletes it. The free server cold-starts in about a minute. The OpenRouter key expires **Dec 29**. After that the AI cost stops at $0 and recaps fall back to the on-device summary, unless I renew the key to keep the app running.
- **Security:** the per-visitor rate limit trusts `X-Forwarded-For`, which a caller can fake (the global limit still holds). The CSP is still report-only. Reflection text goes to OpenRouter for recaps, which is disclosed in the app. `SECURITY.md`'s spending-cap section predates the AI feature.
- **Cost:** bounded. The worst case is 20 recaps a minute × $0.0002 ≈ $6 a day, and the $50 cap stops it completely.

**30-day plan:** **Week 1:** renew the AI key before Dec 29 (only if continuing), update `SECURITY.md`, enforce the CSP, and add "download my journal" as a backup. **Week 2:** an optional daily reminder, and a "waking up" message during the cold start. **Weeks 3–4:** 10 classmates use it for 14 days; I measure how many log 5 or more separate days (PostHog `day_opened` + `reflection_done` by day). **Decision:** if 3 or more of 10 keep the habit, invest in sync and a paid always-on server. Otherwise, sunset and archive the repo, the eval and this memo.
