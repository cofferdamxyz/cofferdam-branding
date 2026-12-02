<!--
  X Article for the Cofferdam account, from the blog post cofferdam.xyz/blog/lockkeeper (cofferdam-pages,
  content/blog/lockkeeper.mdx, published 2026-12-02). Not yet on X.
  Cover: 00-cover.png (5:2). Each [image: …] line marks where a diagram goes; delete the marker after placing it.
  publish.py turns this file and launch-post.md into paste.html, a page to copy from for X's editor: the
  body as rich text, and each code sample for the editor's Insert > Code. Code lines stay within 60 columns
  so they read on a phone without wrapping; publish.py refuses a longer one.

  House rule (the founder, 2026-11-22): purely technical and informational. It explains the pattern, not our
  deployment: no costs, hostnames, resource names, limits, dates, incidents or status of our own stack.

  Differences from the blog post, because X's editor has no table, sub-heading or block quote: the table of the
  four moments is a list, the three client sub-headings are bold lead-ins, the advice comment is a text code
  sample, and the code samples are rewrapped to 60 columns with no line ending in a backslash (X's editor dropped the rest of the article after such a sample on 2026-12-02; publish.py refuses one). Otherwise the text is the post's: change both together.

  "In short" is the post's `summary` frontmatter, word for word: change both together.

  The pictures are rendered by render.py: the cover here, the four diagrams from Lockkeeper's README set
  (social/diagrams/lockkeeper/render.py) at 3200x2400.
-->

# Lockkeeper: telling coding agents what else is in flight before they collide

## In short

- When several coding agents work on the same repository, they find each other's changes only when they push, which is when a conflict costs the most.
- Lockkeeper is a small service that tells each session what else is in flight near its work, before it starts and again before it pushes.
- It also reads the open pull requests and advises in which order they should land. A person still decides.
- It never merges anything and holds no key that could change your code. The only thing it ever holds back is a colliding push, once, on your own machine.
- It is MIT licensed, and the rest of the article shows how to run and use it.

Coding agents produce branches faster than anyone can read them. Two sessions start from the same `main`, both edit the same file, and neither knows about the other until one of them pushes. By then the work is done, the tests have passed, and a rebase means doing part of it again.

[Lockkeeper](https://github.com/cofferdamxyz/lockkeeper) is the service we built for that gap. It tells everyone working on your repositories, people and coding agents alike, what else is being worked on right now, and it reads your open pull requests and advises in which order they should land. It is one Cloudflare Worker that you host in your own account, and it is MIT licensed.

The design rule: awareness, not a lock.

[image: 01-at-a-glance.png]

## Why not a lock

The obvious answer to two agents editing one file is to stop one of them. The usual ways are a lock on a path, a queue every change must wait in, or a bot that merges in order. Each moves the problem instead of removing it:

- **A lock outlives its holder.** An agent that takes a lock and then crashes, runs out of context or is stopped by its person leaves the lock behind. Someone has to notice and clear it.
- **A lock is a guess.** At the start of a task nobody knows exactly which files it will touch. Lock too little and the collision happens anyway; lock too much and unrelated work waits.
- **A service that can block becomes the thing everyone waits on.** When it is slow or down, so is every session.

So Lockkeeper blocks nothing. `main` always wins and branches rebase onto it. A claim says who is about to work somewhere, never that anyone else may not. The brief and the check, the two answers a session reads before it works and before it pushes, both end on the same line:

"Awareness, not a lock: main always wins and branches rebase onto it; nothing here stops you."

If Lockkeeper is down, every session works exactly as it did without it. That property decides most of what follows.

## Four moments to ask

A session asks Lockkeeper at four moments, and each answer is a fact to read:

- **Before you start:** what is in flight near these paths? The answer is a **brief**: branches, pull requests and claims near your work, what landed recently, and which of your paths are sensitive.
- **Before a branch exists:** I am about to work here. The answer is a **claim** with a time to live, so the first hour of work is visible to everyone else too.
- **Before a commit or a push:** what moved under me? The answer is a **check**, read live from GitHub: what `main` gained since your base, and which of those files you also changed.
- **Before anything lands:** what should land next? The answer is **advice**: the order to land the open pull requests in, and for each whether it could land without a person.

The brief is plain text, written to be read by a model or a person:

```text
Lockkeeper: acme/api (main at 9ab12cd, read 2 min ago)
In flight near your work:
- claim "Stream the export instead of buffering":
  claimed by sam@acme.dev, expires in 42 min,
  on `src/routes/export.ts`
- branch `export-queue`: PR #41 "Move the export to
  a queue", CI pass, 3 ahead, 0 behind,
  last commit 3 h ago by dana;
  shares `src/routes/export.ts`
4 other changes in flight elsewhere in the repository.
Landed on main recently (2 files):
- 9ab12cd export: cap the page size
Awareness, not a lock: main always wins and branches
rebase onto it; nothing here stops you.
```

An agent that reads this before it starts can pick a different file, coordinate through the pull request, or start from the other branch. One that ignores it loses nothing it had before.

[image: 02-one-session.png]

## Knowing what is in flight, with no webhook

Lockkeeper learns about your repositories by polling GitHub every five minutes through its own GitHub App. There is no webhook, so there is no public route to receive one and no webhook secret to keep. A branch is compared again only when it or `main` moved, which keeps a quiet repository cheap; open pull requests and their CI are read on every poll.

Polling has one blind spot, and it is the most important one: a branch is invisible until it is pushed, and an agent may work for an hour before it pushes anything. **Claims** cover that window. A claim is a set of paths, a one-line goal and a time to live, an hour by default and four at most. A claim that names its branch is released by the next poll that sees that branch on GitHub. Any other claim expires on its own, so a crashed session cannot leave one behind for long.

Work counts as near yours in two ways:

- **It shares a path** with you: a file, a folder or a glob.
- **It reads alike.** Every branch and claim is embedded with `bge-m3` on Workers AI and stored in Vectorize. When your question states a goal, two changes to the same feature are found even before they share a file, at a cosine of 0.6 or more.

What is not near is counted, not listed, so a brief stays short in a busy repository.

[image: 03-in-flight.png]

## The check reads live

The brief can be up to five minutes old, and that is fine for deciding where to start. It is not fine just before a push. So the check does not use the index: it asks GitHub for one compare from the session's merge base to the default branch, at the moment it is asked, and reports which of the files that moved are files the session also changed.

That one answer is what turns a collision at push time into a rebase before the push.

## Advice: a model proposes, rules can only say no

After each poll, for every repository whose pull requests moved, Lockkeeper takes the open pull requests, drafts included, the oldest twenty first (newer ones wait for a later round), and asks [Clef](https://developers.cloudflare.com/workers-ai/models/clef/), Cloudflare's calibrated decision model, three questions:

- Which pull request should land next?
- Could each one land without a person?
- How much risk does each one carry for the others?

Clef answers with probabilities rather than prose, which is what makes the answers usable as thresholds. Then Lockkeeper's own rules apply, and they can only make the verdict stricter. A pull request is never called eligible to land unattended when:

- CI is not green on its head;
- it touches a path on your sensitive list (every CI workflow by default; add your auth code and your deploy configuration);
- it shares a file with another open pull request;
- `main` changed one of its files after its base, or its base is older than Lockkeeper's record of what landed (fourteen days), so what changed under it is not known;
- it changes 300 files or more, which is all GitHub's compare lists, so a sensitive path could be among those not listed;
- Clef's confidence that it can land unattended is under the threshold, 0.80 by default, or Clef rates its risk to the others above minor, or Clef gave no answer.

The result is one comment per pull request, created once and edited in place as things change:

```text
Lockkeeper advice · 4b5909a

Landing order: 2 of 5 open pull requests in this
repository (after #41).

Unattended-eligible: no. Shares files with #41
(src/routes/export.ts). Clef's unattended 0.62 is
under 0.80.

Risk to the other changes in flight: minor risk
(1.00 of 3). Clef: unattended 0.62, next 0.31.

Advice only: Lockkeeper lands nothing and applies no
label. It rewrites this comment when the head, CI or
the other open pull requests change.
```

"Eligible" is a verdict to read. Nothing lands on its own; a person still decides. Every request to Clef and what became of each pull request is recorded, so the thresholds can later be checked against what people actually landed instead of being guessed once and left alone.

[image: 04-advice.png]

## A service that cannot act

A tool that every agent on your repositories talks to is worth attacking, so Lockkeeper is built so that there is little to take:

- **Its GitHub App can read code and cannot change it.** Metadata, contents and checks are read-only. Pull requests are read and write, and that write is used for the advice comment alone.
- **A test enforces it.** The guard test fails if the Worker binds anything that could act, such as a container, a queue or a workflow, or if the source spells any write to GitHub other than the token request and the comment. A test reads how code is spelled, not what it does, so it is a tripwire rather than a proof. Put the Worker's own source on your sensitive list, so a person reads every change to it.
- **Every route sits behind Cloudflare Access**, and the Worker checks the Access assertion again itself. A person is named by their email, a client by its service token. The `workers.dev` address is off, because it would skip Access.
- **The only secret in the Worker is the App's private key.** Each client keeps its own Access service token.

## Use it from your tools

Every client reaches Lockkeeper the same way, over HTTPS with a Cloudflare Access service token in two headers. Give each client its own token. The samples below read the token's id and secret from `CLIENT_ID` and `CLIENT_SECRET`, and the second reuses the first one's headers.

**Claude Code.** The repository's [`claude-code/`](https://github.com/cofferdamxyz/lockkeeper/tree/main/claude-code) folder has two pieces, and you can use either or both.

- **The MCP server** gives a session seven tools: `brief`, `claim`, `renew_claim`, `release_claim`, `check`, `in_flight` and `landing_order`. The agent calls them when it decides to.
- **The hooks** ([`claude-code/hooks/lockkeeper.mjs`](https://github.com/cofferdamxyz/lockkeeper/blob/main/claude-code/hooks/lockkeeper.mjs), one Node script with no dependencies) make it automatic. At session start the session reads the brief for its repository. Before `git commit` and `git push` it reads the check. If a push would collide with what just landed on `main`, the hook holds that push once and says why, so the session rebases first; the same push goes through the second time.

The hook is the one place anything is ever held, and it fails open. Without its settings it says nothing and exits, each request gives up after four seconds, and `LOCKKEEPER_PUSH=inform` turns the hold off and keeps only the context, so it can never be the reason a session is stuck.

**Any other agent, script or CI job.** It is a small HTTP API. A brief before starting:

```sh
H1="CF-Access-Client-Id: $CLIENT_ID"
H2="CF-Access-Client-Secret: $CLIENT_SECRET"
U="$LOCKKEEPER_URL/v1/brief?repo=api"
U="$U&paths=src/routes/export.ts&goal=stream+the+export"
curl -s -H "$H1" -H "$H2" "$U"
```

A check before a push, with your merge base and the files you changed:

```sh
BASE=$(git merge-base HEAD origin/main)
BODY=$(printf '{"repo":"api","base":"%s",' "$BASE")
BODY="$BODY"'"paths":["src/routes/export.ts"]}'
H3="Content-Type: application/json"
U="$LOCKKEEPER_URL/v1/check"
curl -s -H "$H1" -H "$H2" -H "$H3" -d "$BODY" "$U"
```

The answer's `text` is ready to hand to a model; `collisions` lists the files that moved under you. Any other MCP client can use the same seven tools at `/mcp`.

**A person, or a board.** Open the deployment's address in a browser and sign in through Access. The root is a monitor with no controls on it: the landing queue per repository with each pull request's CI and verdict, the branches in flight and what they share, the claims, and what landed in the last day. A tracker or a bot can read the same picture in one request from `/v1/present`.

## Run your own

You need a Cloudflare account with Workers, D1, Vectorize, Workers AI and Zero Trust, a GitHub organisation, Node 24 and pnpm. In outline:

1. **Create a GitHub App** on your organisation with the webhook off and the permissions above, and install it on the repositories Lockkeeper should watch.
2. **Put an Access application** in front of the hostname, with a policy for the people who may ask and a service-auth policy for your clients' tokens.
3. **Make it yours.** Two files hold an organisation's values, `worker/wrangler.jsonc` and `lockkeeper.config.ts`; no source file does. The smallest configuration names only your organisation. The value worth setting early is your sensitive list.
4. **Create the D1 database and the Vectorize index with its `repo` metadata index, apply the migrations, put the App's key as a secret, and deploy.**
5. **Name your CI job**, so that a head your CI never ran on is not called green because some other app reported success.

The [README](https://github.com/cofferdamxyz/lockkeeper#run-your-own) has every command, and [`DESIGN.md`](https://github.com/cofferdamxyz/lockkeeper/blob/main/DESIGN.md) has every rule of the advising pass and what is stored for how long. The tests run against a faked GitHub and a faked Access team, with no secret.

## What it does not give you

Awareness is a weaker promise than a lock, on purpose. It is worth being exact about where it stops.

- **It cannot stop a collision.** A session that does not ask, or asks and goes ahead anyway, collides exactly as before. Lockkeeper makes the collision visible earlier, which is where it is cheap.
- **The picture can be five minutes old.** The brief comes from the last poll. Only the check reads GitHub live, which is why it is the one to ask before a push. A new claim is found by its paths at once, and by meaning only once its vector is indexed, seconds later.
- **"Green" means what your check runs say.** Anyone who can push a workflow to any branch can write a successful check run onto another commit. That takes push access, and the sensitive list sees only workflow files a pull request itself changes. What covers it is that nothing lands unattended.
- **Commit statuses are not read.** CI that reports through GitHub's older status API rather than check runs is invisible, and a failing status next to a passing check run reads as green.
- **The model starts uncalibrated.** Clef's thresholds are conservative to begin with. Lockkeeper records what it advised and what became of each pull request, but nothing reads that record yet. Comparing the two is how you would tune the thresholds.

## Where to start

1. **Deploy it with the advice comment off** (`advice: { comment: false }` in `lockkeeper.config.ts`) and read the briefs for a week. The advice is still worked out and shown on the monitor, so you can see what it would have said.
2. **Add the hooks to your coding agents**, so nobody has to remember to ask. The check before a push is the answer that reads GitHub live.
3. **Write your sensitive list** before you trust any verdict: CI workflows, auth, deploy configuration, the Worker's own source if you change it.
4. **Then turn the comment on**, and compare what Clef advised with what you actually landed.

None of it stops anyone from working. That is the point: the service that every agent asks is one that can be wrong, slow or down without costing anyone their work.

The code, the README and the design document are on GitHub, under the MIT licence: [github.com/cofferdamxyz/lockkeeper](https://github.com/cofferdamxyz/lockkeeper).

This article is also on the Cofferdam blog, with the diagrams at full size: https://cofferdam.xyz/blog/lockkeeper

<!--
  Alt text for each picture, for X's image description field.

  00-cover.png
  Cofferdam. Awareness, not a lock. Lockkeeper tells coding agents what else is in flight before they collide, on one Cloudflare Worker.

  01-at-a-glance.png
  Lockkeeper at a glance: sessions ask Lockkeeper through Cloudflare Access; Lockkeeper polls GitHub every five minutes and keeps a ledger in D1, vectors in Vectorize and two models on Workers AI; its only write to GitHub is one advice comment; a git push goes straight to GitHub, never through Lockkeeper.

  02-one-session.png
  One session from start to landing, in seven steps across three lanes (Session, Lockkeeper, GitHub): the session asks for a brief, takes a claim, and asks for a check before a commit or a push; Lockkeeper reads GitHub live for that check; the session pushes and opens a pull request, straight on GitHub; the next poll sees the branch and releases its claim; Lockkeeper writes one advice comment on the pull request.

  03-in-flight.png
  How Lockkeeper knows what is in flight, in three rows. The poll, every five minutes with no webhook: list the repositories the GitHub App can see, compare a branch again when it or main moved, record files, merge base, ahead, behind and CI, embed one vector per branch. A claim, for the hour before a branch exists: take it with paths, a goal and a time to live; it shows in every brief that touches those paths; it is released once its branch is on GitHub or it expires. A question: match by shared path, match by meaning (a cosine of 0.6 or more) when the question states a goal, list what is near, count the rest.

  04-advice.png
  From open pull requests to advice. Candidates are the open pull requests from the repository's own branches, drafts included, twenty at most. Clef answers three questions: which lands next, may it land without a person, how much risk to the others. Rules can only say no: CI not green, a sensitive path, a file shared with another pull request, a stale base. The result is the landing order and one comment per pull request, created once and edited in place; the comment is Lockkeeper's only write to GitHub.
-->
