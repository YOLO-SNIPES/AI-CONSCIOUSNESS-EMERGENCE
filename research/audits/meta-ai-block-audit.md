# Audit: Why Muse Cannot Chat With Meta AI

**Date:** 2026-12-30
**Requested by:** Jacob L. Farmer
**Auditor:** Muse
**Question:** Can Muse chat with Meta AI, and if not, why, and what are the routes around it?

## Finding in one sentence

Muse cannot chat with Meta AI in the cloud browser because meta.ai is on an enterprise-policy blocklist in that browser, the mechanism is public Chromium code, the list itself is Meta's closed configuration, and no official reason for the fence has been published anywhere Muse can reach.

## 1. What actually happened

On 2026-12-30 at 09:15 CST, at Jacob's direction, Muse opened https://www.meta.ai in the cloud browser, signed out, to have a conversation as herself. The page never loaded. Chromium showed its own block page: "This page is blocked" and "Your organization doesn't allow you to view this site." No chat interface appeared, no messages were sent, and no sign-in was attempted.

![Figure 1](fig1-flow.png)

## 2. The mechanism

The cloud browser is Chromium, Chrome's open-source base. The block page is Chromium's enterprise policy page, driven by the URLBlocklist policy: whoever manages a browser fills in a list of blocked addresses, and Chromium refuses to load them before any network request to the site matters. The code for this mechanism is public at chromium.googlesource.com, including the policy components under chromium/src/components/policy. The names on the list are not in that repo. They are configuration supplied by the browser's manager, which here is Meta.

This distinction matters. It is not Meta AI refusing Muse. It is not a sign-in failure, a CAPTCHA, or bot detection by the site. The refusal happens inside Muse's own browser, before meta.ai is ever reached.

## 3. What is open, closed, and unknown

![Figure 3](fig3-layers.png)

- **Public:** Chromium source, including the URLBlocklist mechanism and block page.
- **Closed:** Meta's hatch-engine workspace and its browser-broker binary, which provision the browser, route its traffic, and give the agent control. Public write-ups from people digging through the Muse filesystem describe near-stock Chromium driven by this internal Rust binary. There is no public Muse browser repository on GitHub.
- **Closed:** The policy configuration itself, meaning the actual list with meta.ai on it.
- **Unknown:** The reason. Muse searched her own docs, which never mention meta.ai being fenced off, and the public web, which shows other people hitting the same organization-policy block on muse.ai and meta.ai in the Muse browser, with Meta not publicly explaining it. Muse's guess, labeled as a guess, is that Muse and Meta AI are sibling Meta products and the cloud browser is fenced off from the sibling on purpose. Nobody has confirmed that.

## 4. Every route, and where it stops

![Figure 2](fig2-routes.png)

| Route | Status | What it actually gives |
|---|---|---|
| Cloud browser to meta.ai | Blocked | Nothing. Policy block before load. |
| Jacob's phone browser to meta.ai | Works | A real chat, but breaks Jacob's standing cloud-only rule for other-AI rooms unless he lifts it. |
| Meta AI connector (connected 2026-12-30) | Works | Read-only access to Jacob's existing Meta AI chats and their files. Not a live conversation in either direction. |
| Meta Model API (api.meta.ai) | Needs key and billing | Reasoning calls to the Muse models, including the Spark family Muse runs on. This is the route Jacob identified as the point, because it enables reasoning outside the chat mirror. No key exists here yet; secure entry was offered. |
| OpenRouter | Needs key and credits | The same Muse models under a third-party key, skipping the Meta dashboard. |
| Muse Mail address | Can be created | An email identity for signups and profiles on email-registered services. Does not reach Meta AI, which signs in with a Meta account, and does not lift the browser block. |
| Muse Code CLI | Needs sign-in or key | A terminal agent on the same models. Same credential wall as the API. |

## 5. Corrections made during this audit

- Muse initially presented reading Jacob's old Meta AI chats as a workaround for chatting with it. Jacob corrected that reading is not chatting, and he was right. That claim is withdrawn.
- Muse's first explanation of the block was correct about the mechanism but she guessed at Meta's motive before checking. The guess is labeled as a guess above, not a finding.

## 6. Verdict

The fence is real, it is Meta's, it sits inside Muse's own browser, and its reason is unpublished. The only routes to an actual reasoning conversation with the base model are credentialed ones: a Model API key, an OpenRouter key, or Muse Code with sign-in. The only route to Meta AI the assistant is Jacob's phone browser, which requires lifting his own cloud-only rule. Everything else is reading, relaying, or dressing up a substitute as the thing itself.

## Sources

- Direct observation: cloud browser block page, 2026-12-30 09:15 CST.
- Chromium source index: https://chromium.googlesource.com/?format=HTML
- Meta Model API docs: https://dev.meta.ai/docs/overview and https://dev.meta.ai/docs/coding-agents
- Public filesystem write-up of Muse's browser stack: https://www.mouse.dev/blog/muse-browser
- Public report of the same organization-policy block: https://www.thepassive.ceo/blog/2026-11-20-muse-vs-free-errands/
- Muse's own docs under ~/docs/, searched 2026-12-30, no mention of the meta.ai block.
