---
name: "loop"
description: "Runs your content system on a schedule, even with your laptop closed: ideas on the days you pick, scripts for the ones you approve or today's post every morning, a weekly content log with your paid creators' results, a Monday research pack of judged ad concepts, and the videos you mark Ready to post sent to your own Zernio, stopping where you want to say yes. Use when an ask says every Monday, every week, every morning or while I sleep: to automate your content, run a creator program's week by itself, get a research pack every Monday, keep research running, check that a scheduled run worked, or change, pause or stop the schedule."
---

# Loop

**The job:** ideas, scripts and the content log run by themselves and stop only where the user wants to decide. Each run reads the board first, so a status they set there (Approved) is what the next run acts on. Its runs write ideas and scripts, so it needs setup the way they do.

<!-- shared: working-with-vamos -->
## Working with Vamos

- **Setup first.** `get_workspace` tells you whether setup has run: no Vamos settings in its `files` means it hasn't. Ideas need it, and so do hooks and scripts while its `voice` is false, because they're written in the user's voice: say so in one line, then start the setup skill yourself (never ask them to type a command) and carry on with their ask. On an ask about their own brand, every other skill suggests it in one line and goes ahead if they'd rather not.
- **Asks.** One Vamos chat per job (`create_chat`); follow-ups go in it. Add `include_data: true` when you need the rows. The file link holds up to 200 rows, so one ask covers every platform; inline stops at 50 posts (30 ads, creators or formats), so ask per platform only when you read inline. Say "read N of M" when you get fewer. When a poll's answer is saved to a file, read it in parts (jq, or Read with an offset) and don't ask again.
- **The ask decides.** A brand, niche or platform the user names wins over the workspace's, so run their ask as they put it, in the same turn, and write the reply about what they named: the workspace is background, named only when they ask about it. Name the brand, niche and platforms in every Vamos ask, because the workspace may be about another brand. For a niche their brand isn't in, ask about that niche in general, and open the reply with that scope in a few words ("Fitness accounts in general, on TikTok, Instagram and Shorts.").
- **One-off wording.** Say "the last 7 days", "each" or "all". Vamos saves a recurring routine when an ask says every, daily, weekly or schedule, so keep those words for when the user asks for a Vamos routine.
- **Saves.** Write a Brain file or skill with `save_brain_file`, always as its whole text, so read one first to add to it. Report a save only when its `action` comes back or Vamos's answer confirms it.
- **Credits.** Run what the ask needs and report the cost in the recap; ask first only when what they have left is below a step's cost. Credits used is the poll's `creditsCharged`, and what's left is `get_credit_usage`'s balance, read before the recap; when you couldn't read one, say so.
- **Numbers.** Every number you show comes from Vamos (a row or its answer) or your own code, with the date it was read. For the user's own posts and for a playbook or analyze target, compute the account's median yourself: the median views of posts at least 7 days old (views still climb before that), leaving out boosted posts (likes under 0.5% of views, or tagged paid) and reposts (the same caption as an earlier post, within 2 s of its length). A post's views over that median is its outlier score, written "N× outlier": "got 5,974,383 views, a 6.9× outlier: the account's median is 868,629 (its 33 Reels at least 7 days old among the last 40)". Under 1× it's "0.4× outlier" or "under the median". Say "median" and "outlier" even where Vamos's answer says "usual". A younger post that already beats the median shows as "N× outlier so far"; one that doesn't is too early to judge. Elsewhere use Vamos's multiple as the outlier score and say so.
- **Fresh reads.** A cold read is a fresh subagent that sees only the text. Where the host has no subagents, do the same check yourself in a separate pass that reads only that text. The check is your working: the reply carries what passed.

**Where things live.** The user's state is in Vamos, where every host and every Vamos chat can read it and the user can edit it at `https://app.getvamos.ai/brain`: the profile, pillars and Voice page; the Brain files Tracked accounts, Voice examples, Things you've said, What works for me, Marketing plan, Vamos settings, and one dated "Playbook: [brand]" per brand taken apart; and a Brain skill per structure, each named "Structure: [name]". The board (Notion, a Google Sheet, `vamos/board.md` or a Brain file, as Vamos settings says) holds the ideas, hooks, lessons and reviews. To read a Brain file or skill (the voice guide is a file, a structure is a skill), call `get_workspace` with `file` set to its title, without the summary `files` or `skills` shows after it: free, and the full text. Never spend a turn reading one.

**End every run with the recap** in the chat, and as the last line of the page when the skill makes one. Next is the step this skill names, and when it names a choice, offer each. When it can run now, offer it as a question and, on their yes, run it yourself, so they never need to remember a command; when it waits on them or on time (filming, a post's first week), say what and when.

> **Made:** [what, with its link] · **Credits:** [used], [left] left · **Board:** [its link, when there is one] · **Next:** [what it does, in eight words] (`/cracked-marketer:[skill]`). Shall I?
<!-- /shared -->

## Set it up

**1. Ask once,** in one message, and take the steps below after they answer:
> Where should it stop for you?
> 1. After ideas (default): new ideas wait on the board; scripts are written only for the ones you approve.
> 2. After ideas and after scripts: each script waits for your OK too.
> 3. Run everything and show me: it picks the best ideas by your lessons and writes their scripts. Nothing is sent or paid for, and nothing is posted but what you mark Ready to post, once you've said those go out by themselves.
>
> Which days for ideas (default Monday and Thursday), and which day for the content log (default Monday)?

When they asked for a post every morning, that days line offers today's post too: each morning it picks one idea off the board for them, whatever the stop, and writes its hook, script and caption.

With a "Creator program: [brand]" in the Brain and the brief skill in this plugin, add that the content log's day is also the creators' week ([references/creators.md](references/creators.md)): their results, each one's next brief, and the code asks, chases and payout list, all drafted for them to send.

Offer the research pack on the content log's day, an hour after it: the content log's ad week, what their customers say (read again each month) and winning-ad-ideas' concepts, kept by its three blind judges, waiting at To review with their codes. The ad week needs that week's two ad-level Ads Manager exports (Last 7 days and the 7 days before, as the content log asks) in the project folder before the content log runs, and only a Claude Code desktop task sees that folder; elsewhere the pack runs without it and says so. Taken, the Loop line adds `research pack [that day] [an hour after the content log]`, and its task says `run pack`.

**2. Price it** from `get_credit_usage`: an ideas run is about 50 credits, a content log about 15 (about 20 with creators, plus up to 45 for their briefs' research turn: 42 for three creators on 2026-11-12), the research pack up to 60 (up to 110 when its monthly customer read is due); saves are free. Say the week's total against what's left (Free's 200 don't renew). Today's post is one script a morning, about 5 credits, so about 35 a week; it never runs ideas itself. When it doesn't fit, offer fewer ideas days, or today's post on posting days only, and set nothing up until they choose.

**3. Move a local board** off the laptop: to Notion or a Google Sheet when the host has one, else with `save_brain_file` as the Brain file Vamos board, the board word for word.

**4. Save the settings** with `save_brain_file` as Vamos settings: its whole text, with its Approval, Loop and Board lines replaced by these (when you don't know their time zone, drop the brackets rather than describe it):
> Approval: Ask me after ideas. Loop: ideas Monday and Thursday 08:00, content log Monday 10:00 ([their time zone]). Board: [link].

With today's post, the Loop line adds `today daily 07:00`, an hour before any other job.

**5. Schedule one task per job,** an hour or more apart, on the scheduler you pick for them, so they have nothing to choose:
- **Cowork** (the Claude desktop app, claude.ai/download: Scheduled, New task), the default: it runs with the laptop closed and loads the plugins on their claude.ai account, so first add this plugin there (Customize → Plugins → Add marketplace, `LazyLines-App/vamos-plugins`, then Install) and connect Vamos on its Connectors tab.
- **The Claude Code desktop app** (Code: Scheduled, New task, Only on this computer) when a run needs this computer's files (Ads Manager exports in the project folder, or the videos it posts): it loads this laptop's plugins, but runs only while the app is open and the laptop awake; a run it sleeps through runs once on wake.
- **A Claude Code cloud task** (`/schedule`) only when they ask for one. It runs with the laptop closed but loads no plugins: only the claude.ai connectors it includes and the skills committed to its repository. It works once every skill folder beside this one is in that repository's `.claude/skills/` (offer to copy and commit them, again after each plugin update; ask before pushing) and Vamos is added at claude.ai connectors. Its prompt then starts "Use the loop skill:" in place of the command.

`/loop` stops when the session closes. When you can't create the task here, give them each task's days, time and prompt to paste:
> /cracked-marketer:loop run ideas for [brand] ([@handle] on [platforms], [niche]). Board: [link]. Settings: the Vamos settings Brain file. Approval: [setting].

The content log's task says `run content-log`, and today's post's says `run today`. With no scheduler, they run `/cracked-marketer:loop run ideas` by hand, and Vamos's free Weekly brief (Settings → Weekly brief) emails them what's new. Make a Vamos Routine only when they ask: each run spends credits, and one made from here is saved switched off until they turn it on in Vamos.

**6. Check the first run.** Ask them to press Run now on each task (about 50 credits for ideas, 15 for the content log) and answer every Vamos and board tool prompt with always allow: a scheduled run that stops on a permission prompt never finishes. Succeeded only means the session ended (a task that couldn't load the loop still shows it), so the proof is the board: new rows from that run (ideas at To review, or the content log's lessons) and its digest. When they come back, read the board yourself and say which it is; no new row means the task didn't load the loop or Vamos, so name the scheduler from step 5 to move to.

## Each run: `/cracked-marketer:loop run [job]`

A fresh session knows only Vamos settings (`get_workspace` with `file`, free) and the board. Nobody is there to answer, so where a skill would ask, take its default and say so in the digest.

- **ideas:** the rows they set to Approved, each by who makes it: `/cracked-marketer:brief` for a row a creator films (it names a creator, or the Brain has a "Creator program: [brand]" and its Format is one their creators film), `/cracked-marketer:script` for the rest, and a "Meta ad: static" row named in the digest for `/cracked-marketer:make-video`, which prices and asks first. Then `/cracked-marketer:ideas`, whose new ideas wait at To review. On "run everything", run `/cracked-marketer:ideas` first, mark the two or three best by What works for me as Picked (the only status a run sets on its own), then the Picked rows the same way. Then the post job, when Zernio is connected and there are Ready to post rows.
- **today:** one post for today. Take the top row at Approved; with none, the best row at To review by What works for me, marked Picked; with none, the digest says the board is empty until the next ideas day, and the run stops there. Write it the way the ideas job writes an Approved row, caption included, and set it to Script ready. The digest opens on it: the post it builds on, linked, the hook, the script and the caption.
- **post:** (it runs at the end of each ideas run) when Vamos settings' Posting line says Ready to post goes out by itself, `/cracked-marketer:post` plans the board's Ready to post rows into the next free times and sends them; a row with a DEFECT, a FLAG or by hand waits in the digest. Without that line, the digest holds the batch's table and waits for their yes. When the user asks for it ("post whatever I mark ready"), run `/cracked-marketer:post` once now: it connects their Zernio, sets the accounts and times, and writes that line on their yes.
- **content-log:** `/cracked-marketer:content-log` on public numbers, with the Ads Manager exports in the project folder when ads are on. First check the Brain for a "Creator program: [brand]" (`get_workspace`, free): when there is one and this plugin has the brief skill, read [references/creators.md](references/creators.md) before anything else and run all four of its steps, so content-log is its first step and the digest is the one there.
- **pack:** when the newest "Playbook: [their brand]" with customer groups is missing or over 28 days old, `/cracked-marketer:playbook` on their own customers first, its customer read alone. Then `/cracked-marketer:winning-ad-ideas`: its judges read this week's content log (the Reviews row's ad week) and those groups, and its kept concepts wait at To review with their codes. The digest opens on the account's week from that Reviews row: spend and CPA against last week, or "no export this week".

Anything that spends outside Vamos credits, emails, pays or messages someone waits for their yes, and so does a post, except the Ready to post rows their Posting line already said yes to. A run that finds nothing new says so in one line and spends nothing more.

**End with the digest**, as the recap:
> **Waiting for you:** 3 new ideas at To review, 1 script at Script ready · **Credits:** 51 used, 132 left · **Board:** [link] · **Next:** Thursday 08:00. Approve on the board, or reply "approve 1, 3".

To change, pause or stop it, edit or delete the scheduled tasks and update Vamos settings.

If no Vamos tool is connected, say this needs the Vamos connector: in Claude Code, run `/mcp`, pick vamos and sign in; in the Claude app, the Connectors tab of the Cracked marketer plugin (Customize → Plugins), or https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Vamos&connectorUrl=https%3A%2F%2Fmcp.getvamos.ai%2Fmcp
