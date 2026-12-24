<!--
  X Article for the Cofferdam account, from the blog post cofferdam.xyz/blog/development-pipeline
  (cofferdam-pages, content/blog/development-pipeline.mdx, written 2026-12-23). Not yet on X; it goes out
  after the post is live on the site.
  Cover: 00-cover.png (5:2). Each [image: …] line marks where a diagram goes; delete the marker after placing it.
  publish.py turns this file and launch-post.md into paste.html, a page to copy from for X's editor: the
  body as rich text, and each code sample for the editor's Insert > Code. Code lines stay within 60 columns
  so they read on a phone without wrapping; publish.py refuses a longer one.

  House rule (the founder, 2026-11-22): the pattern, never our deployment. This post is about our own
  pipeline at the founder's request (2026-12-23), so it says how the parts connect and what was checked, and
  still names no host, address, port, size, provider, region or cost. The founder ruled the same day that
  device lists and Metro forwarding are written as general patterns, and that measured facts keep their date.

  Every post-quantum claim names one hop and its evidence (workspace decision 0118 rule 8). An
  offer is not a negotiation: the iPhone's is written as an offer, to the one Cofferdam endpoint captured. A documented procedure is
  written as a procedure, not as something we observed. Over Tailscale one session each with a
  laptop and two phones is claimed, from the live status of 2026-12-23; SSH's own key exchange is not. Change
  that passage, the summary, the list, 01-connections.png and 02-coverage.png together, and only on a record.

  Differences from the blog post, because X's editor has no table or sub-heading: the table of connections is a
  list with a picture above it, and the sub-headings are bold lead-ins. "Table" becomes "list" in the
  last tip, and the article ends with a link back to the post. Otherwise the text is the post's:
  change both together.

  "In short" is the post's `summary` frontmatter, word for word: change both together.

  The pictures are rendered by render.py.
-->

# Our development pipeline, hop by hop: Tailscale, a post-quantum Cloudflare Tunnel and Expo builds

## In short

- Our development server blocks public SSH. Laptops and phones are set up to reach it over a private network.
- We checked the server's connection to Cloudflare and its private connections to one laptop and two phones, and each agreed its keys in a way designed to resist a future quantum computer.
- Some connections remain unmeasured, and for others we recorded only part of the handshake.
- For Expo development builds, we export pinned versions of the app, our SDK and our tools, and check a dependency archive against the lockfile.
- One part, a separate service that would start those builds, is an unreviewed design and is not in use.

Our development work runs on a Linux server with public SSH blocked. Laptops and phones are set up to reach it over [Tailscale](https://tailscale.com/docs/concepts/what-is-tailscale). For internal web services we configured a [Cloudflare Tunnel](https://developers.cloudflare.com/tunnel/) connector. And the app reaches a phone as an Expo development build.

"Post-quantum" is easy to say about a setup like this as a whole, and the whole is the wrong unit. Each encrypted session has its own security properties. So this is a walk along the connections, one at a time: what each one carries, what we checked, and where our evidence stops.

The design rule: name the hop, then name its protection.

[image: 01-connections.png]

The laptop's and the phones' Tailscale sessions showed hybrid key exchange. We did not measure SSH's own key exchange, which runs inside them.

## Why key exchange comes first

A large quantum computer would break elliptic-curve key exchange. It does not have to exist yet to matter: a recording of traffic protected by vulnerable key exchange could become readable later. Upgrading the connection afterward cannot protect that recording.

The answer in use is a hybrid. X25519MLKEM768 combines the classical X25519 with ML-KEM-768, a parameter set of the key encapsulation NIST standardised in [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final). The hybrid is designed to preserve key-exchange security if either component remains secure.

Signatures are the other half. A forged signature is a problem from the day someone can forge one, not for a recording made before it. That is why key exchange is the part to move first, and why most of this article is about it.

## Two ways in, two jobs

Tailscale is for people and their devices. The tunnel is reserved for internal HTTP services, and SSH does not go through it.

**Laptops and phones, over Tailscale.**

By our access procedure, each laptop or phone gets its own identity on the private network, the tailnet, and opens its own SSH connection to the server. A few habits carry most of the weight:

- **One key per device.** A phone gets its own key and connects directly. A laptop's private key is never copied to it.
- **No passwords.** SSH takes keys only.
- **The host key is checked by hand.** The fingerprint comes from a trusted channel, not from the first connection.
- **The public door closes last.** Block the public SSH port only after a fresh login over the private network has worked, and keep a second way in for recovery.

To limit the impact of a lost phone, its key is tied to its address on the tailnet:

```text
from="PHONE_TAILNET_IP/32",restrict,pty KEY_TYPE PUBLIC_KEY
```

`restrict` disables forwarding, terminal allocation and the user's SSH startup script. `pty` restores terminal allocation. If the phone is lost, that line goes and the device is revoked.

Being on the tailnet is not the same as being allowed. A private service can keep its own short list of approved devices, check each new connection against it, and return no application response to an unlisted device.

What about post-quantum here? WireGuard has no way to negotiate a new algorithm, so Tailscale [extended the handshake in its own implementation](https://tailscale.com/blog/pqc-key-exchange). When two devices both run v1.106 or later, they [add ML-KEM-768 to WireGuard's X25519](https://tailscale.com/docs/concepts/post-quantum-cryptography) automatically. When either device runs an older version, Tailscale falls back to the standard WireGuard handshake, which is not post-quantum.

So we looked at the sessions themselves. `tailscale status --verbose` [marks a connection](https://tailscale.com/changelog) `hybrid-pq` when it uses ML-KEM-768. On 23 December 2026 the server showed that mark for one laptop, one Android phone and one iPhone, at one moment each. The phones had no session open at first, so we started one with a test ping from the server. That is an observation, not a guarantee: an older client would fall back, and we found no strict setting in the documentation we read.

Two limits come from Tailscale's own page: a device's connection to the coordination server is still classical, and Tailscale's signatures are not post-quantum yet.

**Web pages, through a tunnel that refuses to fall back.**

`cloudflared` runs on the server and connects out to Cloudflare. By default it prefers X25519MLKEM768 and falls back to classical encryption if a connection issue occurs. A fallback is the friendly choice, and it means you cannot tell from the configuration which one you got. One flag removes it:

```sh
cloudflared tunnel run --post-quantum TUNNEL_NAME
```

With the flag, `cloudflared` [requires post-quantum key agreement](https://developers.cloudflare.com/tunnel/reference/run-parameters/#post-quantum) and has no classical fallback. From version 2026.12.2 it also authenticates Cloudflare's side with ML-DSA-44 certificates, a post-quantum signature, which Cloudflare still labels beta.

Ours is configured with the flag. At setup, and again on 23 December 2026, we verified both hybrid key exchange, X25519MLKEM768, and ML-DSA-44 certificate authentication on the connector's edge connections.

That check covers the link from the connector to Cloudflare. It says nothing about the browser at the other end, and a connected tunnel does not show that a page behind it is reachable or protected. So these are requirements before any page is published:

- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/) policies must be in place to decide who may open it.
- The service behind the tunnel must [verify the Access assertion](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/) and reject requests with a missing or invalid assertion.
- The page lives on a domain other than the one our passkeys belong to, so internal web previews stay outside the production passkey domain.

## The hosts the app talks to

On 7 December 2026, all four Cofferdam endpoints we tested negotiated X25519MLKEM768 with our test client. You can ask the same of any server, with a version of OpenSSL that knows the group (we used 3.6):

```sh
openssl s_client -connect HOST:443 -groups X25519MLKEM768
```

The `-groups` option puts only X25519MLKEM768 in the client's list of supported groups. Check the reported protocol and the negotiated group before you count the result as a hybrid exchange.

A server that accepts the hybrid is half of a connection. The other half is the client:

- **On our test iPhone, with iOS 26,** we captured the first message of the handshake, the ClientHello. The app's own request to one Cofferdam endpoint, made through the system's networking, offered X25519MLKEM768 first. We did not record which group the server then selected.
- **On Android,** we have no measurement. We built a developer check for the negotiated key exchange, and no result from a phone has been recorded.
- **A library with its own TLS** makes its own choice, whatever the phone does. One of the libraries in our app offered only classical groups in the same capture.

## The connections we checked, and the gaps we found

[image: 02-coverage.png]

- **Development server to Cloudflare:** X25519MLKEM768, with classical fallback turned off. Evidence: strict mode, and checks at setup and on 23 December 2026.
- **One laptop to the server, the Tailscale session:** hybrid, on 23 December 2026. Evidence: Tailscale's status on the server.
- **One Android phone to the server, the Tailscale session:** hybrid, on 23 December 2026. Evidence: Tailscale's status on the server, after a test ping.
- **One iPhone to the server, the Tailscale session:** hybrid, on 23 December 2026. Evidence: Tailscale's status on the server, after a test ping.
- **SSH's own key exchange, inside Tailscale:** not measured.
- **Test iPhone to one Cofferdam endpoint, the app's own request:** offered first. The selected group was not recorded. Evidence: captured ClientHello, 7 December 2026.
- **Android app's own requests to our endpoints:** not measured on a phone. Evidence: separate server tests only.
- **A library in our app with its own TLS:** classical groups only. Evidence: captured ClientHello, 7 December 2026.
- **A device to Tailscale's coordination server:** classical. Evidence: Tailscale's documentation.
- **Browser to Cloudflare, for an internal page:** not measured.
- **Maintainer's Mac to Expo's build service:** not measured.
- **Phone to laptop, over USB:** local USB transport for forwarded traffic.

These are the connections we looked at, not a complete map. They are also about connections, not about the messages people send in Cofferdam. There, the Welcome message that adds a member to a conversation is post-quantum, and group messages are not yet.

## A development build on a phone

A [development build](https://docs.expo.dev/develop/development-builds/introduction/) is our own app with Expo's developer tools inside. JavaScript changes can usually load through Metro, Expo's development server. Changes to native code or native configuration require a new build.

[image: 03-development-build.png]

**The native app, from one commit.**

For an EAS development build, the input is a full commit hash. A script does the staging:

1. It exports the app from Git at that commit, and our SDK and tools at the exact commits the app's CI uses.
2. It checks the one dependency archive it adds against the SHA-512 in the lockfile, and stops if they differ.
3. It puts the result in a new private folder with a Git history of its own and records the pins in the staged app's input manifest.

The export excludes uncommitted files from the original checkout. In our procedure, a maintainer reviews the staged inputs and gets a separate approval before starting the [EAS](https://docs.expo.dev/build/introduction/) build from a Mac. The build uses [internal distribution](https://docs.expo.dev/build/internal-distribution/) and a profile configured to produce an Android APK or a debug build for a registered iPhone. Building locally with Xcode is a separate path that does not go through this export.

The development profile gives a separate app, with its own name, identifier and link scheme. It is set to Base Sepolia, a test network, and the configuration refuses any other chain.

Our rule keeps signing keys and Expo credentials off the development server, out of pull request jobs and away from coding agents. CI generates both native projects and compiles the Android app's Kotlin code, and signs nothing.

**The JavaScript, over a cable.**

Metro serves a development app's JavaScript, so limit which devices can reach it. One pattern for an Android phone is to let Metro listen only on a loopback address. SSH carries the port to a laptop, and `adb` carries it from the laptop to the phone over USB:

```sh
# On the laptop, over the tailnet
ssh -N -L PORT:127.0.0.1:PORT USER@SERVER
# In a second terminal, phone on USB
adb reverse tcp:PORT tcp:PORT
```

To the phone, Metro is then on `localhost`, and Metro needs no public listener. Loopback is still not a lock: other programs on the same machine can reach it.

## Designed, not in use: a runner that starts the builds

Today, in our procedure, a maintainer starts signed development builds from a Mac. We have an unreviewed design for an isolated runner, one job per platform, that would start one signed build from one approval. **It has never been provisioned and has never started a build.**

What the design asks for, before any review:

- **An approval works once.** It fixes the commit and the inputs, it expires, and using it leaves a claim that can be written only once.
- **The approval is read again before each secret.** A withdrawn approval would stop the next gated step, though not work already sent to Expo.
- **The job would stage the commit again itself** and compare the result with what was approved.
- **It would cancel only a build it can prove is its own.** Other builds would be left alone and reported when possible. A failed job could leave no result, which would need a manual check.

It would not remove every trust. Expo's build machine would receive the signing files during the build, and cancelling would not take them back. So the design calls for a dedicated development signer with no production trust.

## What this does not give you

- **An approved device is not an approved app.** A list of devices says which phone is calling, not which program on it. Use disposable identities behind it.
- **Removing a device does not close what is already open.** A check on new connections leaves the old ones running until something drops them.
- **A strict tunnel can be down when a lenient one would be up.** If post-quantum key agreement fails, there is no connection. For a development server, that is the trade we want.

## Where to start

1. **List your connections before you choose a protocol.** Write down both ends of each one. The gaps start to show up in the list.
2. **Turn off the fallback where you control both the flag and the failure.** For a tunnel it is one option.
3. **Test your hosts with a client that offers only the hybrid group,** then look at what your real clients offer. On a tailnet, read the status of each connection, not only the version.
4. **Build from a commit, not from a folder,** and review what was staged before you sign it.
5. **Keep a column for what you have not checked.** It is the most useful part of the list.

This article is also on the Cofferdam blog, with the coverage checklist as a table: https://cofferdam.xyz/blog/development-pipeline

<!--
  Alt text for each picture, for X's image description field.

  00-cover.png
  Cofferdam. Hop by hop. A private tailnet, a Cloudflare Tunnel that refuses classical key exchange, and Expo development builds. X25519MLKEM768, server to Cloudflare, no classical fallback.

  01-connections.png
  The connections we looked at. Three are drawn heavier, because hybrid key exchange was checked on them: the laptop's and the phones' Tailscale sessions with the development server, and the server's tunnel connector to Cloudflare. The others are thin: a captured request from our test iPhone to one Cofferdam endpoint, where the hybrid was offered first and the selected group was not recorded; and a USB cable between phone and laptop. A note at Cloudflare says to require Access before publishing.

  02-coverage.png
  What we checked, and what we did not. Checked on 23 December 2026: development server to Cloudflare, with fallback turned off; the server's Tailscale sessions with one laptop, one Android phone and one iPhone. Not checked or not post-quantum: SSH's own key exchange, not measured; our test iPhone to one Cofferdam endpoint, hybrid offered first and selected group not recorded; the Android app's requests, not measured; an app library with its own TLS, classical only; Tailscale's coordination server, classical; browser to Cloudflare, not measured; maintainer's Mac to Expo's build service, not measured; phone to laptop, local USB transport for forwarded traffic.

  03-development-build.png
  How a development build is made, in two rows. The native app: one full commit hash, Git exports and a verified archive, a review of the staged inputs by a maintainer, and a build on EAS with the development profile. The JavaScript, one pattern for an Android phone: Metro listens on a loopback address, SSH forwards the port to a laptop, a USB cable carries it to an Android phone, and the development build loads it.
-->
