# prompt-cicd-example

Working example of CI/CD for prompts, with versioned prompts and chat templates, saved outputs, tests and a deploy to Hugging Face

Install and full documentation: https://github.com/jacob-adm/prompt-cicd-example

## Demos

prompt-cicd-example is a working example of CI/CD for prompts. A pull request shows the exact text each model would receive, and going back a version is a one line change.

**What it shows:** Terminal demo of prompt-cicd-example, run in a clone of the repository.
1. One space is deleted from templates/llama-2-7b-chat.jinja. "python promptcd.py check" prints "FAIL saved/llama-2-7b-chat/follow-up.txt changed" and shows the prompt before and after. The space before the end marker `</s>` is gone.
2. A new prompt version is released with "python promptcd.py release support-triage 1.2.0". "python promptcd.py promote production 1.2.0" answers "error: support-triage 1.2.0 has no evaluation on llama-3.2-1b-instruct".
3. "python promptcd.py promote production 1.0.0" prints "production: 1.1.0 `->` 1.0.0. Commit it and open a pull request". "git diff -U0 environments" shows one changed line, the prompt version.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5z4xd7e7p7y), 2027-01-01
