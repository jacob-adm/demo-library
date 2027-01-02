# tune-verdict

Tunes open-weight models with every common knob and tells you, item by item on your own eval set, whether each change actually helped.

Install and full documentation: https://github.com/jacob-adm/tune-verdict

## Demos

Kiln and MLflow can already test if one eval run beats another. tune-verdict is for sweeps of local tuning runs. It corrects for the number of runs and, if they tie, suggests the cheapest. It now reads DeepEval results.

**What it shows:** Sped-up recording of the tune-verdict page during six training runs. Loss curves and scores fill in as runs finish. The final verdict says five runs are tied and recommends the cheapest.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5yzjk6ks7ur), 2027-01-02

---

tune-verdict now checks the chat template inside a GGUF, the file llama.cpp runs. On 154 tool requests, Qwen's own Qwen2.5-1.5B GGUF got 134 right with its template and 142 with the original model's. This is one small model.

[Post on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5mennfhik25), 2026-12-27

---

tune-verdict can keep your AI agent honest about training results. Three learning rates scored 90, 87 and 73 percent. The agent rules out only the lowest, because 90 against 87 could be luck. The scores are made up.

**What it shows:** Terminal recording with made-up scores for 200 test items. A jq line shows lr-5e-4 at 90 percent, lr-1e-4 at 87 and lr-1e-5 at 73. mcp.json registers a server with command tune-verdict and args mcp. Then claude -p "Judge the three runs in runs/ with tune-verdict. Which learning rates can I rule out, and is the top one really better than the second?" --mcp-config mcp.json --allowedTools "Glob,mcp__tune-verdict__verdict". It rules out 1e-5. The other two split 24 of 200 items 15 to 9, p = 0.31, so neither is shown to be better. It suggests more test items. To add it for good, run claude mcp add tune-verdict -- tune-verdict mcp. Install with python3 -m pip install git+https://github.com/jacob-adm/tune-verdict.

**The terminal session in the clip:**

```console
tuning $ for f in runs/*.json; do jq -r '"\(.run)  \([.scores[]] | add / 2) percent"' $f; done
lr-1e-4  87 percent
lr-1e-5  73 percent
lr-5e-4  90 percent
tuning $ cat mcp.json
{"mcpServers": {"tune-verdict":
  {"command": "tune-verdict", "args": ["mcp"]}}}
tuning $ claude -p "Judge the three runs in runs/ with tune-verdict. Which learning rates can I rule out, and is the top one really better than the second? Plain text, at most four short lines." --mcp-config mcp.json --allowedTools "Glob,mcp__tune-verdict__verdict"
Rule out only 1e-5: it scores 73.0% against 90.0% for 5e-4, far beyond the noise (p ≈ 5e-9).
No, 5e-4 (90.0%) isn't shown to be better than 1e-4 (87.0%): they split 24 of 200 items 15 to 9, p = 0.31.
5e-4 is a reasonable default for now, but keep 1e-4 in play.
To separate them, use more eval items; extra seeds would also show whether the gap holds across training runs.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6fdreo2), 2026-12-25

---

tune-verdict can check that a tuned model still answers the same after you move it. Here a small model that rewrites dates goes from training into LM Studio. All 200 test answers are identical in both places.

**What it shows:** Terminal recording, the waits are sped up. A sweep of six runs is finished. tune-verdict export sweep --eval eval.jsonl --out export --dequantize exports run r4-lr0.0001 to export/model and prints 100.0% for both and identical answers 200 of 200. cp -R export/model ~/.lmstudio/models/my-runs/date-fixer puts it where LM Studio finds it. With the LM Studio server already running, tune-verdict compare sweep --eval eval.jsonl --openai date-fixer asks it the same questions and prints identical answers 200 of 200. A curl request to localhost:1234/v1/chat/completions with the 24th of December, 2026 returns 2026-12-24. Uses the MLX engine on Apple Silicon. In a virtual environment, install with python3 -m pip install "tune-verdict[mlx] @ git+https://github.com/jacob-adm/tune-verdict".

**The terminal session in the clip:**

```console
dates $ jq -r '.runs[] | "\(.run)  \(.score * 100) percent"' sweep/sweep.json
r4-lr1e-05  99 percent
r4-lr0.0001  100 percent
r4-lr0.001  100 percent
r16-lr1e-05  100 percent
r16-lr0.0001  100 percent
r16-lr0.001  0 percent
dates $ tune-verdict export sweep --eval eval.jsonl --out export --dequantize
Exported r4-lr0.0001 (mlx) to export/model
Score on 200 items: run 100.0%, export 100.0%. Identical answers: 200 of 200.
Better in the run on 0 items, in the export on 0; exact McNemar p = 1.
The export answers like the run: no difference beyond the noise.
dates $ cp -R export/model ~/.lmstudio/models/my-runs/date-fixer
dates $ tune-verdict compare sweep --eval eval.jsonl --openai date-fixer
Compared r4-lr0.0001 with date-fixer on the OpenAI-compatible server at http://127.0.0.1:1234/v1 (mlx, bf16).
Score on 200 items: run 100.0%, the server 100.0%. Identical answers: 200 of 200.
Better in the run on 0 items, in the server's copy on 0; exact McNemar p = 1.
The server's copy answers like the run: no difference beyond the noise.
dates $ curl -s localhost:1234/v1/chat/completions -H 'content-type: application/json' -d '{"model": "date-fixer", "temperature": 0, "messages": [{"role": "user", "content": "Write this date as YYYY-MM-DD. Reply with the date only.\nDate: the 24th of December, 2026"}]}' | jq -r '.choices[0].message.content'
2026-12-24
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iqebp2rzxw), 2026-12-25

---

tune-verdict can check if a cheaper model is good enough. In this made-up support bot it ties with the big one over 500 questions. Look at each topic and refunds drop from 88 to 71 percent. The other topics show no loss.

**What it shows:** Terminal recording with made-up scores. A small model at a tenth of the cost ties with a big one over 500 questions, 84 against 87 percent, and is recommended. Split by topic, login and shipping are ties, but on refunds the small model is clearly worse.

Command: tune-verdict verdict big.json small.json. Each file is one model's results: {"format": "tune-verdict-run/1", "run": "small-model", "cost": 0.5, "scores": {"refund-001": 1, "refund-002": 0}}, where 1 is a right answer. To check one topic, keep only its questions in both files and run it again. Install: python3 -m pip install git+https://github.com/jacob-adm/tune-verdict

**The terminal session in the clip:**

```console
demo $ tune-verdict verdict big.json small.json | head -7 | fold -s -w 96
500 items, scored pass/fail; alpha 0.05 for the comparisons together.
run          score  95% interval  vs best          cost
big-model    0.870  0.838-0.897   best             5
small-model  0.844  0.810-0.873   tied (p=0.1821)  0.5

No single winner: 2 runs are tied with the best within the noise. small-model is the cheapest
of them.
Recommended: small-model.

demo $ cat only.py
import json, sys
topic = sys.argv[1]
for name in ("big", "small"):
    run = json.load(open(name + ".json"))
    run["scores"] = {q: s for q, s in run["scores"].items() if q.startswith(topic)}
    json.dump(run, open(f"{topic}-{name}.json", "w"))

demo $ python3 only.py login; tune-verdict verdict login-*.json | sed -n 2,4p
run          score  95% interval  vs best          cost
big-model    0.867  0.803-0.912   tied (p=0.3018)  5
small-model  0.900  0.842-0.938   best             0.5

demo $ python3 only.py shipping; tune-verdict verdict shipping-*.json | sed -n 2,4p
run          score  95% interval  vs best          cost
big-model    0.865  0.811-0.906   tied (p=0.1516)  5
small-model  0.905  0.856-0.938   best             0.5

demo $ python3 only.py refund; tune-verdict verdict refund-*.json | sed -n 2,6p
run          score  95% interval  vs best           cost
big-model    0.880  0.818-0.923   best              5
small-model  0.707  0.629-0.774   worse (p<0.0001)  0.5

big-model scores better than every other run beyond the noise.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gt76mrcnur), 2026-12-24

---

tune-verdict can tell you if a model is too big to train on your machine before you download it. This 8B model may need 82 GB with the default settings. With a smaller batch and shorter texts it needs 12 GB at most.

**What it shows:** Terminal recording. tune-verdict checks Qwen3 8B on Hugging Face without downloading its weights and warns that training may need more memory than the Mac has. With batch size 1 and 512 tokens the estimate is 5.2 to 11.6 GB.

**The terminal session in the clip:**

```console
demo $ tune-verdict check --hub mlx-community/Qwen3-8B-4bit | grep -E "Weights|Memory|may-not-fit" | cut -c1-290
Weights: 8,190,735,360 parameters in 1 file, 4.6 GB (BF16 512.5 MB, U32 4.1 GB), 4.5 bits per weight, MLX 4-bit, groups of 64
Memory to train (MLX, LoRA rank 8 on 16 layers, batch 4 x 2,048 tokens): 36.6 GB to 82.1 GB, estimate 59.6 GB
warning  may-not-fit: A batch that fills --max-seq-length 2048 may need up to 82.1 GB (estimate 59.6 GB), more than this machine's 51.5 GB. Shorter data needs less. To bring it down: --max-seq-length (the longest example needs no more), --batch-size, --grad-checkpoint, --layers.

demo $ tune-verdict check --hub mlx-community/Qwen3-8B-4bit --batch-size 1 --max-seq-length 512 | grep -E "Memory|may-not-fit|problem"
Memory to train (MLX, LoRA rank 8 on 16 layers, batch 1 x 512 tokens): 5.2 GB to 11.6 GB, estimate 8.4 GB
0 problems: nothing found that stops a run.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fjin7y5xgq), 2026-12-24

---

tune-verdict can judge a prompt too. The new one scores 75 percent and the old one had 68. With 60 test questions that is a tie, so it may be luck. With 400 questions the same gap is real. The scores here are made up.

**What it shows:** Terminal recording. tune-verdict compares made-up scores for an old and a new prompt. With 60 questions the two are tied. With 400 questions and nearly the same scores the old prompt is worse beyond the noise.

**The terminal session in the clip:**

```console
demo $ tune-verdict verdict q60/old.json q60/new.json | head -5
60 items, scored pass/fail; alpha 0.05 for the comparisons together.
run         score  95% interval  vs best          cost
new-prompt  0.750  0.628-0.842   best             -
old-prompt  0.683  0.558-0.787   tied (p=0.4240)  -

demo $ tune-verdict verdict q400/old.json q400/new.json | head -5
400 items, scored pass/fail; alpha 0.05 for the comparisons together.
run         score  95% interval  vs best           cost
new-prompt  0.750  0.705-0.790   best              -
old-prompt  0.682  0.635-0.726   worse (p=0.0067)  -
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fhlqixivai), 2026-12-24

---

tune-verdict tells you if your test set is big enough before you train a model. With 100 questions, a real 5 point gain can easily go unnoticed. The plan command shows how many questions you need.

**What it shows:** A terminal recording of tune-verdict plan. With 100 items the smallest gain it can find is none, 8.9 or 12.8 points, depending on how many answers change. With 1,000 items it is 2.1, 2.9 or 4.1 points.

**The terminal session in the clip:**

```console
demo $ tune-verdict plan --items 100 --gain 5
100 items. A run beats another when the exact paired test gives p <= 0.05; the power asked is 80%.

Items changed   Smallest gain found  Items for a 5-point gain
5% (5 items)    none                 157
10% (10 items)  8.9 points           337
20% (20 items)  12.8 points          658

Items changed: items one run gets right and the other wrong. Smallest gain: the difference in score, in points, the test finds that often.
This is the item noise of one pair of runs. Any gain needs at least 6 changed items, all won by the same run. Judged over seeds, a setting needs 4 seeds to be told apart from another setting, and 6 to beat the base.

demo $ tune-verdict plan --items 1000 --gain 5
1000 items. A run beats another when the exact paired test gives p <= 0.05; the power asked is 80%.

Items changed    Smallest gain found  Items for a 5-point gain
5% (50 items)    2.1 points           157
10% (100 items)  2.9 points           337
20% (200 items)  4.1 points           658

Items changed: items one run gets right and the other wrong. Smallest gain: the difference in score, in points, the test finds that often.
This is the item noise of one pair of runs. Any gain needs at least 6 changed items, all won by the same run. Judged over seeds, a setting needs 4 seeds to be told apart from another setting, and 6 to beat the base.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ev7q5phf2f), 2026-12-24

---

tune-verdict fine-tunes open models on your own machine and tells you which run really did better on your own test set. Here it follows six training runs. Five end up tied, so it recommends the cheapest of them.

**What it shows:** Sped-up recording of the tune-verdict page during six training runs. Loss curves and scores fill in as runs finish. The final verdict says five runs are tied and recommends the cheapest.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ejvwxnh3yb), 2026-12-23

## Releases

- 2026-12-24: [v0.6.0](https://github.com/jacob-adm/tune-verdict/releases/tag/v0.6.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gf6deho7vn)
