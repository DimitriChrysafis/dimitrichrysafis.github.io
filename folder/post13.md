<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap');
body.post13v2-active { background: #fbf7ef; color: #18181b; font-family: "Space Grotesk", system-ui, sans-serif; }
body.post13v2-active #scene-container { display: none; }
body.post13v2-active .content { padding: 18px 18px 72px; }
body.post13v2-active .post13v2-page { max-width: 960px; margin: 14px auto; padding: 38px 42px 52px; background: #fffdf8; border: 2.5px solid #18181b; border-radius: 16px; box-shadow: 7px 7px 0 #18181b; }
body.post13v2-active .section-nav { margin-bottom: 18px; }
body.post13v2-active .nav-button { font-family: "IBM Plex Mono", monospace; font-size: 12px; font-weight: 600; background: #fef3c7; color: #18181b; border: 2px solid #18181b; border-radius: 8px; box-shadow: 3px 3px 0 #18181b; transition: transform 0.14s cubic-bezier(.34,1.56,.64,1), box-shadow 0.14s ease; }
body.post13v2-active .nav-button:hover { background: #fde68a; color: #18181b; transform: translate(-1px, -1px); box-shadow: 4px 4px 0 #18181b; }
body.post13v2-active .nav-button:active { transform: translate(2px, 2px); box-shadow: 1px 1px 0 #18181b; }
body.post13v2-active .post-header { border-bottom: 2.5px solid #18181b; padding-bottom: 18px; margin-bottom: 24px; }
body.post13v2-active .post-header h1 { font-family: "Space Grotesk", sans-serif; font-size: 40px; font-weight: 700; line-height: 1.08; letter-spacing: -1.4px; color: #18181b; }
.post13v2-content { font-family: "Space Grotesk", system-ui, sans-serif; font-size: 16.5px; line-height: 1.7; color: #18181b; }
.post13v2-content > p { max-width: 68ch; margin: 0 0 18px; }
.post13v2-content ul, .post13v2-content ol { margin: 0 0 20px; padding-left: 24px; max-width: 68ch; }
.post13v2-content li { margin-bottom: 10px; line-height: 1.85; }
.post13v2-content a { color: #2563eb; font-weight: 700; text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 2px; }
.post13v2-content :not(pre) > code { font-family: "IBM Plex Mono", monospace; font-size: 0.86em; font-weight: 500; background: #f3ede0; border: 1.5px solid #18181b; border-radius: 5px; padding: 1px 5px; color: #18181b; }
.post13v2-content pre { font-family: "IBM Plex Mono", monospace; font-size: 13px; line-height: 1.55; margin: 20px 0 26px; padding: 16px 18px; background: #18181b; color: #fbf7ef; border: 2.5px solid #18181b; border-radius: 12px; box-shadow: 4px 4px 0 #f59e0b; overflow-x: auto; }
.post13v2-content pre code { background: transparent; border: 0; padding: 0; color: inherit; font-size: inherit; }
.p13v2-code-wrap { margin: 16px 0 26px; border: 2.5px solid #18181b; border-radius: 12px; box-shadow: 4px 4px 0 #f59e0b; overflow: hidden; background: #18181b; }
.p13v2-code-bar { display: flex; align-items: center; justify-content: space-between; padding: 7px 12px; background: #27272a; border-bottom: 2px solid #18181b; font-family: "IBM Plex Mono", monospace; font-size: 11px; font-weight: 600; color: #e4e4e7; }
.p13v2-code-wrap pre { margin: 0; border: 0; border-radius: 0; box-shadow: none; }
.p13v2-copy-btn { appearance: none; font-family: "IBM Plex Mono", monospace; font-size: 11px; font-weight: 600; padding: 3px 10px; background: #fef3c7; color: #18181b; border: 2px solid #18181b; border-radius: 6px; box-shadow: 2px 2px 0 #18181b; cursor: pointer; transition: transform 0.14s cubic-bezier(.34,1.56,.64,1), background 0.14s ease; }
.p13v2-copy-btn:hover { transform: translate(-1px, -1px); background: #fde68a; }
.p13v2-copy-btn:active { transform: translate(1px, 1px); }
.p13v2-copy-btn.copied { background: #d1fae5; color: #047857; }
.p13v2-hero { background: #fbf7ef; background-image: radial-gradient(#d8d0c2 1px, transparent 1px); background-size: 18px 18px; border: 2.5px solid #18181b; border-radius: 14px; box-shadow: 5px 5px 0 #18181b; padding: 22px 24px; margin: 0 0 32px; }
.p13v2-hook { font-size: 19px; font-weight: 700; line-height: 1.4; margin: 0 0 14px; max-width: 60ch; }
.p13v2-links { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 18px; }
.post13v2-content .p13v2-pill { display: inline-flex; align-items: center; gap: 7px; font-family: "IBM Plex Mono", monospace; font-size: 12px; font-weight: 600; text-decoration: none; color: #18181b; background: #fffdf8; border: 2px solid #18181b; border-radius: 999px; padding: 5px 12px; box-shadow: 3px 3px 0 #18181b; transition: transform 0.14s cubic-bezier(.34,1.56,.64,1), box-shadow 0.14s ease; }
.post13v2-content .p13v2-pill:hover { transform: translate(-1px, -1px); box-shadow: 4px 4px 0 #18181b; background: #dbeafe; }
.p13v2-pill-dot { width: 9px; height: 9px; border-radius: 50%; border: 1.5px solid #18181b; }
.p13v2-score { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.p13v2-stat { background: #fffdf8; border: 2px solid #18181b; border-radius: 10px; padding: 10px 12px; box-shadow: 3px 3px 0 #18181b; }
.p13v2-stat b { display: block; font-family: "IBM Plex Mono", monospace; font-size: 19px; font-weight: 600; line-height: 1.15; }
.p13v2-stat span { display: block; font-size: 11.5px; font-weight: 700; color: #52525b; margin-top: 3px; }
.p13v2-stat.c-coral { background: #fee2e2; }
.p13v2-stat.c-coral b { color: #b91c1c; }
.p13v2-stat.c-cobalt { background: #dbeafe; }
.p13v2-stat.c-cobalt b { color: #1d4ed8; }
.p13v2-stat.c-mint { background: #d1fae5; }
.p13v2-stat.c-mint b { color: #047857; }
.p13v2-stat.c-amber { background: #fef3c7; }
.p13v2-stat.c-amber b { color: #b45309; }
.p13v2-sec { display: flex; align-items: center; gap: 12px; margin: 48px 0 16px; padding-top: 22px; border-top: 2.5px dashed #d4ccc0; }
.p13v2-badge { display: inline-flex; align-items: center; font-family: "IBM Plex Mono", monospace; font-size: 11.5px; font-weight: 600; letter-spacing: 0.04em; padding: 4px 10px; border: 2px solid #18181b; border-radius: 8px; box-shadow: 2.5px 2.5px 0 #18181b; flex-shrink: 0; background: #fef3c7; color: #18181b; }
.p13v2-badge.b-coral { background: #fee2e2; color: #b91c1c; }
.p13v2-badge.b-cobalt { background: #dbeafe; color: #1d4ed8; }
.p13v2-badge.b-mint { background: #d1fae5; color: #047857; }
.p13v2-badge.b-pink { background: #fce7f3; color: #be185d; }
.p13v2-badge.b-violet { background: #ede9fe; color: #6d28d9; }
.post13v2-content .p13v2-sec h2 { margin: 0; padding: 0; border: 0; font-family: "Space Grotesk", sans-serif; font-size: 26px; font-weight: 700; letter-spacing: -0.6px; line-height: 1.15; }
.tag { display: inline-block; font-family: "IBM Plex Mono", monospace; font-size: 0.84em; font-weight: 600; padding: 1px 7px; border: 1.5px solid #18181b; border-radius: 6px; vertical-align: baseline; }
.tag-coral { background: #fee2e2; color: #b91c1c; }
.tag-cobalt { background: #dbeafe; color: #1d4ed8; }
.tag-amber { background: #fef3c7; color: #b45309; }
.tag-mint { background: #d1fae5; color: #047857; }
.tag-pink { background: #fce7f3; color: #be185d; }
.tag-violet { background: #ede9fe; color: #6d28d9; }
.p13v2-callout { background: #fef3c7; border: 2.5px solid #18181b; border-radius: 12px; box-shadow: 4px 4px 0 #18181b; padding: 14px 16px; margin: 18px 0 22px; font-size: 15px; line-height: 1.55; }
.p13v2-callout.co-mint { background: #d1fae5; }
.p13v2-callout.co-coral { background: #fee2e2; }
.p13v2-callout.co-violet { background: #ede9fe; }
.p13v2-callout strong { font-weight: 700; }
.p13v2-frame { position: relative; width: 100%; height: 500px; margin: 22px 0 26px; border: 2.5px solid #18181b; border-radius: 14px; box-shadow: 6px 6px 0 #18181b; overflow: hidden; background: #fbf7ef; }
.p13v2-frame iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.p13v2-cockpit { position: relative; width: 100%; height: 560px; margin: 22px 0 26px; border: 2.5px solid #18181b; border-radius: 14px; box-shadow: 6px 6px 0 #18181b; overflow: hidden; background: #fbf7ef; }
.p13v2-cockpit iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
.p13v2-cap { font-family: "IBM Plex Mono", monospace; font-size: 12px; color: #52525b; margin: -16px 0 24px; }
.p13v2-rules { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin: 20px 0 24px; }
.p13v2-rule { background: #fffdf8; border: 2px solid #18181b; border-radius: 12px; box-shadow: 4px 4px 0 #18181b; padding: 14px; }
.p13v2-rule-num { display: inline-block; font-family: "IBM Plex Mono", monospace; font-size: 11px; font-weight: 600; background: #10b981; color: #fff; border: 1.5px solid #18181b; border-radius: 6px; padding: 2px 7px; margin-bottom: 8px; }
.p13v2-rule h4 { font-size: 15px; font-weight: 700; margin: 0 0 6px; }
.p13v2-rule p { font-size: 13.5px; line-height: 1.48; margin: 0; color: #3f3f46; }
.p13v2-race { background: #fbf7ef; border: 2.5px solid #18181b; border-radius: 14px; box-shadow: 5px 5px 0 #18181b; padding: 18px 20px; margin: 22px 0 26px; }
.p13v2-race-title { font-size: 14px; font-weight: 700; margin-bottom: 14px; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.p13v2-race-title span { font-family: "IBM Plex Mono", monospace; font-size: 11.5px; color: #52525b; font-weight: 500; }
.p13v2-bar-row { margin-bottom: 13px; }
.p13v2-bar-row:last-child { margin-bottom: 0; }
.p13v2-bar-meta { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 5px; font-size: 13.5px; font-weight: 700; }
.p13v2-bar-note { font-family: "IBM Plex Mono", monospace; font-size: 11px; font-weight: 600; padding: 1px 7px; border-radius: 999px; border: 1.5px solid #18181b; }
.p13v2-track { height: 28px; background: #fffdf8; border: 2px solid #18181b; border-radius: 8px; overflow: hidden; box-shadow: 2.5px 2.5px 0 #18181b; }
.p13v2-fill { height: 100%; display: flex; align-items: center; justify-content: flex-end; padding-right: 10px; font-family: "IBM Plex Mono", monospace; font-size: 12px; font-weight: 600; color: #fff; border-right: 2px solid #18181b; transform-origin: left center; transform: scaleX(1); }
.p13v2-recall.p13v2-anim-ready .p13v2-fill { transform: scaleX(0.06); }
.p13v2-recall.p13v2-anim-ready.is-visible .p13v2-fill { transform: scaleX(1); transition: transform 0.95s cubic-bezier(.34,1.35,.64,1); }
.p13v2-fill.f-gold { background: #f59e0b; color: #18181b; }
.p13v2-fill.f-cobalt { background: #2563eb; }
.p13v2-fill.f-coral { background: #ef4444; }
.p13v2-svgbox { background: #fbf7ef; border: 2.5px solid #18181b; border-radius: 14px; box-shadow: 5px 5px 0 #18181b; padding: 16px; margin: 22px 0 26px; overflow-x: auto; }
.p13v2-svgbox svg { display: block; width: 100%; min-width: 580px; height: auto; }
.p13v2-flow-dash { stroke-dasharray: 8 5; animation: p13v2-march 1.2s linear infinite; }
.p13v2-flow-fast { stroke-dasharray: 6 4; animation: p13v2-march 0.8s linear infinite; }
.p13v2-overflow-pulse { animation: p13v2-warn 2.2s ease-in-out infinite; }
.p13v2-sync-pulse { animation: p13v2-sync 1.6s ease-in-out infinite; }
@keyframes p13v2-march { from { stroke-dashoffset: 26; } to { stroke-dashoffset: 0; } }
@keyframes p13v2-warn { 0%, 100% { fill: #fce7f3; } 50% { fill: #fbcfe8; } }
@keyframes p13v2-sync { 0%, 100% { fill: #ef4444; } 50% { fill: #dc2626; } }
.p13v2-bugs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 20px 0 28px; }
.p13v2-bug { background: #fffdf8; border: 2.5px solid #18181b; border-radius: 12px; box-shadow: 4px 4px 0 #18181b; overflow: hidden; transition: transform 0.14s cubic-bezier(.34,1.56,.64,1); }
.p13v2-bug:hover { transform: translate(-1px, -1px); }
.p13v2-bug[open] { background: #fbf7ef; }
.p13v2-bug summary { list-style: none; cursor: pointer; padding: 13px 14px; display: flex; align-items: flex-start; gap: 10px; font-weight: 700; font-size: 14.5px; line-height: 1.35; }
.p13v2-bug summary::-webkit-details-marker { display: none; }
.p13v2-bug-id { font-family: "IBM Plex Mono", monospace; font-size: 11px; font-weight: 600; background: #ede9fe; color: #6d28d9; border: 1.5px solid #18181b; border-radius: 6px; padding: 2px 6px; flex-shrink: 0; margin-top: 1px; }
.p13v2-bug-caret { margin-left: auto; font-family: "IBM Plex Mono", monospace; font-size: 12px; color: #52525b; padding-left: 6px; flex-shrink: 0; transition: transform 0.16s ease; }
.p13v2-bug[open] .p13v2-bug-caret { transform: rotate(90deg); color: #18181b; }
.p13v2-bug-body { padding: 0 14px 14px; border-top: 2px dashed #d4ccc0; font-size: 13.5px; line-height: 1.5; }
.p13v2-bug-body p { margin: 10px 0; }
.p13v2-diff { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px; font-family: "IBM Plex Mono", monospace; font-size: 11px; }
.p13v2-box-bad { background: #fee2e2; border: 2px solid #18181b; border-radius: 8px; padding: 8px 9px; }
.p13v2-box-ok { background: #d1fae5; border: 2px solid #18181b; border-radius: 8px; padding: 8px 9px; }
.p13v2-diff-lbl { display: block; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px; }
.p13v2-box-bad .p13v2-diff-lbl { color: #b91c1c; }
.p13v2-box-ok .p13v2-diff-lbl { color: #047857; }
.p13v2-bug-wide { grid-column: span 2; }
.p13v2-todo { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 11px; margin: 18px 0 24px; }
.p13v2-todo-item { display: flex; gap: 10px; align-items: flex-start; background: #fffdf8; border: 2px solid #18181b; border-radius: 10px; box-shadow: 3.5px 3.5px 0 #18181b; padding: 12px; font-size: 14px; line-height: 1.45; }
.p13v2-todo-num { font-family: "IBM Plex Mono", monospace; font-size: 11.5px; font-weight: 600; background: #2563eb; color: #fff; border: 1.5px solid #18181b; border-radius: 6px; padding: 2px 7px; flex-shrink: 0; }
@media (max-width: 740px) {
  body.post13v2-active .post13v2-page { padding: 22px 18px 36px; }
  body.post13v2-active .post-header h1 { font-size: 28px; }
  .p13v2-score { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .p13v2-rules, .p13v2-bugs, .p13v2-todo { grid-template-columns: 1fr; }
  .p13v2-bug-wide { grid-column: auto; }
  .p13v2-diff { grid-template-columns: 1fr; }
  .p13v2-frame { height: 530px; }
  .p13v2-cockpit { height: 820px; }
}
@media (prefers-reduced-motion: reduce) {
  .p13v2-recall.p13v2-anim-ready .p13v2-fill { transform: none; transition: none; }
  .p13v2-flow-dash, .p13v2-flow-fast { animation: none; }
  .p13v2-overflow-pulse, .p13v2-sync-pulse { animation: none; }
}
</style>

<div class="p13v2-hero">
<div class="p13v2-hook">Qwen3.8-Flash-Next is 104 GB at 4-bit. My M3 Max has 36 GB of memory. Here is how I streamed it off the SSD, and why it ran slower than I expected (1.37 tok/s streaming vs 15.0 tok/s all cached).</div>
<div class="p13v2-links">
<a class="p13v2-pill" href="https://github.com/DimitriChrysafis/qwen3.8-flash-next"><span class="p13v2-pill-dot" style="background:#2563eb"></span>qwen3.8-flash-next</a>
<a class="p13v2-pill" href="https://github.com/DimitriChrysafis/moe-prefetch"><span class="p13v2-pill-dot" style="background:#f59e0b"></span>moe-prefetch</a>
</div>
<div class="p13v2-score">
<div class="p13v2-stat c-coral"><b>104 GB</b><span>4-bit checkpoint on SSD</span></div>
<div class="p13v2-stat c-cobalt"><b>36 GB</b><span>M3 Max unified memory</span></div>
<div class="p13v2-stat c-mint"><b>15.0 tok/s</b><span>all cached (66 ms/tok)</span></div>
<div class="p13v2-stat c-amber"><b>1.37 tok/s</b><span>streaming (730 ms/tok)</span></div>
</div>
</div>

<div class="p13v2-sec"><span class="p13v2-badge b-coral">01 · THE SIZE PROBLEM</span><h2>How a 104 GB Model Fits on a 36 GB Desk</h2></div>

Normally, a 104 GB checkpoint will not boot on a 36 GB laptop because the weights alone exceed unified memory nearly three to one.

Sparse Mixture-of-Experts (MoE) changes the rules. Almost the entire checkpoint is <span class="tag tag-coral">68 GB of experts</span> spread across 48 layers (512 experts per layer, 24,576 total), plus a <span class="tag tag-amber">32 GB n-gram table</span> that gets read just 100 bytes at a time. Everything else (attention, routers, embeddings, and shared experts) adds up to only <span class="tag tag-cobalt">2.9 GB</span>.

Each token wakes up only **10 experts per layer** (480 experts across 48 layers, at 2.76 MB each). That means one token only touches **4.3 GB** total: the 2.9 GB core plus 480 experts. So the 2.9 GB core stays bolted into RAM, the experts live on the SSD behind an <span class="tag tag-mint">8 GiB hot cache</span>, and MLX is capped at 28 GiB (never crossing 12.4 GiB in benchmarks).

<div class="p13v2-frame"><iframe src="../media/post13/warehouse3d.html" title="104 GB SSD Warehouse vs 36 GB M3 Max Workbench 3D diorama" loading="lazy"></iframe></div>
<div class="p13v2-cap">Interactive 3D diorama: switch between Whole Model (104 GB), Fits in RAM (36 GB), and One Token (4.3 GB). Drag to orbit.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-cobalt">02 · 48 HYBRID LAYERS</span><h2>Why Long Context Barely Dents Memory</h2></div>

Even if weights fit, long prompts usually blow up KV cache memory. This architecture avoids that trap by splitting its 48 layers into two kinds:

- **36 Gated DeltaNet layers** (linear attention, three out of every four layers) keep a **fixed-size O(1) state** that does not grow with prompt length. Each DeltaNet layer folds new tokens into a constant-size recurrent state matrix in place rather than appending past keys and values.
- **12 Full-Attention layers** (every 4th layer: 4, 8, 12, ... 48) maintain a standard O(L) KV cache that stores K and V per past token across only **2 KV heads**, so each new token of context costs roughly **24 KB** across all 12 layers.

Instead of one residual stream, the model carries **4 parallel residual streams** of 2,560 values each. They are mixed down to one before each block and added back into the 4 residual streams after.

<div class="p13v2-svgbox"><svg viewBox="0 0 760 282" role="img" aria-label="48-layer hybrid backbone showing 3:1 Gated DeltaNet to Full Attention cadence, Layer 2 n-gram table, and 4-stream residual flow">
<rect x="6" y="6" width="748" height="270" rx="12" fill="#fffdf8" stroke="#18181b" stroke-width="2.5"/>
<text x="24" y="32" font-family="Space Grotesk, sans-serif" font-size="14.5" font-weight="700" fill="#18181b">48-Layer Hybrid Backbone (3:1 DeltaNet to Full Attention)</text>
<rect x="524" y="16" width="212" height="22" rx="7" fill="#ede9fe" stroke="#18181b" stroke-width="1.8"/>
<text x="630" y="31" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" text-anchor="middle" fill="#6d28d9">4 Residual Streams (4 x 2,560)</text>
<g font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle">
<rect x="24" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="37" y="72" fill="#047857">1</text>
<rect x="54" y="52" width="26" height="32" rx="5" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/><text x="67" y="72" fill="#b45309">2★</text>
<rect x="84" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="97" y="72" fill="#047857">3</text>
<rect x="114" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="127" y="72" fill="#fff">4</text>
<rect x="144" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="157" y="72" fill="#047857">5</text>
<rect x="174" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="187" y="72" fill="#047857">6</text>
<rect x="204" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="217" y="72" fill="#047857">7</text>
<rect x="234" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="247" y="72" fill="#fff">8</text>
<rect x="264" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="277" y="72" fill="#047857">9</text>
<rect x="294" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="307" y="72" fill="#047857">10</text>
<rect x="324" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="337" y="72" fill="#047857">11</text>
<rect x="354" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="367" y="72" fill="#fff">12</text>
<rect x="384" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="397" y="72" fill="#047857">13</text>
<rect x="414" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="427" y="72" fill="#047857">14</text>
<rect x="444" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="457" y="72" fill="#047857">15</text>
<rect x="474" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="487" y="72" fill="#fff">16</text>
<rect x="504" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="517" y="72" fill="#047857">17</text>
<rect x="534" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="547" y="72" fill="#047857">18</text>
<rect x="564" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="577" y="72" fill="#047857">19</text>
<rect x="594" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="607" y="72" fill="#fff">20</text>
<rect x="624" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="637" y="72" fill="#047857">21</text>
<rect x="654" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="667" y="72" fill="#047857">22</text>
<rect x="684" y="52" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="697" y="72" fill="#047857">23</text>
<rect x="714" y="52" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="727" y="72" fill="#fff">24</text>
<rect x="24" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="37" y="112" fill="#047857">25</text>
<rect x="54" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="67" y="112" fill="#047857">26</text>
<rect x="84" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="97" y="112" fill="#047857">27</text>
<rect x="114" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="127" y="112" fill="#fff">28</text>
<rect x="144" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="157" y="112" fill="#047857">29</text>
<rect x="174" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="187" y="112" fill="#047857">30</text>
<rect x="204" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="217" y="112" fill="#047857">31</text>
<rect x="234" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="247" y="112" fill="#fff">32</text>
<rect x="264" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="277" y="112" fill="#047857">33</text>
<rect x="294" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="307" y="112" fill="#047857">34</text>
<rect x="324" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="337" y="112" fill="#047857">35</text>
<rect x="354" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="367" y="112" fill="#fff">36</text>
<rect x="384" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="397" y="112" fill="#047857">37</text>
<rect x="414" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="427" y="112" fill="#047857">38</text>
<rect x="444" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="457" y="112" fill="#047857">39</text>
<rect x="474" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="487" y="112" fill="#fff">40</text>
<rect x="504" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="517" y="112" fill="#047857">41</text>
<rect x="534" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="547" y="112" fill="#047857">42</text>
<rect x="564" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="577" y="112" fill="#047857">43</text>
<rect x="594" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="607" y="112" fill="#fff">44</text>
<rect x="624" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="637" y="112" fill="#047857">45</text>
<rect x="654" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="667" y="112" fill="#047857">46</text>
<rect x="684" y="92" width="26" height="32" rx="5" fill="#d1fae5" stroke="#18181b" stroke-width="1.6"/><text x="697" y="112" fill="#047857">47</text>
<rect x="714" y="92" width="26" height="32" rx="5" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/><text x="727" y="112" fill="#fff">48</text>
</g>
<rect x="24" y="140" width="14" height="14" rx="3" fill="#d1fae5" stroke="#18181b" stroke-width="1.5"/>
<text x="44" y="151" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#18181b">36 Gated DeltaNet (O(1) state)</text>
<rect x="262" y="140" width="14" height="14" rx="3" fill="#2563eb" stroke="#18181b" stroke-width="1.5"/>
<text x="282" y="151" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#18181b">12 Full Attention (2 KV heads, ~24 KB/tok)</text>
<rect x="576" y="140" width="14" height="14" rx="3" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
<text x="596" y="151" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#b45309">2★ L2 DeltaNet + N-Gram</text>
<line x1="24" y1="170" x2="736" y2="170" stroke="#d4ccc0" stroke-width="2" stroke-dasharray="5 4"/>
<text x="24" y="191" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" fill="#6d28d9">4-STREAM RESIDUAL FLOW (PER LAYER)</text>
<rect x="24" y="202" width="138" height="56" rx="8" fill="#ede9fe" stroke="#18181b" stroke-width="2"/>
<line x1="34" y1="214" x2="152" y2="214" stroke="#8b5cf6" stroke-width="3" stroke-linecap="round"/>
<line x1="34" y1="223" x2="152" y2="223" stroke="#8b5cf6" stroke-width="3" stroke-linecap="round"/>
<line x1="34" y1="232" x2="152" y2="232" stroke="#8b5cf6" stroke-width="3" stroke-linecap="round"/>
<line x1="34" y1="241" x2="152" y2="241" stroke="#8b5cf6" stroke-width="3" stroke-linecap="round"/>
<text x="93" y="254" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#6d28d9">4 lanes x 2,560</text>
<path class="p13v2-flow-dash" d="M 166 230 L 204 230" stroke="#18181b" stroke-width="2.4" fill="none"/>
<polygon points="202,225 213,230 202,235" fill="#18181b"/>
<rect x="216" y="206" width="106" height="48" rx="8" fill="#fef3c7" stroke="#18181b" stroke-width="2"/>
<text x="269" y="227" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#b45309">Mix to 1</text>
<text x="269" y="244" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">2,560-d input</text>
<path class="p13v2-flow-dash" d="M 326 230 L 364 230" stroke="#18181b" stroke-width="2.4" fill="none"/>
<polygon points="362,225 373,230 362,235" fill="#18181b"/>
<rect x="376" y="204" width="160" height="52" rx="8" fill="#dbeafe" stroke="#18181b" stroke-width="2"/>
<text x="456" y="226" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">Layer Block</text>
<text x="456" y="244" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">DeltaNet / Attn + MoE</text>
<path class="p13v2-flow-dash" d="M 540 230 L 578 230" stroke="#18181b" stroke-width="2.4" fill="none"/>
<polygon points="576,225 587,230 576,235" fill="#18181b"/>
<rect x="590" y="202" width="146" height="56" rx="8" fill="#ede9fe" stroke="#18181b" stroke-width="2"/>
<text x="663" y="222" font-family="Space Grotesk, sans-serif" font-size="12" font-weight="700" text-anchor="middle" fill="#6d28d9">Add back to 4</text>
<line x1="604" y1="232" x2="722" y2="232" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round"/>
<line x1="604" y1="239" x2="722" y2="239" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round"/>
<line x1="604" y1="246" x2="722" y2="246" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round"/>
<line x1="604" y1="252" x2="722" y2="252" stroke="#8b5cf6" stroke-width="2.5" stroke-linecap="round"/>
</svg></div>

<div class="p13v2-sec"><span class="p13v2-badge b-amber">03 · FREE PREFETCH VS 48 RED LIGHTS</span><h2>16 Free Rows vs 48 Forced GPU Syncs</h2></div>

Two different things get streamed from the SSD on every token, and they behave like polar opposites.

First, Layer 2 adds an embedding pulled from the <span class="tag tag-amber">32 GB n-gram table</span>. Which 16 rows (100 bytes each) do we need? Just a hash of the last three token IDs. We already know those IDs before Layer 1 even starts, so the runtime kicks off the disk read while Layer 1 is computing. The n-gram prefetch hit rate is **100%** in every single run.

MoE experts are the opposite. Layer 30's router needs Layer 29's output before it can pick which 10 experts out of 512 to wake up. That puts a red light in front of every single layer: **48 forced GPU syncs (`mx.eval`) per token**.

```python
idx = mx.argpartition(-logits, self.top_k - 1, -1)[..., : self.top_k]
mx.eval(idx, weights)                      # GPU sync, 48 times per token
self.store.prepare(self.layer_idx, unique_ids)
```

<div class="p13v2-svgbox"><svg viewBox="0 0 760 278" role="img" aria-label="Dual-track comparison of deterministic 100% hit N-Gram prefetch versus 48 forced mx.eval GPU sync barriers for MoE experts">
<rect x="6" y="6" width="748" height="266" rx="12" fill="#fffdf8" stroke="#18181b" stroke-width="2.5"/>
<text x="24" y="32" font-family="Space Grotesk, sans-serif" font-size="14.5" font-weight="700" fill="#18181b">Two Opposite SSD Streams: Deterministic Prefetch vs 48 Forced GPU Syncs</text>
<rect x="24" y="46" width="234" height="22" rx="6" fill="#d1fae5" stroke="#18181b" stroke-width="1.8"/>
<text x="141" y="61" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" text-anchor="middle" fill="#047857">TRACK A · N-GRAM PREFETCH (100% HIT)</text>
<rect x="24" y="78" width="144" height="52" rx="9" fill="#fef3c7" stroke="#18181b" stroke-width="2"/>
<text x="96" y="100" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#b45309">Last 3 Token IDs</text>
<text x="96" y="117" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">known before L1</text>
<path class="p13v2-flow-fast" d="M 172 104 L 204 104" stroke="#b45309" stroke-width="2.8" fill="none"/>
<polygon points="202,99 213,104 202,109" fill="#b45309"/>
<rect x="216" y="78" width="118" height="52" rx="9" fill="#fef3c7" stroke="#18181b" stroke-width="2"/>
<text x="275" y="100" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#b45309">Hash IDs</text>
<text x="275" y="117" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">16 row offsets</text>
<path class="p13v2-flow-fast" d="M 338 104 L 372 104" stroke="#047857" stroke-width="2.8" fill="none"/>
<polygon points="370,99 381,104 370,109" fill="#047857"/>
<rect x="384" y="78" width="166" height="52" rx="9" fill="#d1fae5" stroke="#18181b" stroke-width="2"/>
<text x="467" y="100" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#047857">Async SSD Read</text>
<text x="467" y="117" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">16 x 100 B during L1</text>
<path class="p13v2-flow-fast" d="M 554 104 L 586 104" stroke="#047857" stroke-width="2.8" fill="none"/>
<polygon points="584,99 595,104 584,109" fill="#047857"/>
<rect x="598" y="78" width="138" height="52" rx="9" fill="#10b981" stroke="#18181b" stroke-width="2"/>
<text x="667" y="100" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#fff">Ready at Layer 2</text>
<text x="667" y="117" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#ecfdf5">0 ms wait · 100%</text>
<line x1="24" y1="148" x2="736" y2="148" stroke="#d4ccc0" stroke-width="2" stroke-dasharray="5 4"/>
<rect x="24" y="160" width="278" height="22" rx="6" fill="#fee2e2" stroke="#18181b" stroke-width="1.8"/>
<text x="163" y="175" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" text-anchor="middle" fill="#b91c1c">TRACK B · MOE ROUTER WALL (48 SYNCS / TOK)</text>
<rect x="24" y="192" width="142" height="58" rx="9" fill="#dbeafe" stroke="#18181b" stroke-width="2"/>
<text x="95" y="216" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">Layer L-1 Output</text>
<text x="95" y="234" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">GPU hidden state</text>
<path class="p13v2-flow-dash" d="M 170 221 L 200 221" stroke="#18181b" stroke-width="2.4" fill="none"/>
<polygon points="198,216 209,221 198,226" fill="#18181b"/>
<rect x="212" y="192" width="136" height="58" rx="9" fill="#dbeafe" stroke="#18181b" stroke-width="2"/>
<text x="280" y="216" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">Router Logits</text>
<text x="280" y="234" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">top-10 of 512</text>
<path class="p13v2-flow-dash" d="M 352 221 L 378 221" stroke="#b91c1c" stroke-width="2.6" fill="none"/>
<polygon points="376,216 387,221 376,226" fill="#b91c1c"/>
<rect class="p13v2-sync-pulse" x="390" y="186" width="128" height="70" rx="9" fill="#ef4444" stroke="#18181b" stroke-width="2.4"/>
<text x="454" y="211" font-family="IBM Plex Mono, monospace" font-size="12.5" font-weight="600" text-anchor="middle" fill="#fff">mx.eval()</text>
<text x="454" y="229" font-family="Space Grotesk, sans-serif" font-size="11" font-weight="700" text-anchor="middle" fill="#fef2f2">RED BARRIER</text>
<text x="454" y="245" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="middle" fill="#fee2e2">48 GPU syncs / tok</text>
<path class="p13v2-flow-dash" d="M 522 221 L 552 221" stroke="#b91c1c" stroke-width="2.6" fill="none"/>
<polygon points="550,216 561,221 550,226" fill="#b91c1c"/>
<rect x="564" y="192" width="172" height="58" rx="9" fill="#fee2e2" stroke="#18181b" stroke-width="2"/>
<text x="650" y="216" font-family="Space Grotesk, sans-serif" font-size="12.5" font-weight="700" text-anchor="middle" fill="#b91c1c">Dispatch SSD Reads</text>
<text x="650" y="234" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">only now fetch 10 / 512</text>
</svg></div>
<div class="p13v2-cap">N-gram IDs are known ahead of time and read asynchronously during Layer 1; MoE expert IDs stay hidden behind 48 sequential mx.eval barriers.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-coral">04 · ANATOMY OF ONE EXPERT</span><h2>Why One 2.76 MB Expert Takes 9 preads</h2></div>

On disk, a single expert is **2,764,800 bytes** (2.76 MB), split evenly across three MLP projections: `gate`, `up`, and `down`. The safetensors checkpoint uses a structure-of-arrays (SoA) layout: each projection stores three separate 512-expert tensors stacked on disk, so one expert's weights live at **9 distant file offsets** (`data_start + e * row_bytes` inside each tensor):

- <span class="tag tag-coral">819,200 B</span> packed 4-bit weight nibbles (8 nibbles packed into each `uint32`).
- <span class="tag tag-cobalt">51,200 B</span> `bf16` scales (one scale per group of 64 weights).
- <span class="tag tag-amber">51,200 B</span> `bf16` biases (one bias per group of 64 weights).

Three projections times three tensors equals **9 separate `pread` calls** per expert. [`native/rowio.c`](https://github.com/DimitriChrysafis/qwen3.8-flash-next/blob/main/native/rowio.c) executes those reads with the Python GIL released, sorts requested row IDs, and merges adjacent experts into a single read. In decode, 10 experts picked out of 512 are scattered randomly across the tensor, so neighbor merging almost never triggers; combined with occasional chunk splits, decode averages **9.1 `pread`s per expert**.

Every quantized weight follows $w = s q + b$ with $q \in [0, 15]$. In the C port (section 09), we factor the dot product per 64-weight group:

$$\sum x(s q + b) = s \sum x q + b \sum x$$

That computes $\sum x$ just once per 64-weight group and leaves one fast multiply-add per 4-bit nibble.

<div class="p13v2-svgbox"><svg viewBox="0 0 760 402" role="img" aria-label="Structure-of-Arrays on-disk layout for one 2.76 MB expert across 9 distant file offsets plus 4-bit nibble unpacking and factored dot product">
<rect x="6" y="6" width="748" height="390" rx="12" fill="#fffdf8" stroke="#18181b" stroke-width="2.5"/>
<text x="24" y="32" font-family="Space Grotesk, sans-serif" font-size="14.5" font-weight="700" fill="#18181b">Structure-of-Arrays (SoA) On-Disk Layout · One Expert = 9 Distant Offsets</text>
<rect x="556" y="15" width="180" height="22" rx="7" fill="#fee2e2" stroke="#18181b" stroke-width="1.8"/>
<text x="646" y="30" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" text-anchor="middle" fill="#b91c1c">decode avg: 9.1 preads</text>
<rect x="24" y="48" width="224" height="148" rx="9" fill="#fbf7ef" stroke="#18181b" stroke-width="2"/>
<text x="36" y="68" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" fill="#18181b">gate (921,600 B)</text>
<text x="236" y="68" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="end" fill="#52525b">512 rows each</text>
<rect x="34" y="78" width="204" height="30" rx="5" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/>
<rect x="116" y="78" width="18" height="30" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="125" y="97" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="40" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b91c1c">nibbles</text>
<text x="232" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b91c1c">819,200 B</text>
<rect x="34" y="116" width="204" height="28" rx="5" fill="#dbeafe" stroke="#18181b" stroke-width="1.6"/>
<rect x="116" y="116" width="18" height="28" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/>
<text x="125" y="134" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="40" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#1d4ed8">scales</text>
<text x="232" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#1d4ed8">51,200 B</text>
<rect x="34" y="152" width="204" height="28" rx="5" fill="#fef3c7" stroke="#18181b" stroke-width="1.6"/>
<rect x="116" y="152" width="18" height="28" fill="#f59e0b" stroke="#18181b" stroke-width="1.8"/>
<text x="125" y="170" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#18181b">e</text>
<text x="40" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b45309">biases</text>
<text x="232" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b45309">51,200 B</text>
<rect x="268" y="48" width="224" height="148" rx="9" fill="#fbf7ef" stroke="#18181b" stroke-width="2"/>
<text x="280" y="68" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" fill="#18181b">up (921,600 B)</text>
<text x="480" y="68" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="end" fill="#52525b">512 rows each</text>
<rect x="278" y="78" width="204" height="30" rx="5" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/>
<rect x="360" y="78" width="18" height="30" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="369" y="97" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="284" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b91c1c">nibbles</text>
<text x="476" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b91c1c">819,200 B</text>
<rect x="278" y="116" width="204" height="28" rx="5" fill="#dbeafe" stroke="#18181b" stroke-width="1.6"/>
<rect x="360" y="116" width="18" height="28" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/>
<text x="369" y="134" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="284" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#1d4ed8">scales</text>
<text x="476" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#1d4ed8">51,200 B</text>
<rect x="278" y="152" width="204" height="28" rx="5" fill="#fef3c7" stroke="#18181b" stroke-width="1.6"/>
<rect x="360" y="152" width="18" height="28" fill="#f59e0b" stroke="#18181b" stroke-width="1.8"/>
<text x="369" y="170" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#18181b">e</text>
<text x="284" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b45309">biases</text>
<text x="476" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b45309">51,200 B</text>
<rect x="512" y="48" width="224" height="148" rx="9" fill="#fbf7ef" stroke="#18181b" stroke-width="2"/>
<text x="524" y="68" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" fill="#18181b">down (921,600 B)</text>
<text x="724" y="68" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="end" fill="#52525b">512 rows each</text>
<rect x="522" y="78" width="204" height="30" rx="5" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/>
<rect x="604" y="78" width="18" height="30" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="613" y="97" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="528" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b91c1c">nibbles</text>
<text x="720" y="96" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b91c1c">819,200 B</text>
<rect x="522" y="116" width="204" height="28" rx="5" fill="#dbeafe" stroke="#18181b" stroke-width="1.6"/>
<rect x="604" y="116" width="18" height="28" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/>
<text x="613" y="134" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#fff">e</text>
<text x="528" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#1d4ed8">scales</text>
<text x="720" y="134" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#1d4ed8">51,200 B</text>
<rect x="522" y="152" width="204" height="28" rx="5" fill="#fef3c7" stroke="#18181b" stroke-width="1.6"/>
<rect x="604" y="152" width="18" height="28" fill="#f59e0b" stroke="#18181b" stroke-width="1.8"/>
<text x="613" y="170" font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle" fill="#18181b">e</text>
<text x="528" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" fill="#b45309">biases</text>
<text x="720" y="170" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="end" fill="#b45309">51,200 B</text>
<path class="p13v2-flow-dash" d="M 125 196 L 125 216" stroke="#b91c1c" stroke-width="2.4" fill="none"/>
<path class="p13v2-flow-dash" d="M 369 196 L 369 216" stroke="#1d4ed8" stroke-width="2.4" fill="none"/>
<path class="p13v2-flow-dash" d="M 613 196 L 613 216" stroke="#b45309" stroke-width="2.4" fill="none"/>
<rect x="24" y="218" width="712" height="32" rx="8" fill="#f3ede0" stroke="#18181b" stroke-width="2"/>
<text x="380" y="238" font-family="IBM Plex Mono, monospace" font-size="10.5" font-weight="600" text-anchor="middle" fill="#18181b">offset = data_start + e * row_bytes  |  3 x 921,600 B = 2,764,800 B  |  10/512 scattered -&gt; 9.1 preads</text>
<line x1="24" y1="266" x2="736" y2="266" stroke="#d4ccc0" stroke-width="2" stroke-dasharray="5 4"/>
<text x="24" y="287" font-family="Space Grotesk, sans-serif" font-size="13.5" font-weight="700" fill="#18181b">Bit-Packing &amp; Factored Dequantization (C Port)</text>
<rect x="24" y="302" width="96" height="44" rx="8" fill="#18181b" stroke="#18181b" stroke-width="2"/>
<text x="72" y="321" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" text-anchor="middle" fill="#fef3c7">1 uint32</text>
<text x="72" y="337" font-family="IBM Plex Mono, monospace" font-size="9.2" text-anchor="middle" fill="#e4e4e7">32 bits packed</text>
<path class="p13v2-flow-fast" d="M 124 324 L 154 324" stroke="#18181b" stroke-width="2.4" fill="none"/>
<polygon points="152,319 163,324 152,329" fill="#18181b"/>
<g font-family="IBM Plex Mono, monospace" font-size="9.5" font-weight="600" text-anchor="middle">
<rect x="166" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="179" y="327" fill="#b91c1c">q0</text>
<rect x="195" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="208" y="327" fill="#b91c1c">q1</text>
<rect x="224" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="237" y="327" fill="#b91c1c">q2</text>
<rect x="253" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="266" y="327" fill="#b91c1c">q3</text>
<rect x="282" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="295" y="327" fill="#b91c1c">q4</text>
<rect x="311" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="324" y="327" fill="#b91c1c">q5</text>
<rect x="340" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="353" y="327" fill="#b91c1c">q6</text>
<rect x="369" y="304" width="26" height="38" rx="4" fill="#fee2e2" stroke="#18181b" stroke-width="1.6"/><text x="382" y="327" fill="#b91c1c">q7</text>
</g>
<text x="280" y="362" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#52525b">8 x 4-bit nibbles (q in 0..15)</text>
<path class="p13v2-flow-fast" d="M 400 324 L 430 324" stroke="#047857" stroke-width="2.4" fill="none"/>
<polygon points="428,319 439,324 428,329" fill="#047857"/>
<rect x="442" y="298" width="294" height="76" rx="10" fill="#d1fae5" stroke="#18181b" stroke-width="2.2"/>
<text x="589" y="322" font-family="IBM Plex Mono, monospace" font-size="12.5" font-weight="600" text-anchor="middle" fill="#18181b">Sum x(sq + b) = s Sum(xq) + b Sum(x)</text>
<text x="589" y="344" font-family="IBM Plex Mono, monospace" font-size="10" text-anchor="middle" fill="#047857">Sum(x) computed once per 64-weight group</text>
<text x="589" y="362" font-family="Space Grotesk, sans-serif" font-size="11.5" font-weight="700" text-anchor="middle" fill="#047857">leaves 1 FMA per 4-bit nibble</text>
</svg></div>
<div class="p13v2-cap">Each expert spans 9 non-contiguous tensor slices on disk; once unpacked in C, factoring out scale and bias collapses dequantization to one FMA per nibble.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-mint">05 · THE 8 GiB CACHE</span><h2>3,106 Slots for 24,576 Experts</h2></div>

An <span class="tag tag-mint">8 GiB cache</span> holds **3,106 experts**, roughly 1 in 8 of the model's 24,576 experts. Plain LRU fails badly here: as a token sweeps from Layer 1 to Layer 48, late layers keep evicting early layers' experts, starving the start of the very next token (and a token cannot finish without all 48 layers).

The cache fixes this with a three-part eviction policy that achieves a **58% hit rate** during decode:

<div class="p13v2-rules">
<div class="p13v2-rule"><span class="p13v2-rule-num">RULE 1 · FAIR SHARE</span><h4>Check Over-Quota Layers</h4><p>First look only at layers holding more than 1/48 of the cache (~64 slots) so late layers cannot bully early layers out of RAM.</p></div>
<div class="p13v2-rule"><span class="p13v2-rule-num">RULE 2 · HOT PINNING</span><h4>Protect 4+ Hit Experts</h4><p>Skip any expert that has been routed 4 or more times so far. Frequently routed experts stay warm across tokens.</p></div>
<div class="p13v2-rule"><span class="p13v2-rule-num">RULE 3 · VICTIM PICK</span><h4>Drop Lowest Freq / Byte</h4><p>Among remaining candidates, evict the entry with the lowest routing frequency per byte. Result: 58% decode cache hits.</p></div>
</div>

<div class="p13v2-sec"><span class="p13v2-badge b-pink">06 · WHY 66 MS BECAME 730 MS</span><h2>The Three Self-Inflicted Wounds (and a 250 ms Ghost)</h2></div>

With every needed expert already sitting in RAM, one token takes just **66 ms** (**15.04 tok/s**). On a short benchmark prompt, every expert fits in cache after two warm runs. Medium and long prompts spill over the 8 GiB cache and drop all the way to **1.38** and **1.13 tok/s**.

In a 128-token baseline decode run inside `moe-prefetch` (which logs decode separately from prefill), each token took **730 ms** (1.37 tok/s). Only **229 ms** was waiting on SSD reads. Reading the runtime code exposed three painful bugs hiding in plain sight:

**1. Worker 1 serializes the whole layer's misses.** Decode picks at most 10 experts per layer (always `< 32`), so `prepare()` hands every miss in that layer to the thread pool as one giant batch job:

```python
for start in range(0, len(experts), 32):
    self.request_many(layer, experts[start : start + 32])
```

<div class="p13v2-svgbox"><svg viewBox="0 0 760 218" role="img" aria-label="Thread timeline Gantt chart showing main thread stalling while Worker 1 runs serial misses and Workers 2-6 run heuristic prefetch">
<rect x="6" y="6" width="748" height="206" rx="12" fill="#fffdf8" stroke="#18181b" stroke-width="2.5"/>
<text x="24" y="32" font-family="Space Grotesk, sans-serif" font-size="14.5" font-weight="700" fill="#18181b">Decode Layer Timeline: Why Main Thread Stalls on Worker 1</text>
<text x="24" y="48" font-family="IBM Plex Mono, monospace" font-size="10.5" fill="#52525b">time -&gt; (each layer repeats this pattern 48 times per token)</text>
<rect x="20" y="64" width="90" height="36" rx="7" fill="#dbeafe" stroke="#18181b" stroke-width="1.8"/>
<text x="65" y="86" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" text-anchor="middle" fill="#1d4ed8">main</text>
<rect x="20" y="114" width="90" height="36" rx="7" fill="#fee2e2" stroke="#18181b" stroke-width="1.8"/>
<text x="65" y="136" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" text-anchor="middle" fill="#b91c1c">worker 1</text>
<rect x="20" y="164" width="90" height="36" rx="7" fill="#fef3c7" stroke="#18181b" stroke-width="1.8"/>
<text x="65" y="186" font-family="IBM Plex Mono, monospace" font-size="11.5" font-weight="600" text-anchor="middle" fill="#b45309">workers 2-6</text>
<rect x="122" y="64" width="72" height="36" rx="7" fill="#2563eb" stroke="#18181b" stroke-width="1.8"/>
<text x="158" y="86" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#fff">router</text>
<rect x="200" y="64" width="234" height="36" rx="7" fill="#fee2e2" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 4"/>
<text x="317" y="86" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#b91c1c">waits (229 ms/tok)</text>
<rect x="440" y="64" width="94" height="36" rx="7" fill="#d1fae5" stroke="#18181b" stroke-width="1.8"/>
<text x="487" y="86" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#047857">experts</text>
<rect x="540" y="64" width="128" height="36" rx="7" fill="#fce7f3" stroke="#18181b" stroke-width="1.8"/>
<text x="604" y="86" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#be185d">cache.put (O(N))</text>
<rect x="674" y="64" width="64" height="36" rx="7" fill="#f3ede0" stroke="#18181b" stroke-width="1.8"/>
<text x="706" y="86" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#18181b">stats</text>
<path d="M 194 100 L 194 128 L 200 128" stroke="#18181b" stroke-width="2" fill="none"/>
<path d="M 434 114 L 434 100" stroke="#18181b" stroke-width="2" fill="none" stroke-dasharray="3 2"/>
<polygon points="430,104 434,97 438,104" fill="#18181b"/>
<rect x="200" y="114" width="76" height="36" rx="6" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="238" y="136" font-family="IBM Plex Mono, monospace" font-size="10" font-weight="600" text-anchor="middle" fill="#fff">gate·up·dn</text>
<rect x="279" y="114" width="76" height="36" rx="6" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="317" y="136" font-family="IBM Plex Mono, monospace" font-size="10" font-weight="600" text-anchor="middle" fill="#fff">gate·up·dn</text>
<rect x="358" y="114" width="76" height="36" rx="6" fill="#ef4444" stroke="#18181b" stroke-width="1.8"/>
<text x="396" y="136" font-family="IBM Plex Mono, monospace" font-size="10" font-weight="600" text-anchor="middle" fill="#fff">... miss k</text>
<text x="444" y="136" font-family="IBM Plex Mono, monospace" font-size="10" fill="#52525b">1 serial job for all misses (&lt;=10)</text>
<rect x="122" y="164" width="616" height="36" rx="7" fill="#fef3c7" stroke="#18181b" stroke-width="1.8"/>
<text x="430" y="186" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" text-anchor="middle" fill="#b45309">heuristic prefetch (7,715 reads -&gt; 39 used, 0.5% useful; competes on SSD)</text>
</svg></div>

One worker reads `gate`, `up`, and `down` back-to-back for every miss in the layer, while the main thread sits frozen unable to touch even the first expert until the last one arrives.

**2. Workers 2 to 6 run a heuristic trash parade.** While Worker 1 is drowning, the other five I/O workers spend their bandwidth on heuristic prefetch. In that 128-token run, heuristic prefetch made **7,715 reads** (20.5 GB out of 91.9 GB read during decode), and only **39 of them got used** (**0.5%**).

**3. Every cache insert copies and scans all 3,106 entries.** Whenever the full cache inserts an expert on the main thread, it executes:

```python
previous_items = self._items.copy()
candidates = [(k, e) for k, e in self._items.items() if not e.pinned]
```

That is a full dictionary copy and linear scan over 3,106 entries, running roughly **260 times per token** on the main thread. Timed in isolation, that single O(N) loop burns **165 ms per token**.

**4. The ~250 ms mystery ghost.** I guessed the remaining time was wrapping read buffers into MLX arrays, but that only measured **17 ms**. Add it up: **66 ms** compute + **229 ms** read wait + **165 ms** eviction + **17 ms** MLX arrays = 477 ms out of 730 ms. That leaves **~253 ms** I still cannot account for yet.

<div class="p13v2-frame"><iframe src="../media/post13/runtime3d.html?v=2" title="Interactive 3D token runtime architecture: 66 ms vs 730 ms" loading="lazy"></iframe></div>
<div class="p13v2-cap">Interactive 3D runtime machine: switch between All Cached (66 ms), Baseline (730 ms), Predictor (705 ms), and Fix Wait + O(1) (336 ms) to see the spine sync gate, SSD read arm, worker bridge, O(N) sweep arm, and telemetry column react live. Drag to orbit.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-amber">07 · THE PREDICTOR PARADOX</span><h2>Cutting Read Wait by 65% Barely Moved Speed</h2></div>

To break the 48-red-light wall, `moe-prefetch` trains a small linear model per layer that predicts the next layer's top-10 experts directly from the current layer's hidden state and starts reading them early.

It worked on I/O: read wait plunged from **229 ms down to 80 ms** per token. Yet decode speed barely budged, creeping from **1.37 to 1.42 tok/s** on that prompt (730 ms to 705 ms).

Why? Two surprises jumped out of the benchmark:

<div class="p13v2-race p13v2-recall">
<div class="p13v2-race-title">Top-10 Next-Layer Expert Recall<span>higher is better</span></div>
<div class="p13v2-bar-row">
<div class="p13v2-bar-meta"><span>Linear Predictor (d=1)</span><span class="p13v2-bar-note" style="background:#fef3c7;color:#b45309">trained per layer</span></div>
<div class="p13v2-track"><div class="p13v2-fill f-gold" style="width:67%">67%</div></div>
</div>
<div class="p13v2-bar-row">
<div class="p13v2-bar-meta"><span>Untrained Layer L+1 Router on Layer L state</span><span class="p13v2-bar-note" style="background:#dbeafe;color:#1d4ed8">zero training</span></div>
<div class="p13v2-track"><div class="p13v2-fill f-cobalt" style="width:63%">63%</div></div>
</div>
<div class="p13v2-bar-row">
<div class="p13v2-bar-meta"><span>Heuristic Prefetch</span><span class="p13v2-bar-note" style="background:#fee2e2;color:#b91c1c">0.5% used live</span></div>
<div class="p13v2-track"><div class="p13v2-fill f-coral" style="width:22%">22%</div></div>
</div>
</div>
<div class="p13v2-cap">Bars show offline d=1 next-layer top-10 recall (22% for heuristic); in live decode only 0.5% of heuristic prefetches were used before eviction or expiry.</div>

First, **Layer L+1's own router** (run untouched on Layer L's hidden state) already hits **63% recall with zero training**, because each layer only nudges the residual streams slightly.

Second, why did saving 149 ms of read wait only net 25 ms overall? Because wrong prefetch guesses (38 to 55% of prefetched experts went unused live) still trigger real SSD reads, and **every extra read triggers another O(N) 3,106-entry eviction scan** plus extra runtime overhead. Try toggling the switches in the cost-model cockpit below (fitted to the 128-token baseline run): removing read waits alone predicts **2.0 tok/s**, and even turning on O(1) eviction (336 ms, **2.98 tok/s**) still leaves the violet mystery bar dominating total latency.

<div class="p13v2-cockpit"><iframe src="../media/post13/explorer.html" title="Interactive per-token cost model cockpit" loading="lazy"></iframe></div>
<div class="p13v2-cap">Drag the slider or click presets to see how compute, read wait, O(N) eviction, and the mystery overhead trade off.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-coral">08 · THE 23 GB PREFILL STAMPEDE</span><h2>Why Token #1 Waits 13 to 72 Seconds</h2></div>

Decode asks for 10 experts per layer. Prefill processes the whole prompt in a single pass, so each layer needs the **union** of every prompt token's top-10 experts.

On just an **86-token prompt**, that union explodes to roughly **180 experts per layer**, slamming straight into a cache that only has **~64 slots per layer** (`3,106 / 48`). The result is a **23 GB** SSD read stampede before token #1 appears. Time to first token (TTFT) ran **13 to 17 s** on short prompts and **72 s** on a 724-token prompt.

<div class="p13v2-svgbox"><svg viewBox="0 0 760 220" role="img" aria-label="Prefill stampede: 86 tokens demand ~180 experts per layer against 64 cache slots, reading 23 GB before token 1">
<rect x="6" y="6" width="748" height="208" rx="12" fill="#fffdf8" stroke="#18181b" stroke-width="2.5"/>
<text x="24" y="34" font-family="Space Grotesk, sans-serif" font-size="15" font-weight="700" fill="#18181b">Prefill Stampede: 1 Layer Collision (86-Token Prompt)</text>
<text x="24" y="52" font-family="IBM Plex Mono, monospace" font-size="11" fill="#52525b">Union of 86 tokens x top-10 picks = ~180 unique experts/layer -&gt; 23 GB read before token #1</text>
<rect x="24" y="72" width="142" height="62" rx="10" fill="#dbeafe" stroke="#18181b" stroke-width="2.2"/>
<text x="95" y="98" font-family="IBM Plex Mono, monospace" font-size="18" font-weight="600" text-anchor="middle" fill="#1d4ed8">86 tokens</text>
<text x="95" y="118" font-family="IBM Plex Mono, monospace" font-size="10.5" text-anchor="middle" fill="#18181b">10 experts each</text>
<path class="p13v2-flow-dash" d="M 174 103 L 214 103" stroke="#18181b" stroke-width="3" fill="none"/>
<polygon points="212,96 226,103 212,110" fill="#18181b"/>
<rect x="234" y="68" width="210" height="70" rx="10" fill="#fee2e2" stroke="#18181b" stroke-width="2.2"/>
<text x="339" y="96" font-family="IBM Plex Mono, monospace" font-size="18" font-weight="600" text-anchor="middle" fill="#b91c1c">~180 experts</text>
<text x="339" y="116" font-family="IBM Plex Mono, monospace" font-size="10.5" text-anchor="middle" fill="#18181b">needed per layer (23 GB total)</text>
<rect x="234" y="150" width="76" height="44" rx="8" fill="#d1fae5" stroke="#18181b" stroke-width="2.2"/>
<text x="272" y="170" font-family="IBM Plex Mono, monospace" font-size="13" font-weight="600" text-anchor="middle" fill="#047857">64 slots</text>
<text x="272" y="185" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">3,106 / 48</text>
<rect class="p13v2-overflow-pulse" x="318" y="150" width="126" height="44" rx="8" fill="#fce7f3" stroke="#18181b" stroke-width="2.2" stroke-dasharray="5 3"/>
<text x="381" y="170" font-family="IBM Plex Mono, monospace" font-size="13" font-weight="600" text-anchor="middle" fill="#be185d">116+ overflow</text>
<text x="381" y="185" font-family="IBM Plex Mono, monospace" font-size="9.5" text-anchor="middle" fill="#18181b">thrash + evict</text>
<line x1="470" y1="68" x2="470" y2="196" stroke="#d4ccc0" stroke-width="2" stroke-dasharray="4 4"/>
<text x="492" y="84" font-family="Space Grotesk, sans-serif" font-size="14" font-weight="700" fill="#18181b">Time to First Token (TTFT)</text>
<text x="492" y="110" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#52525b">Short prompt</text>
<rect x="492" y="116" width="58" height="22" rx="6" fill="#f59e0b" stroke="#18181b" stroke-width="2"/>
<text x="560" y="131" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#18181b">13 to 17 s</text>
<text x="492" y="158" font-family="IBM Plex Mono, monospace" font-size="11" font-weight="600" fill="#52525b">724-token prompt</text>
<rect x="492" y="164" width="218" height="22" rx="6" fill="#ef4444" stroke="#18181b" stroke-width="2"/>
<text x="716" y="179" font-family="IBM Plex Mono, monospace" font-size="12" font-weight="600" fill="#b91c1c">72 s</text>
</svg></div>

<div class="p13v2-sec"><span class="p13v2-badge b-violet">09 · THE C PORT BUG AUTOPSY</span><h2>0.03 tok/s, Garbage Output, and 7 Real Bugs</h2></div>

The C port in `c/` is my plan for cutting Python out of the loop entirely. It is plain C11 on Apple Accelerate and currently runs on the CPU only. On its first run against the real model, it crawled at **0.03 tok/s** and printed complete garbage.

Click any of the 7 autopsy cards below to inspect what broke and what fixed it:

<div class="p13v2-bugs">
<details class="p13v2-bug" open>
<summary><span class="p13v2-bug-id">BUG #1</span><span>Prefill Logits Buffer Overflow</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p>Prefill wrote <code>n x vocab</code> logits into a buffer allocated for a single row. AddressSanitizer caught it immediately.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>[1 x vocab] &lt;-- n rows smash heap</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>[n x vocab] (or last-token row only)</div></div></div>
</details>
<details class="p13v2-bug" open>
<summary><span class="p13v2-bug-id">BUG #2</span><span>Interleaved q_proj Read as Two Blocks</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p><code>q_proj</code> interleaves query and gate per attention head, but my C loader sliced it as two contiguous halves.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>[q0 q1 q2 | g0 g1 g2]</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>[q0 g0 | q1 g1 | q2 g2]</div></div></div>
</details>
<details class="p13v2-bug">
<summary><span class="p13v2-bug-id">BUG #3</span><span>Wrong Config Key Disabled RoPE</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p><code>partial_rotary_factor</code> was read from the wrong JSON config key, defaulting to zero so rotary embeddings never ran at all.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>rotary_dim = 0 (angle = 0 deg)</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>parsed real key -&gt; rotated Q/K</div></div></div>
</details>
<details class="p13v2-bug">
<summary><span class="p13v2-bug-id">BUG #4</span><span>Raw Projections Stored in K Cache</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p>The K cache stored raw linear projections instead of the RMS-normed, RoPE-rotated keys that attention expects.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>K_cache &lt;- raw(k_proj)</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>K_cache &lt;- RoPE(RMSNorm(k_proj))</div></div></div>
</details>
<details class="p13v2-bug">
<summary><span class="p13v2-bug-id">BUG #5</span><span>Indexer Block Keys Roped at Same Pos</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p>Every block key in the sparse-attention block indexer received the same scalar position index instead of its true token offset.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>pos: [p, p, p, p] (identical)</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>pos: [p+0, p+1, p+2, p+3]</div></div></div>
</details>
<details class="p13v2-bug">
<summary><span class="p13v2-bug-id">BUG #6</span><span>Unpadded Second N-Gram Shard Size</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p>I sized the second n-gram shard as <code>total / 2</code>, missing that the checkpoint pads the table before splitting shards.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>shard_rows = total / 2 (shifted)</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>shard_rows = padded_total / 2</div></div></div>
</details>
<details class="p13v2-bug p13v2-bug-wide">
<summary><span class="p13v2-bug-id">BUG #7</span><span>BPE Swallowing Special Tokens</span><span class="p13v2-bug-caret">&gt;</span></summary>
<div class="p13v2-bug-body"><p>Special tokens have to be split out before running BPE, otherwise BPE merges pieces of special tags with their neighboring characters.</p>
<div class="p13v2-diff"><div class="p13v2-box-bad"><span class="p13v2-diff-lbl">Broken</span>"&lt;|im_start|&gt;user" -&gt; merged BPE junk</div><div class="p13v2-box-ok"><span class="p13v2-diff-lbl">Fixed</span>[SPECIAL: &lt;|im_start|&gt;] + BPE("user")</div></div></div>
</details>
</div>

<div class="p13v2-callout co-mint"><strong>Parity check:</strong> After fixing all seven bugs, the C port now matches Hugging Face Transformers to <code>1e-7</code> on a tiny test model. I have not re-run it on the real 104 GB model yet.</div>

<div class="p13v2-sec"><span class="p13v2-badge b-cobalt">10 · NEXT STEPS</span><h2>Four Concrete Fixes and the Benchmark Command</h2></div>

<div class="p13v2-todo">
<div class="p13v2-todo-item"><span class="p13v2-todo-num">01</span><div><strong>O(1) eviction.</strong> Kill the 3,106-entry dict copy and linear scan that burns 165 ms per token.</div></div>
<div class="p13v2-todo-item"><span class="p13v2-todo-num">02</span><div><strong>Replace heuristic prefetch.</strong> Turn off the 0.5%-hit trash parade, or swap in Layer L+1's untrained router (63% recall).</div></div>
<div class="p13v2-todo-item"><span class="p13v2-todo-num">03</span><div><strong>One read job per expert.</strong> Stop serializing a layer's misses on Worker 1 so all 6 I/O workers pull in parallel.</div></div>
<div class="p13v2-todo-item"><span class="p13v2-todo-num">04</span><div><strong>Hunt down the missing 250 ms.</strong> Profile where the last ~253 ms of per-token latency hides.</div></div>
</div>

Standalone `qwen3.8-flash-next` benchmark command (the 128-token baseline and predictor runs are in `moe-prefetch`):

<div class="p13v2-code-wrap"><div class="p13v2-code-bar"><span>sh · qwen3.8-flash-next</span><button class="p13v2-copy-btn" type="button">Copy</button></div><pre><code>python -m colibri_runtime.cli --model "$MODEL_DIR" \
  --expert-budget-gib 8 --ple-budget-gib 1 --mlx-cache-gib 1 --mlx-memory-gib 28 \
  --io-workers 6 --expert-prefetch 2 --ple-prefetch 8 \
  benchmark --prompt "Explain sparse mixture-of-experts in 200 words." --max-tokens 64</code></pre></div>
