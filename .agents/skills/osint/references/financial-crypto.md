# Financial and Crypto Module (Archetype: Hybrid — Structural / Graph)

Load this module when the seed or pivot involves public blockchain addresses
(Bitcoin/UTXO, Ethereum/EVM, L2s, Solana/Tron), transaction hashes, ENS/SNS
names, smart contracts, DeFi protocols, public crypto donation/treasury
wallets, open crowdfunding/grant platforms, or on-chain fund-flow tracing.

> **Core Epistemic Split:** On-chain ledger events (block height, timestamp,
> amounts, sender/recipient addresses) are **`A1` (authoritative cryptographic
> facts)**. Real-world **entity ownership / clustering** ("Address X belongs to
> Person/Org Y") is **`Inferred`** unless anchored by a first-party `A2`
> publication, cryptographic signature, or official `A1` registry/sanctions
> listing. Never conflate ledger certainty with attribution certainty!

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** Bitcoin address (`1...`, `3...`, `bc1q...`, `bc1p...`),
Ethereum/EVM address (`0x...`), transaction hash (`txid`), ENS/SNS domain
(`name.eth`, `name.sol`), smart contract address, public donation/treasury
wallet published on a website, OpenCollective/grant slug, or OFAC-listed crypto
address.

**Core questions answered:**
- What is the verifiable on-chain state (balance, total received/sent, tx count, first/last active timestamps, token holdings, EOA vs. smart contract)?
- Is the address verifiably attributed to a real-world entity (`A2` official donation/treasury page, ENS reverse record, `A1` OFAC/court filing), or unattributed?
- Where did funds come from and go (direct hops, exchange hot wallets/deposit addresses, DeFi contracts, bridges, mixers)?
- What open off-chain funding/grant records (e.g., OpenCollective, public foundation grants) corroborate the financial footprint?

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — Classify Address Format & Chain (`Derived`)
Identify the chain and account model before querying:
- **UTXO model (Bitcoin, Litecoin, Zcash transparent):** Multiple inputs and
  outputs per transaction; wallets routinely generate **change addresses** on
  every spend. Address prefixes distinguish type (`1` P2PKH, `3` P2SH, `bc1q`
  Bech32 SegWit, `bc1p` Taproot).
- **Account / EVM model (Ethereum, Arbitrum, Optimism, Polygon, Base, BSC):**
  Single reusable `0x` address across EVM chains—**always check whether the
  same `0x` address is active on multiple EVM chains/L2s**, and check
  `is_contract` immediately (EOA externally owned account vs. multisig/Safe vs.
  DeFi protocol/token contract!).
- **Naming layers:** Resolve ENS (`.eth`) / Unstoppable / Solana SNS names—and
  check **both** forward resolution (`name → 0x...`) and **reverse resolution**
  (`0x... → primary name`), because anyone can point an arbitrary ENS name at
  someone else's address!

### Step 2 — Anchor On-Chain Baseline Summary-First (`A1`)
- **Bitcoin (`mempool.space/api`):** Fetch `/address/<addr>` for `chain_stats`
  (`funded_txo_count`, `funded_txo_sum`, `spent_txo_count`, `spent_txo_sum`,
  current balance in satoshis → convert accurately: `1 BTC = 100,000,000 sats`)
  and `/address/<addr>/txs` (paginated by last `txid` — summarize counts, date
  span, and top flows before enumerating hundreds of txs!).
- **Ethereum / EVM (`eth.blockscout.com/api/v2` and L2 Blockscout instances):**
  Fetch `/addresses/<addr>` for `coin_balance` (`1 ETH = 10^18 wei`),
  `is_contract`, `ens_domain_name`, `name` / `public_tags`, `creator_address_hash`,
  and `implementation_name` (proxy contracts!). Then query `/addresses/<addr>/tokens`
  (ERC-20/NFTs) and `/addresses/<addr>/transactions` + `/token-transfers`
  summary-first.
- **Check contract & protocol identity:** Cross-check protocol/exchange/treasury
  metadata on `https://api.llama.fi/protocols` (DeFiLlama) or Blockscout
  verified contract names.

### Step 3 — Attribution & Off-Chain Corroboration (`A1` / `A2` / `A4`)
- **First-party anchoring (`A2`):** Search the organization/person's official
  website (`/donate`, `/transparency`, GitHub `README`/`FUNDING.yml`, official
  blog, Wayback archives) for verbatim publication of the exact address.
- **Official sanctions / legal anchoring (`A1`):** Search exact address string
  in OFAC SDN digital currency lists, court/forfeiture filings, or regulator
  bulletins.
- **Open crowdfunding & grant records (`A2`/`A4`):** Query OpenCollective
  GraphQL (`api.opencollective.com/graphql/v2`) for public transparent ledgers,
  fiscal hosts, backers, and expenses; cross-check against nonprofit filings
  ([organizations.md](organizations.md)).
- **Search verbatim address string** in quotes via `search_web` and GitHub to
  locate public disclosures, forum signatures, scam reports (`A5` — verify!),
  or block-explorer tags (`A4`).

### Step 4 — Trace Flows with Strict Boundary Discipline (`Derived` / `Inferred`)
- Follow significant inflows/outflows hop-by-hop (keeping `Observed` transfer
  edges strictly distinct from `Inferred` ownership).
- **Recognize hard attribution boundaries (stop attributing ownership here!):**
  1. **Exchange hot wallets & omnibus pools:** Outflows from Binance/Coinbase/
     Kraken hot wallets belong to millions of customers—never link two
     unrelated recipients just because both received funds from the same
     exchange hot wallet! Even when free explorer `name`/`public_tags` are
     empty, treat **behavioral omnibus signatures** as hard stop boundaries:
     rapid automated forwarding (2–60 min) into massive consolidation wallets
     (`>100k–1M+` txs on EVM or `40+` multi-input BTC consolidation sweeps
     carrying thousands of BTC).
  2. **Exchange deposit addresses:** A deposit address belongs operationally to
     the exchange (which sweeps funds to a hot wallet); it reflects a user's
     account *deposit endpoint*, not a self-custodied treasury.
  3. **DEX routers, DeFi pools, bridges & mixers:** Interactions with Uniswap,
     Aave, cross-chain bridges, CoinJoin, or Tornado Cash break naive ownership
     continuity—log the boundary explicitly as `Unknown` beyond the contract
     unless specific bridge/event logs tie the destination deterministically.
  4. **UTXO Common-Input-Ownership Heuristic (CIOH):** Co-spent Bitcoin inputs
     *often* share a wallet controller (`Inferred`), **except** in CoinJoin,
     PayJoin, or batched exchange payouts—check tx structure before inferring
     a cluster!

---

## 3. High-Value Pivot Outputs

| Observed Fact in `financial-crypto` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| Address published on `/donate`, ENS `url`/`com.github`/`com.twitter` text records | Domain ownership, website & GitHub verification | [infrastructure.md](infrastructure.md) / [selectors-and-people.md](selectors-and-people.md) |
| Fiscal host, treasury entity, foundation wallet, or OpenCollective sponsor | Legal entity, Form 990 / statutory accounts | [organizations.md](organizations.md) |
| Deleted donation address or historical treasury announcement | Pre-edit address verification via Wayback `id_` | [archives-historical.md](archives-historical.md) |
| Ransomware payment address or OFAC-sanctioned cluster | Threat-actor claim & breach corroboration | [breaches-and-exposure.md](breaches-and-exposure.md) |

---

## 4. Common Traps and False Positives

- **Address Poisoning & Dusting Attacks:** Scammers send tiny/zero-value
  transfers from vanity lookalike addresses (`0x1234...abcd`) or emit forged
  ERC-20 `Transfer` logs using Unicode-homoglyph token symbols (`Е⁯ΤН⁯`,
  `U⁯S⁯Dꓚ`, `ÚЅDС`)—Blockscout indexes these under `/token-transfers?filter=from`
  so 100% of page 1 can be attacker spoofs! Always verify **`tx.from == target`
  on `/transactions/<txhash>`**, check token contract addresses against
  canonical contracts, inspect `symbol` for non-ASCII homoglyphs, and never
  attribute dust senders to the victim.
- **Forward-Only ENS Spoofing:** Anyone can point `fakeorg.eth` at a target's
  `0x` address, or send spam NFTs/tokens to a famous wallet (`vitalik.eth`).
  Inbound tokens or unreciprocated ENS pointers prove **zero** endorsement or
  ownership by the recipient.
- **Exchange Hot-Wallet Conflation:** Treating an exchange sweep or withdrawal
  wallet (tens of thousands of txs) as a personal wallet of the sender/receiver.
- **Single-Chain Blind Spot on EVM:** Concluding a `0x` address is "empty" or
  "inactive" after checking only Ethereum mainnet when its actual activity
  lives on Arbitrum, Base, Optimism, Polygon, or BSC.
- **Unverified Explorer / Community Tags (`A4`/`A5`):** Crowd-sourced labels on
  block explorers or scam-report sites can be stale or malicious; verify back
  to `A1`/`A2` whenever possible.
- **Unit Conversion Errors:** Always verify decimals (`satoshis / 1e8` for BTC;
  `wei / 1e18` for ETH; per-token `decimals` for ERC-20 — USDC/USDT use `6`,
  not `18`!).

---

## 5. Access-Wall and Dead-End Fallbacks

- **Etherscan / commercial analytics (Arkham, Nansen, Chainalysis) require keys
  or paywalls:** Use key-free **Blockscout v2 REST API** across Ethereum
  (`eth.blockscout.com`) and L2 instances (`optimism.blockscout.com`, etc.),
  plus **Mempool.space** / **Blockstream** for BTC, and log commercial
  clustering databases as `Blocked (paywall)`.
- **L2 Blockscout returns `HTTP 403` Cloudflare challenge or `/counters` returns `500`:**
  Some L2 Blockscout hosts (`base.`, `arbitrum.`, `polygon.blockscout.com`)
  may enforce Cloudflare challenges against scripted HTTP clients, and
  `/addresses/<addr>/counters` can occasionally return `500`. Fall back to
  key-free **public EVM JSON-RPC** (`POST` with `eth_getBalance`,
  `eth_getCode`, `eth_getTransactionCount`) on official/public L2 RPCs
  (`https://mainnet.base.org`, `https://arb1.arbitrum.io/rpc`,
  `https://polygon-bor-rpc.publicnode.com`, `https://mainnet.optimism.io`) to
  verify live multi-chain native balances and contract status passively.
- **High-volume address (>1,000 txs):** Pull summary stats first
  (`/address/<addr>`, `/counters`), sample earliest and most recent pages, and
  explicitly mark tx-level coverage `Partial`.
- **Attribution dead end (unlabeled EOA, mixer, or privacy coin):** Report the
  exact verified on-chain flow (`A1`) honestly and mark real-world owner
  identity `Unknown`—never fabricate attribution.

---

## 6. Verification Checklist

Before finalizing financial or on-chain findings:
- [ ] Did I separate `A1` on-chain ledger facts (txid, block/UTC time, exact amount/decimals) from `Inferred` real-world ownership/clustering?
- [ ] For EVM `0x` addresses, did I check `is_contract` (EOA vs. multisig vs. contract) and note which chain(s) were checked (`Partial` if L2s unchecked)?
- [ ] Did I filter out dust/address-poisoning transfers, spam inbound tokens, and exchange omnibus hot wallets?
- [ ] Did I verify ENS/label attribution via reverse resolution or `A2`/`A1` primary corroboration rather than forward-only pointers?
- [ ] Are exact token decimals (`1e8`, `1e18`, `1e6`) verified before reporting human-readable amounts?

---

## 7. Open Sources, APIs, and Tools Toolbox

| Capability | Direct Endpoint / Source | Auth / Notes |
| :--- | :--- | :--- |
| **Bitcoin Address & TXs** | `https://mempool.space/api/address/<addr>` (& `/txs`, `/utxo`)<br>`https://mempool.space/api/tx/<txid>`<br>Mirror: `https://blockstream.info/api/address/<addr>` | Key-free JSON (`A1` ledger); values in satoshis (`1e8`) |
| **Ethereum & EVM Explorers** | `https://eth.blockscout.com/api/v2/addresses/<0x>` (& `/transactions`, `/token-transfers`, `/tokens`, `/counters`)<br>`https://eth.blockscout.com/api/v2/transactions/<txhash>`<br>Forward ENS: `https://eth.blockscout.com/api/v2/search?q=<name.eth>`<br>L2s: `optimism.blockscout.com` *(check `base.`/`arbitrum.`/`polygon.` for WAF 403)* | Key-free JSON (`A1` ledger + `A4` tags); verify `is_contract`, `ens_domain_name`, `tx.from`, and `decimals` |
| **EVM L2 Public JSON-RPC** | `POST https://mainnet.base.org`, `https://arb1.arbitrum.io/rpc`, `https://polygon-bor-rpc.publicnode.com`, `https://mainnet.optimism.io` | Key-free JSON-RPC (`A1`): `eth_getBalance`, `eth_getCode`, `eth_getTransactionCount` fallback when L2 Blockscout returns `403` |
| **DeFi Protocols & Treasuries** | `https://api.llama.fi/protocols` (and `/protocol/<slug>`) | Key-free JSON (`A4`): protocol chains, TVL, metadata |
| **Open Crowdfunding & Grants** | `POST https://api.opencollective.com/graphql/v2` (`Content-Type: application/json`) | Key-free GraphQL (`A2`): `totalAmountReceived` is gross vs. `totalNetAmountReceived` (net); query `host`/`hostFeePercent` via `... on AccountWithHost` / `... on Host` |
| **Sanctions Crypto Addresses** | OFAC SDN list (`sanctionssearch.ofac.treas.gov`), official DOJ/treasury notices | Authoritative (`A1`) for sanctioned address attribution |

**Local tools to leverage when installed:** `curl`, Python (`json`, `urllib`, `web3` if installed) for exact integer-decimal conversion and pagination summaries.
