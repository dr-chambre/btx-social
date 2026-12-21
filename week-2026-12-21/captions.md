# Captions Woche 21.–26.12.2026 (Metro-Design)

## BTX 101 · #12 (12-lines)

```
Pick your line 🚇 BTX 101 #12

Four routes into BTX:
⚪ S · Start here: what BTX is, where to ask, how to keep your coins safe
🔵 M · Mine BTX: with a GPU, alone or in a pool
🔷 N · Run a node: keep the network reachable, at home or on a server
🩷 B · Build: send a change to the open-source node software

Every route, step by step: btx-community.com
Questions? Telegram (link in bio)

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #PostQuantum #GPUMining #RunANode #OpenSource #Crypto
```

## BTX 101 · #13 (13-btx1z)

```
Why every address starts with btx1z 🚇 BTX 101 #13

🔹 btx = the network, 1 = separator (like Bitcoin's bc1), z = witness version 2: P2MR, BTX's post-quantum output type (Bech32m).
🔹 A P2MR output stores only a 32-byte Merkle root. Spending uses ML-DSA-44, with hash-based SLH-DSA as a backup.
🔹 Before you send: check that it starts with btx1z, compare characters in the middle too, and send a small test first.

Self-custody guide by Jpp: btx-community.com → Links

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #PostQuantum #P2MR #CryptoSafety #Crypto
```

## BTX 101 · #14 (14-verify)

```
Check before you run 🚇 BTX 101 #14

🔹 A checksum is a fingerprint of a file. If yours matches SHA256SUMS from the official release page, the download arrived intact.
🔹 Linux: sha256sum -c SHA256SUMS --ignore-missing → "OK". macOS: shasum -a 256 <archive> and compare.
🔹 v0.34.18 archives: Linux CPU, Linux CUDA 13, Apple Silicon (macOS 27+, not notarized yet). No Windows build yet.
🔹 v0.34.18 was re-released on 15 Dec, so older checksums no longer match.

SHA256SUMS is not signed yet: it proves integrity, not origin. Download only from github.com/btxchain/btx/releases.

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #RunANode #CryptoSafety #OpenSource #Crypto
```

## BTX 101 · #15 (15-jargon)

```
Mind the jargon 🚇🎄 BTX 101 #15

🔹 Block: a batch of transactions, about every 90 s, 20 BTX to the miner today.
🔹 Halving: every 525,000 blocks the reward halves. Next one expected around mid-2027. Supply ends at 21 million.
🔹 Difficulty: how hard it is to find a block. BTX adjusts it after every block.
🔹 Pool: miners sharing work and rewards. Smaller pools help the network.
🔹 Seed: the words your wallet is made from. Whoever has them owns your coins.
🔹 HTLC: a payment that unlocks with a secret or refunds after a deadline. The basis of SwapNet, still in testing.

Merry Christmas to everyone riding along! 🎄

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #CryptoGlossary #GPUMining #MerryChristmas #Crypto
```

## BTX 101 · #16 (16-snapshots)

```
Catch up in minutes 🚇 BTX 101 #16

🔹 A snapshot is a ready-made BTX data folder at a recent block (about 920 MB), published every day.
🔹 Checked twice: tested in an offline node, then an independent archive node compares it with its own chain and signs it.
🔹 Verify the signature with ssh-keygen -Y verify, then check the file's SHA-256.
🔹 Pruned, for normal nodes and mirrors. Signers should replay the history themselves.

Snapshots: github.com/dr-chambre/btx-snapshots → Releases
Node guide: btx-community.com

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #RunANode #OpenSource #Crypto
```

## BTX 101 · #17 (17-dandelion)

```
Why transactions whisper first 🚇 BTX 101 #17

BTX uses Dandelion++:
🔹 Stem: your transaction is first passed from one node to the next, like a whisper.
🔹 Fluff: then a node broadcasts it to the whole network.
🔹 Safety net: nodes on the stem start a timer (39 s on average, 5–180 s) and broadcast it themselves if it hasn't gone public.

Why? Without it, the first node to announce a transaction is often the sender. If your payment takes a moment to show up in an explorer, that's Dandelion++ at work.

Questions? Telegram (link in bio) · btx-community.com

Not financial advice. Crypto assets carry high risks.

#BTX #BTX101 #Privacy #Dandelion #RunANode #Crypto
```

