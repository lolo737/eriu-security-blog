---
title: "RSA Not Broken"
description: RSA-2048 is not a new Blade Runner movie. It's the encryption holding half the internet together, and no, an AI did not just break it.
author: Eriu Technology
date: 2026-12-02
tags: [security-awareness, smb-security]
---

![RSA Not Broken poster](./rsa-not-broken.png)

## The weekend the internet lost the plot

You know the WhatsApp that arrives on a Sunday and starts with *'Have you heard?'* Somebody's cousin's neighbour's friend works in the bank, and the bank is going to close. Nobody has seen anything. Everybody has an opinion. By Monday morning half the road is queuing at the ATM.

That was the internet this weekend. A post went round saying one of the big AI labs had cracked RSA-2048, the encryption behind online banking, VPNs and a good chunk of everything else. Elon Musk, who has never met a rumour he wouldn't amplify, replied that he'd heard it from a few people. *A few people.* No names, no paper, no broken key. Just vibes with a blue tick.

Then Anthropic published four research papers on Monday night and the headlines did what headlines do: they dropped the word *theoretical* and ran with the rest. So here's the real story, how to check what's protecting your bank connection yourself, and the lesson, which is not about maths. **If Elon Musk says it, go and find the source before you share it. We are not on Mars yet, and it's December 2026.**

## What it actually is

RSA is a way of locking things with two keys: a public one anyone can have, and a private one only you hold. It works because multiplying two enormous prime numbers is easy, and working backwards from the answer is brutally hard. The '2048' is the size of the number, about 617 digits long. RSA is mostly used to prove who you are online (the certificate that says your bank's website is really your bank) and to sign software. The newer encryption in the headlines is a different family altogether, called ML-KEM, built on lattice maths and designed to survive quantum computers.

## How it works

1. **A rumour.** Over the weekend of 28 November a post claimed a frontier AI lab had cracked 2048-bit RSA. No lab named. No proof.
2. **A megaphone.** Elon Musk replied that he'd heard it from a few people. That is not a source. That is a pub.
3. **Four papers.** On Monday night Anthropic published four theoretical papers on lattice cryptography, the maths behind ML-KEM and ML-DSA. Not RSA.
4. **A missing word.** Headlines dropped 'theoretical'. Anthropic says at real-world key sizes its method is far slower than existing ones. Nothing was broken.

→ A rumour, a retweet and a missing word. No broken key anywhere.

## Check it yourself

Don't take my word for it, or his. Here's how to see what's protecting your bank connection, in Chrome on a laptop or desktop. I did it for AIB, Bank of Ireland and PTSB, and the results are below:

- **1. Open your bank** — Go to your bank's website in Chrome.
- **2. Inspect** — Right-click the page and choose Inspect.
- **3. Security** — Click the Security tab. Hidden? Try the » menu.
- **4. Read the line** — Read Key exchange. X25519MLKEM768 is the new hybrid.

## ⚠ 'I've heard' is not evidence

Before you change anything, ask three questions: who is the source, where's the paper, and where's the broken key? No answers means it's noise. Don't rip out your encryption on a rumour, and don't ignore the real, slow move to post-quantum either.

## Why it's dangerous

- **Rumours outrun facts.** The tweet took seconds. The correction took days, and half the people who saw one never saw the other.
- **One word changes the story.** 'Theoretical' was doing all the work in those papers, and it was the first thing to go.
- **Scammers love a scare.** Expect 'your bank has been compromised, move your money' texts riding the news. Your bank will never ask you to do that.
- **The real risk is slow.** Quantum computers that can break today's keys don't exist yet, but data stolen now can be stored and read later. That's why the move to post-quantum is already under way.

## How you stop it

- **Check the source** before you share: a named lab, a paper, a proof. 'A few people' is none of those.
- **Read the whole headline,** especially words like 'theoretical', 'could' and 'may'.
- **Keep Chrome and your devices updated.** Your browser can already offer the new hybrid lock. Whether it gets used depends on the website accepting it.
- **Ignore 'move your money' messages.** If you're worried, ring the number on the back of your bank card.
- **Ask your IT person where you use RSA** and what the plan is for moving to post-quantum over the next few years. A to-do list, not a panic.

## Sources

- [Anthropic, formal-math/lattices: the four papers and their Lean 4 formalization (GitHub)](https://github.com/anthropics/formal-math/tree/main/lattices)
- [Anthropic, paper 1: Galactic quasi-polynomial quantum algorithms for integral and module lattices (PDF)](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf)
- [Associated Press (Kaitlyn Huamani): Anthropic says it found a theoretical way to crack encryption that protects the internet](https://apnews.com/article/anthropic-encryption-cryptography-lattice-88c9148acb39fb23fc344f0f53cd1596)
- [Anthropic, the four papers (GitHub folder)](https://github.com/anthropics/formal-math/tree/main/lattices/papers)
- [Cryptography Incident Review Group: Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/)
- [BleepingComputer: Anthropic cryptography disclosure draws backlash after RSA panic](https://www.bleepingcomputer.com/news/security/anthropic-cryptography-disclosure-draws-backlash-after-rsa-panic/)
- [Fortune: After Musk's RSA rumor, Anthropic says unreleased Claude found a theoretical post-quantum attack](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/)
- [The Register: Phew! AI hasn't broken encryption and thrown the world into chaos](https://www.theregister.com/security/2026/12/01/phew-ai-hasnt-broken-encryption-and-thrown-the-world-into-chaos/5313561)
- [Yahoo News Australia: Anthropic's AI has poked new holes in global cyber security](https://au.news.yahoo.com/anthropic-ai-poked-holes-global-011826249.html)
- [Gadget Review: Elon Musk claims he's heard a frontier AI lab may have broken RSA-2048](https://www.gadgetreview.com/elon-musk-claims-hes-heard-a-frontier-ai-lab-may-have-broken-rsa-2048-security)
- [Al Jazeera: Musk says 50-50 chance of sending uncrewed Starship to Mars by late 2026](https://www.aljazeera.com/news/2025/5/30/musk-says-50-50-chance-of-sending-uncrewed-starship-to-mars-by-late-2026)
- [ScienceBlog: SpaceX's Mars deadlines, 2016 to 2028](https://scienceblog.com/t-spacex-mars-deadlines-2016-2018-2022-2026-2028/)
- [Cloudflare: Is your domain using post-quantum encryption?](https://blog.cloudflare.com/post-quantum-visibility/)
- [Google Security Blog: A new path for Kyber on the web](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html)

---

*An Eriu Technology briefing. Awareness and defence only. Check the source, read the whole headline, and be wary of anyone promising you Mars.*
