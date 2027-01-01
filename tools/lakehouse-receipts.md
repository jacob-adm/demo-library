# lakehouse-receipts

Checks for Databricks: is a failed run safe to repair, do the tests pass on serverless, and is a deployment exactly what was approved. Leaves a receipt for each check.

Install and full documentation: https://github.com/jacob-adm/lakehouse-receipts

## Demos

Databricks has its own impact analysis in beta. It uses lineage, so new or rarely used things can be missing. lakehouse-receipts tests the SQL of views and queries instead. It can't read notebooks, so use both.

**What it shows:** Terminal recording of lakehouse-receipts on Databricks with a made-up shop. Before a column is renamed, it names a function, a saved query and a view that would stop working. For another column it finds nothing that would stop working.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5yzjk6f54qw), 2027-01-01

---

lakehouse-receipts finds the facts, PromptPro holds my prompt, harness-2609 writes the note. The owner of a failed Databricks job learns what happened and what to do first. The job is made up.

**What it shows:** Terminal recording. lakehouse-receipts repair RUN_ID `|` grep -E `"repair|undoes"` `|` tee check.txt keeps the findings and leaves out the owner and the address. promptpro-cli use "Write to the owner" `<` check.txt `>` task.txt fills a saved prompt with them. h2609 --mode plan --max-cost 1 "$(cat task.txt)" may only read. Its note says the job added 100 rows before it failed, that it is not safe to repair yet, and that the RESTORE command comes first. It cost 0.0121 dollars. A person should read the note before sending it. Recorded on a Databricks trial workspace. The address is replaced on screen and the waits are sped up. Install with pip install git+https://github.com/jacob-adm/lakehouse-receipts. It uses the signed-in Databricks CLI.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jr77xjha6s), 2026-12-25

---

lakehouse-receipts and harness-2609 fix code that only fails on Databricks. A coding agent gets the findings, not the access. It changes one file. Then Databricks runs the tests again and all three pass.

**What it shows:** Terminal recording with a made-up invoice project. pytest -q passes three tests on a Mac. lakehouse-receipts test `|` grep high `|` tee why.txt shows that all three fail on Databricks with locale.Error, because the German locale is not installed there. Then h2609 --mode bypass --max-cost 1 --check "pytest -q" gets the task to read why.txt and fix invoices.py, not the tests. Its commands run in a sandbox without the network. It writes the German number format in code. git diff --stat shows one changed file, and lakehouse-receipts test then says 3 passed. The model is claude-opus-5-5. Runs like this cost about 4 to 5 cents. Recorded on a Databricks trial workspace. The address is replaced on screen and the waits are sped up. Install with pip install git+https://github.com/jacob-adm/lakehouse-receipts. It uses the signed-in Databricks CLI.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jr77x52grx), 2026-12-25

---

lakehouse-receipts deploys only what you approved. I approve a fix for a Databricks job. Then a price in the code changes, and the deployment is refused. I take that back and it goes out. The shop is made up.

**What it shows:** Terminal recording. A bug fix for a made-up job is committed. lakehouse-receipts plan --save ../plan.json shows one changed file and prints the command that approves it, lakehouse-receipts deploy ../plan.json --approve CODE. Then sed changes a price in that file from 20.0 to 2.0. The approved command now answers that src/load_orders.py was changed since the plan was saved, and nothing was deployed. After git restore src/load_orders.py the same command says deployed prod. The code is for a person to pass on after reading the plan, not for an agent. Recorded on a Databricks trial workspace. The address is replaced on screen and the waits are sped up. Install with pip install git+https://github.com/jacob-adm/lakehouse-receipts. It uses the signed-in Databricks CLI.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jr77wspki2), 2026-12-25

---

lakehouse-receipts runs your tests where the job will run. Two tests pass on my Mac and fail on Databricks, because a file name has a capital letter. I rename the file and both pass there too.

**What it shows:** Terminal recording. pytest -q says 2 passed on a Mac. lakehouse-receipts test uploads the files git tracks, runs pytest in one serverless job and deletes the upload. There both tests fail with FileNotFoundError for prices.csv. git ls-files shows the file is named Prices.csv. A Mac usually ignores that difference, Linux does not. After git mv Prices.csv prices.csv the same command says 2 passed. The project is made up. The run uses paid serverless compute. Recorded on a Databricks trial workspace. The address is replaced on screen and the waits are sped up. Install with pip install git+https://github.com/jacob-adm/lakehouse-receipts. It uses the signed-in Databricks CLI.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jr77wikyh5), 2026-12-25

---

lakehouse-receipts tells you if a failed Databricks job is safe to run again. This one had already added 100 orders. It prints the command that takes them out. The next check is clean. The shop is made up.

**What it shows:** Terminal recording. lakehouse-receipts repair RUN_ID checks a failed run of a made-up nightly job. The result is UNSAFE, because load_orders failed after appending 100 rows and a repair can append them again. It prints RESTORE TABLE workspace.demo_shop.orders TO VERSION AS OF 9. A person runs that with databricks experimental aitools tools query. SELECT `count(*)` then gives 300, as before the job. The same repair check now says REPEATABLE, because the rows were removed. The bug in the job itself still needs a fix. The check only reads and never runs the RESTORE. The owner's address is replaced too. Recorded on a Databricks trial workspace. The address is replaced on screen and the waits are sped up. Install with pip install git+https://github.com/jacob-adm/lakehouse-receipts. It uses the signed-in Databricks CLI.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jr77w3wwma), 2026-12-25

## Releases

- 2026-12-25: [v0.3.0](https://github.com/jacob-adm/lakehouse-receipts/releases/tag/v0.3.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jc3tbs5o2n)
- 2026-12-25: [v0.2.0](https://github.com/jacob-adm/lakehouse-receipts/releases/tag/v0.2.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwili3sezh)
- 2026-12-25: [v0.1.0](https://github.com/jacob-adm/lakehouse-receipts/releases/tag/v0.1.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irj3tcghtb)
