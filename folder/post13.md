<style>
.post13-content > ul, .post13-content > ol { margin: 0 0 22px; }
.post13-content h2 { font-variant-numeric: tabular-nums; }
.p13-fig { margin: 26px 0 26px; overflow-x: auto; }
.p13-fig svg { display: block; width: 100%; min-width: 600px; height: auto; font-family: "IBM Plex Mono", ui-monospace, monospace; }
.p13-live { position: relative; width: 100%; height: 300px; margin: 26px 0; border-top: 1px solid #1a1a1a; border-bottom: 1px solid #1a1a1a; }
.p13-live iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
@media (max-width: 640px) { .p13-live { height: 520px; } }
</style>

Qwen3.8-Flash-Next is 104 GB at 4-bit. My M3 Max has 36 GB of memory. This is how I got it running and why it's slower than I expected.

Code: [qwen3.8-flash-next](https://github.com/DimitriChrysafis/qwen3.8-flash-next). Follow-up: [moe-prefetch](https://github.com/DimitriChrysafis/moe-prefetch).

## 104 GB

<figure class="p13-fig"><svg viewBox="0 0 760 118" role="img" aria-label="To scale: 104 GB checkpoint, 36 GB memory mark, 4.3 GB used per token"><rect x="20.0" y="30.0" width="20.1" height="18.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="40.1" y="30.0" width="470.1" height="18.0" fill="#c0392b" stroke="none" stroke-width="1"/><rect x="510.2" y="30.0" width="221.5" height="18.0" fill="#e4e4e1" stroke="none" stroke-width="1"/><rect x="731.7" y="30.0" width="7.6" height="18.0" fill="#f4f4f2" stroke="none" stroke-width="1"/><text x="20.0" y="20.0" font-size="11" fill="#8a8a8a" text-anchor="start" font-weight="400">the checkpoint, 104 GB</text><text x="46.1" y="43.0" font-size="10.5" fill="#fff" text-anchor="start" font-weight="400">experts 68</text><text x="516.2" y="43.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="400">n-gram table 32</text><line x1="269.2" y1="24.0" x2="269.2" y2="58.0" stroke="#1a1a1a" stroke-width="1.2"/><text x="274.2" y="68.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="400">36 GB, all the memory there is</text><rect x="20.0" y="90.0" width="20.1" height="18.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="40.1" y="90.0" width="9.2" height="18.0" fill="#c0392b" stroke="none" stroke-width="1"/><text x="20.0" y="82.0" font-size="11" fill="#8a8a8a" text-anchor="start" font-weight="400">one token</text><text x="57.8" y="103.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="400">4.3 GB: 2.9 always used + 480 experts</text></svg></figure>

Almost all of it is experts. Each of the 48 layers has 512 of them, and each layer's router picks 10 per token. Attention, the routers, embeddings and the shared experts come to 2.9 GB. Then there's a 32 GB n-gram embedding table that gets read 100 bytes at a time.

A token needs the 2.9 GB plus 480 experts at 2.76 MB each, about 4.3 GB. The 2.9 GB stays in memory. The experts stay on the SSD, with an 8 GiB cache in front of them. MLX is capped at 28 GiB and never went above 12.4 in the benchmarks.

## 48 layers

<figure class="p13-fig"><svg viewBox="0 0 760 84" role="img" aria-label="48 layers: every 4th is full attention, the rest Gated DeltaNet"><rect x="20.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="35.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><circle cx="41.5" cy="46" r="2.5" fill="#c0392b"/><rect x="50.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="65.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="80.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="95.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="110.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="125.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="140.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="155.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="170.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="185.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="200.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="215.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="230.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="245.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="260.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="275.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="290.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="305.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="320.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="335.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="350.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="365.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="380.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="395.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="410.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="425.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="440.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="455.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="470.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="485.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="500.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="515.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="530.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="545.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="560.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="575.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="590.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="605.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="620.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="635.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="650.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="665.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><rect x="680.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="695.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="710.0" y="10.0" width="13.0" height="26.0" fill="#fff" stroke="#1a1a1a" stroke-width="0.8"/><rect x="725.0" y="10.0" width="13.0" height="26.0" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="0.8"/><text x="20.0" y="62.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">white: Gated DeltaNet, fixed-size state. black: full attention, KV cache.</text><text x="20.0" y="77.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">red dot: layer 2 also adds the n-gram embedding.</text></svg></figure>

The context is cheap in memory. 36 of the layers are Gated DeltaNet (linear attention) and keep a fixed-size state, and the 12 full-attention layers have only 2 KV heads, so each token of context is about 24 KB. The residual is 4 parallel streams of 2,560 values, mixed down to one before each block and added back after.

## 16 rows, 10 experts

The n-gram table's 16 row numbers per token are a hash of the last three token IDs, so they're known before layer 1 starts. The runtime reads them while layer 1 computes, and the prefetch hit rate is 100% in every run.

Expert reads can't start early. Layer 30's router needs layer 29's output, so each layer syncs the GPU to get the router's picks before it can issue any reads:

```python
idx = mx.argpartition(-logits, self.top_k - 1, -1)[..., : self.top_k]
mx.eval(idx, weights)                      # GPU sync, 48 times per token
self.store.prepare(self.layer_idx, unique_ids)
```

## 2,764,800 bytes

<figure class="p13-fig"><svg viewBox="0 0 760 92" role="img" aria-label="One expert to scale: nine chunks, three large weight blocks and six thin scale and bias blocks"><rect x="20.0" y="26.0" width="212.3" height="22.0" fill="#c0392b" stroke="none" stroke-width="1"/><rect x="233.3" y="26.0" width="12.3" height="22.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="246.7" y="26.0" width="12.3" height="22.0" fill="#8a8a8a" stroke="none" stroke-width="1"/><text x="20.0" y="18.0" font-size="11" fill="#1a1a1a" text-anchor="start" font-weight="400">gate</text><text x="20.0" y="64.0" font-size="10" fill="#8a8a8a" text-anchor="start" font-weight="400">819,200 + 51,200 + 51,200</text><rect x="260.0" y="26.0" width="212.3" height="22.0" fill="#c0392b" stroke="none" stroke-width="1"/><rect x="473.3" y="26.0" width="12.3" height="22.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="486.7" y="26.0" width="12.3" height="22.0" fill="#8a8a8a" stroke="none" stroke-width="1"/><text x="260.0" y="18.0" font-size="11" fill="#1a1a1a" text-anchor="start" font-weight="400">up</text><text x="260.0" y="64.0" font-size="10" fill="#8a8a8a" text-anchor="start" font-weight="400">819,200 + 51,200 + 51,200</text><rect x="500.0" y="26.0" width="212.3" height="22.0" fill="#c0392b" stroke="none" stroke-width="1"/><rect x="713.3" y="26.0" width="12.3" height="22.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="726.7" y="26.0" width="12.3" height="22.0" fill="#8a8a8a" stroke="none" stroke-width="1"/><text x="500.0" y="18.0" font-size="11" fill="#1a1a1a" text-anchor="start" font-weight="400">down</text><text x="500.0" y="64.0" font-size="10" fill="#8a8a8a" text-anchor="start" font-weight="400">819,200 + 51,200 + 51,200</text><text x="20.0" y="84.0" font-size="10" fill="#8a8a8a" text-anchor="start" font-weight="400">red: packed nibbles, 8 per uint32. black and gray: bf16 scale and bias, one per 64 weights.</text></svg></figure>

One expert, drawn to scale. All 512 experts of a layer are stacked in one tensor per piece, so expert $e$ starts at `data_start + e * row_bytes`. Three projections times weight, scale and bias is nine `pread`s. [`native/rowio.c`](https://github.com/DimitriChrysafis/qwen3.8-flash-next/blob/main/native/rowio.c) does them with the GIL released, and it sorts the rows and merges neighbors into one read. In decode it averages 9.1 preads per expert, so the merging almost never happens.

Every weight is $w = s q + b$ with $q$ from 0 to 15. The C port (below) uses $\sum x(sq+b) = s\sum xq + b\sum x$, which computes $\sum x$ once per group and leaves a single multiply-add per nibble.

## 3,106

8 GiB holds 3,106 experts, about 1 in 8 of the 24,576. To evict, the cache first looks at layers holding more than 1/48 of it, skips anything routed 4 or more times so far, and drops the lowest frequency per byte. The per-layer rule is there because late layers kept pushing out early layers' experts, and a token can't finish without all 48.

During decode, 58% of lookups hit.

## 66 ms

With every expert already cached, a token takes 66 ms. The short benchmark prompt's experts are all cached after two runs, and it decodes at 15 tokens per second. The medium and long prompts don't fit. They decode at 1.38 and 1.13 tokens per second.

<figure class="p13-fig"><svg viewBox="0 0 760 150" role="img" aria-label="Per-token time to scale: 66 ms all cached, 730 ms baseline, 705 ms with predictor"><text x="20.0" y="22.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">all cached</text><rect x="100.0" y="10.0" width="53.2" height="16.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><text x="160.2" y="22.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="600">66 ms</text><text x="20.0" y="64.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">baseline</text><rect x="100.0" y="52.0" width="187.2" height="16.0" fill="#c0392b" stroke="none" stroke-width="1"/><text x="103.0" y="82.0" font-size="9.5" fill="#8a8a8a" text-anchor="start" font-weight="400">waiting on reads 229</text><rect x="288.2" y="52.0" width="134.6" height="16.0" fill="#8a8a8a" stroke="none" stroke-width="1"/><text x="291.2" y="82.0" font-size="9.5" fill="#8a8a8a" text-anchor="start" font-weight="400">eviction ~165</text><rect x="423.8" y="52.0" width="53.2" height="16.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><rect x="478.1" y="52.0" width="13.0" height="16.0" fill="#e4e4e1" stroke="none" stroke-width="1"/><rect x="492.1" y="52.0" width="206.9" height="16.0" fill="#fff" stroke="#bbb" stroke-width="1"/><text x="495.1" y="82.0" font-size="9.5" fill="#8a8a8a" text-anchor="start" font-weight="400">unaccounted ~253</text><text x="706.0" y="64.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="600">730</text><text x="20.0" y="122.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">predictor</text><rect x="100.0" y="110.0" width="64.8" height="16.0" fill="#c0392b" stroke="none" stroke-width="1"/><text x="103.0" y="140.0" font-size="9.5" fill="#8a8a8a" text-anchor="start" font-weight="400">80</text><rect x="165.8" y="110.0" width="512.7" height="16.0" fill="#fff" stroke="#bbb" stroke-width="1"/><text x="168.8" y="140.0" font-size="9.5" fill="#8a8a8a" text-anchor="start" font-weight="400">everything else 625</text><text x="685.5" y="122.0" font-size="10.5" fill="#1a1a1a" text-anchor="start" font-weight="600">705</text></svg></figure>

An uncached token takes 730 ms. That number comes from a 128-token baseline run in moe-prefetch, the follow-up project, which logs decode separately from prefill. 229 ms of it is waiting on reads. I found the rest by reading the code.

`prepare()` sends a layer's misses to the thread pool as one job:

```python
for start in range(0, len(experts), 32):
    self.request_many(layer, experts[start : start + 32])
```

<figure class="p13-fig"><svg viewBox="0 0 760 96" role="img" aria-label="Timeline of one decode layer across threads"><text x="20.0" y="26.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">main</text><line x1="120.0" y1="22.0" x2="740.0" y2="22.0" stroke="#e4e4e1" stroke-width="1"/><text x="20.0" y="56.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">worker 1</text><line x1="120.0" y1="52.0" x2="740.0" y2="52.0" stroke="#e4e4e1" stroke-width="1"/><text x="20.0" y="86.0" font-size="10.5" fill="#8a8a8a" text-anchor="start" font-weight="400">workers 2-6</text><line x1="120.0" y1="82.0" x2="740.0" y2="82.0" stroke="#e4e4e1" stroke-width="1"/><rect x="120.0" y="17.0" width="74.4" height="10.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><text x="157.2" y="13.0" font-size="9.5" fill="#1a1a1a" text-anchor="middle" font-weight="400">router</text><rect x="206.8" y="17.0" width="198.4" height="10.0" fill="#fff" stroke="#c0392b" stroke-width="1" stroke-dasharray="3 2"/><text x="306.0" y="13.0" font-size="9.5" fill="#c0392b" text-anchor="middle" font-weight="400">waits for the whole job</text><rect x="405.2" y="17.0" width="86.8" height="10.0" fill="#1a1a1a" stroke="none" stroke-width="1"/><text x="448.6" y="13.0" font-size="9.5" fill="#1a1a1a" text-anchor="middle" font-weight="400">experts</text><rect x="492.0" y="17.0" width="148.8" height="10.0" fill="#8a8a8a" stroke="none" stroke-width="1"/><text x="566.4" y="13.0" font-size="9.5" fill="#1a1a1a" text-anchor="middle" font-weight="400">cache.put</text><rect x="640.8" y="17.0" width="86.8" height="10.0" fill="#e4e4e1" stroke="none" stroke-width="1"/><text x="684.2" y="13.0" font-size="9.5" fill="#1a1a1a" text-anchor="middle" font-weight="400">stats</text><rect x="206.8" y="47.0" width="186.0" height="10.0" fill="#c0392b" stroke="none" stroke-width="1"/><text x="299.8" y="43.0" font-size="9.5" fill="#c0392b" text-anchor="middle" font-weight="400">gate · up · down for every miss</text><rect x="120.0" y="77.0" width="248.0" height="10.0" fill="#e4e4e1" stroke="none" stroke-width="1"/><text x="244.0" y="73.0" font-size="9.5" fill="#8a8a8a" text-anchor="middle" font-weight="400">heuristic prefetch, 0.5% used</text></svg></figure>

One worker reads them back to back, and the main thread can't start on the first expert until the last one is in. The other workers spend their time on the heuristic prefetch. In that run it made 7,715 reads, which came to 20.5 of the 91.9 GB read during decode, and 39 of them got used.

Then every insert into the full cache does this:

```python
previous_items = self._items.copy()
candidates = [(k, e) for k, e in self._items.items() if not e.pinned]
```

That's a copy and a scan over 3,106 entries, on the main thread, about 260 times per token. Timed in isolation, it's 165 ms per token.

## 80 ms

moe-prefetch trains a small linear model per layer that guesses the next layer's experts from the hidden state, and starts those reads early. It cut read waits from 229 ms to 80 ms per token. Decode on that prompt went from 1.37 to 1.42 tokens per second.

I had guessed the rest was building MLX arrays from the read buffers, but that's 17 ms. Out of 730 ms, 66 is compute, 229 is waiting, 165 is eviction and 17 is arrays. That leaves about 250 ms I can't account for yet.

The predictor's top 10 holds 67% of the experts the next layer actually picks. The heuristic prefetch gets 22%. Layer L+1's own router, run on layer L's hidden state, gets 63% without any training, because each layer only nudges the residual streams a little.

<div class="p13-live"><iframe src="../media/post13/explorer.html?v=8" title="Per-token cost model" loading="lazy"></iframe></div>

This is fitted to the one baseline run. Removing the read waits alone gives 2.0 tokens per second in the model. The real predictor run got 1.42, because wrong guesses added reads and every read is another eviction scan.

## 23 GB

An 86-token prompt reads 23 GB before the first token comes out. Prefill runs the whole prompt in one pass, so each layer needs the union of every token's top 10. That's around 180 experts per layer, against about 64 cache slots per layer (3,106 / 48). Time to first token was 13 to 17 s for short prompts and 72 s for a 724-token one.

## 0.03 tokens per second

The C port in `c/` is the plan for getting rid of Python. It's C11 on Accelerate and runs on the CPU only. The first real-model run did 0.03 tokens per second and produced garbage. Bugs since then:

- prefill wrote n × vocab logits into a buffer sized for one row (ASan found it)
- `q_proj` interleaves q and gate per head, and I was reading it as two blocks
- `partial_rotary_factor` came from the wrong config key, so there was no RoPE at all
- the K cache held raw projections instead of normed, roped keys
- the indexer's block keys were all roped at the same position
- the second n-gram shard was sized total/2, but the table is padded before it's split
- special tokens have to come out before BPE or they merge with their neighbors

It now matches Transformers to 1e-7 on a tiny model. I haven't run the real one again.

## Next

O(1) eviction. Turn off the heuristic prefetch, or replace it with the next layer's router. One read job per expert. Find the missing 250 ms.

```sh
python -m colibri_runtime.cli --model "$MODEL_DIR" \
  --expert-budget-gib 8 --ple-budget-gib 1 --mlx-cache-gib 1 --mlx-memory-gib 28 \
  --io-workers 6 --expert-prefetch 2 --ple-prefetch 8 \
  benchmark --prompt "Explain sparse mixture-of-experts in 200 words." --max-tokens 64
```
