---
title: "Fur Coat, No Knickers"
description: What the three big Irish banks' websites say about quantum-proofing, in plain English. A strong lock today. The spare key for tomorrow? Not yet.
author: Eriu Technology
date: 2026-12-02
tags: [security-awareness, smb-security]
---

![Fur Coat, No Knickers poster](./fur-coat-no-knickers.png)

## The house with the gloss door

You know the house on the road with the gloss-black door, the brass knocker, the matching hanging baskets? The whole road is jealous. Then you get a look at the back of it and the gutters are hanging off and there's a mattress in the shed. In Ireland we have a phrase for that, and it's not a polite one: *fur coat and no knickers*. A great impression up front. Not so much when you scratch the surface.

So after a weekend of people panicking about encryption being broken (it wasn't, see *RSA Not Broken*), I did the obvious thing. I opened the websites of AIB, Bank of Ireland and PTSB, opened Chrome's Security tab, and read what's protecting the connection. Eight seconds each. Anyone can do it.

To be fair to them, the basics are sorted: valid certificate, modern TLS, a solid cipher. The knickers are there. They're just last decade's pair. What none of the three showed me is the new post-quantum lock that browsers have been offering for a while now. **Is that a problem today? No. Could it be one down the road? Theoretically.** Keep reading, and keep the word *theoretically* in your pocket.

## What it actually is

When you connect to a website, your browser and the site agree a secret key to scramble everything you send. How they agree it is called the key exchange. The classic way, called X25519, is strong and nothing that exists today can break it. The new way is a hybrid, X25519MLKEM768, which bolts a quantum-resistant lock onto the classic one, so an attacker has to beat both. I'm not saying the banks are insecure. I'm saying the new second lock isn't on the door yet, and the reason it matters is a trick called harvest now, decrypt later.

## How it works

1. **Theoretically, someone records.** Encrypted traffic gets copied today and stored. Not read. Just kept in a box.
2. **Theoretically, the maths cracks.** A big enough quantum computer gets built. None exists today, and the guesses for when run from around 2030 to well after.
3. **Theoretically, the box opens.** The old recordings are unlocked using a method that works against the classic lock, X25519, but not the hybrid.
4. **Theoretically, it matters.** Only if what was recorded is still worth something years later. Account details and personal data can be.

→ Theoretically. Not today. But 'not today' is not a plan.

## What I found

Chrome's Security tab, 2 December 2026, on the banks' public websites. Read the Key exchange line:

- **AIB** — QUIC, X25519, AES-256. No hybrid showing.
- **Bank of Ireland** — TLS 1.3, X25519, AES-128. No hybrid showing.
- **PTSB** — TLS 1.3, X25519, AES-256. No hybrid showing.
- **Good looks like** — X25519MLKEM768: the classic lock plus the new one.

## ⚠ Strong today. Unfinished for tomorrow.

None of this means your money is at risk this week. Plain X25519 can't be broken by any computer that exists. The point is the plan. Ask your bank whether they have one, and ask yourself whether your own website has it.

## Why it's dangerous

- **A smart front end tells you nothing.** The shiny bit you see and the secure bit you can't see are built by different people.
- **Recordings outlive sessions.** A log-in lasts minutes. A copy of it can sit in somebody's storage for years.
- **Nobody knows the date.** Estimates for a machine that could do it run from around 2030 to well after, and a new theoretical result can shift the guess.
- **Big migrations are slow.** Banks run old, tangled, regulated systems. Start late and you finish late.

## How you stop it

- **Ask your bank** if they have a post-quantum plan. One short email. They hear it more than you'd think.
- **Check your own website** the same way, and ask your host or IT provider to switch the hybrid on. Many already offer it.
- **Collect and send less.** Data you never emailed can't be harvested.
- **Keep Chrome and your devices updated,** so you can use the new lock the moment a site offers it.
- **Ignore 'move your money' messages.** Scammers love a scare. If you're worried, ring the number on your card.

## Sources

- [European Commission: Post-Quantum Cryptography](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography)
- [G7 Cyber Expert Group: Roadmap for the transition to post-quantum cryptography in the financial sector (January 2026)](https://www.gov.uk/government/publications/advancing-a-coordinated-roadmap-for-the-transition-to-post-quantum-cryptography-in-the-financial-sector/g7-cyber-expert-group-statement-on-advancing-a-coordinated-roadmap-for-the-transition-to-post-quantum-cryptography-in-the-financial-sector-january-20)
- [Post-Quantum.com: Financial services](https://postquantum.com/cnsa-2-0/financial-services/)
- [SIFMA: Quantum Migration, mapping the emerging landscape](https://www.sifma.org/?p=936936)
- [Decrypt: quantum timelines and harvest now, decrypt later](https://decrypt.co/379167)
- [Cloudflare: Is your domain using post-quantum encryption?](https://blog.cloudflare.com/post-quantum-visibility/)
- [Eriu Technology: RSA Not Broken](https://lolo737.github.io/eriu-security-blog/rsa-not-broken/)

---

*An Eriu Technology briefing. Awareness and defence only. Theoretically. Theoretically. Theoretically. But ask anyway.*
