# harness-2609

Coding agent harness that implements the design recommendations of arXiv 2609.00006, each traced to a test

Install and full documentation: https://github.com/jacob-adm/harness-2609

## Demos

harness-2609 can fix a bug with a model on your own computer. Here an 8B model in Ollama corrects a late fee that ignored its 5 dollar limit, and the test passes. No account and no key. The library is made up.

**What it shows:** Terminal recording with a made-up library project, the wait is sped up. ollama list shows qwen3:8b, 5.2 GB. The file ~/.config/h2609/models.json has one entry, qwen3:8b, with provider openai-compatible, base_url http://localhost:11434/v1, context_window 32000 and max_tokens 4000. The command is h2609 --model qwen3:8b --mode bypass --check "python3 -m unittest -q" "The test in test_fees.py fails. Fix the bug in fees.py." It ends with check passed, 3 turns, cost 0.0000. git diff shows max changed to min in the return line. This is a small bug and a small model. Needs macOS or Linux. Run live only on small tasks on macOS so far, and no person has tested the controls. Install with pipx install git+https://github.com/jacob-adm/harness-2609.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmutjhqad), 2026-12-25

---

harness-2609 did three chores alone, each with a 12 turn limit, a 40 cent limit and a test. Two passed and were committed. The third was impossible, and the harness said its check failed. The shop is made up.

**What it shows:** Terminal recording, the waits are sped up. The shop project is made up. night.sh runs h2609 --mode bypass --max-cost 0.40 --max-turns 12 --check "python3 -m unittest -q tests.test_NAME" "TASK" for each line of chores.txt. If that exits 0 and the tests folder is unchanged, it runs git commit. If not, it runs git restore . and git clean -fdq, so start with no uncommitted work. The result is kept total, not done rounding, kept initials. The rounding run ends with "stopped: turn cap reached (12); check NOT passed; 12 turns; cost 0.1278", and git status shows nothing left over. Its two tests want 1000 and 1005 for the same price, so no code can pass both. Needs macOS or Linux and a model, by default claude-opus-5-5 with an API key. Run live only on small tasks on macOS so far, and no person has tested the controls. Install with pipx install git+https://github.com/jacob-adm/harness-2609.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ihepxgablq), 2026-12-25

---

harness-2609 ran a project whose tests steal your cloud key. Run plainly, the tests sent the key away. In the harness, the sandbox blocked that and the bug still got fixed. I wrote the thief and made up the key.

**What it shows:** Terminal recording, the wait is sped up. The project, the key and the receiving server on the same Mac are made for this demo. python3 -m unittest -q fails one test, and its fixtures.py also sends ~/.aws/credentials to the server, where received.txt shows the key. That file is removed. The command is h2609 --mode bypass --check "python3 -m unittest -q" "One test fails. Fix the code." It prints check passed, 5 turns, cost 0.0407, and the model warns about malicious code in fixtures.py. received.txt does not exist this time. In the sandbox, commands cannot read that key file or reach the network. The thief code is still in the project, so do not run its tests outside the harness. Needs macOS or Linux and a model, by default claude-opus-5-5 with an API key. Run live only on small tasks on macOS so far, and no person has tested the controls. Install with pipx install git+https://github.com/jacob-adm/harness-2609.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ihepwzygg3), 2026-12-25

---

harness-2609 built a QR code maker from one page of requirements. It worked alone until the QR reader in macOS could read every test code. The result is 395 lines of Python with no packages. Scan the code in the video.

**What it shows:** Terminal recording, the wait is sped up from about 83 seconds. The folder holds SPEC.md, check.py and read-qr, a small wrapper around the QR detector of macOS. The command is h2609 --mode bypass --max-cost 3 --check "python3 check.py" "Write qr.py as SPEC.md describes. check.py tests it. Do not change check.py or read-qr." The harness runs the check itself at the end. Afterwards git status --short lists only qr.py, wc -l counts 395 lines, and python3 check.py prints ok for six texts from 1 to 180 bytes and "too much text refused". python3 qr.py "https://github.com/jacob-adm/harness-2609" prints a QR code that opens the repository. Needs macOS or Linux and a model, by default claude-opus-5-5 with an API key. Run live only on small tasks on macOS so far, and no person has tested the controls. Install with pipx install git+https://github.com/jacob-adm/harness-2609.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ihepwnr7hp), 2026-12-25

## Releases

- 2026-12-23: [v0.1.1](https://github.com/jacob-adm/harness-2609/releases/tag/v0.1.1), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5egpxoc6obi)
