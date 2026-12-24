<!--
  The X thread for the post cofferdam.xyz/blog/development-pipeline, to go out after the post is live.
  Posts are separated by a line holding only ---. Each is 280 characters at most, a link counted as 23
  (publish.py prints the counts). The first stands alone; the last links the article.
  Pictures: 00-cover.png on post 1, 02-coverage.png on post 5, 03-development-build.png on post 6, each with
  its alt text from article.md.

  If the post also goes out as an X Article, X's Publish dialog takes a caption of at most 256 characters
  and adds the link itself: cut the caption from post 1.

  Same rules as the article: no host, address, port, size, provider or cost, and no claim stronger
  than the article's. An offer is not a negotiation (post 4), and each Tailscale session is claimed at one moment only (post 3).

  Optional, as a reply under the thread: Tailscale, Cloudflare Developers, Expo (check each handle on X
  before posting).
-->

1/7

"Post-quantum" is easy to say about a whole development pipeline. It is only true one connection at a time.

So we went through ours: Tailscale, a Cloudflare Tunnel and Expo development builds, with what we checked and what we have not.

---

2/7

We configured the development server's Cloudflare Tunnel in strict post-quantum mode.

At setup, its edge connections used X25519MLKEM768 and ML-DSA-44 certificate authentication. That check covers the connector-to-Cloudflare link.

---

3/7

Our access procedure uses SSH over Tailscale. Public SSH is blocked.

On 23 December the server marked its sessions with one laptop and two phones hybrid-pq, at one moment each. An older client would fall back. We didn't measure SSH's own key exchange.

---

4/7

All four Cofferdam endpoints we tested accepted X25519MLKEM768.

Our test iPhone offered it first to one of them. We didn't record the selected group. The Android app remains unmeasured, and one library offered only classical groups.

---

5/7

Our most useful checklist records each connection we examined, what we measured and what remains unknown.

SSH's own key exchange, the Android app's requests and our connection to Expo's build service are still unmeasured.

---

6/7

For EAS development builds, a script exports pinned app, SDK and tools revisions and verifies a dependency archive. A maintainer reviews the staged inputs before starting the build.

The JavaScript can reach an Android phone through SSH and USB, with no public listener.

---

7/7

The article has the commands, the diagrams, an unreviewed design for a build runner we do not use yet, and what none of this protects you from.

https://cofferdam.xyz/blog/development-pipeline
