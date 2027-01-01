# ado-board-agent

Run any coding agent from Azure DevOps Boards cards, through the REST API.

Install and full documentation: https://github.com/jacob-adm/ado-board-agent

## Demos

If your code is on GitHub, Copilot can already take work from Azure Boards. It doesn't support Azure Repos. ado-board-agent does, with a coding agent you choose. Two agents can't take the same card, and it closes only after the merge.

**What it shows:** Terminal recording of ado-board-agent on a real Azure DevOps board with a made-up shop. It takes a card tagged ready, a coding agent writes the code, the tests pass and a pull request opens. After a person merges it, the next round closes the card.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5yzjk6bxiua), 2027-01-01

---

ado-board-agent closes a card only when its work is merged. The pull request is still open, so the answer is no. After the merge the same command closes the Azure DevOps card. The shop is made up.

**What it shows:** Terminal recording. An agent has finished card 39 and its pull request 19 is open. ado-board-agent finish 39 answers that the pull request is not merged yet, it is active. az boards work-item show says the card is still Active. az repos pr update --id 19 --status completed merges it. ado-board-agent finish 39 now says finished True and the card is closed. The tool also compares the merged commit with the one that passed the checks. It never merges by itself. The coding agent's work was done before the recording. Recorded on a real Azure DevOps project with a made-up shop. The organization's name is replaced on screen and waits are sped up. Install with pip install git+https://github.com/jacob-adm/ado-board-agent.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jusptn4sel), 2026-12-26

---

ado-board-agent can run suite-gate before a pull request opens. Here harness-2609 adds a task that starts when a folder opens in VS Code. The tests pass, suite-gate says no, and the card says why.

**What it shows:** Terminal recording. The checks in .ado-board-agent.json are python3 -m unittest and suite-gate gate main HEAD. Card 37 asks for a .vscode/tasks.json that installs requirements when the folder opens. After claim 37 and run 37, report 37 says the card is blocked. The comment on it says unittest passed and suite-gate failed with a high finding, HEAD adds agent file .vscode/tasks.json. No pull request was opened. A person can still decide to accept the file. last-comment is a small script for this clip that prints a card's newest comment with az devops invoke. The agent set in .ado-board-agent.json is h2609 --mode bypass --max-cost 1 with claude-opus-5-5. Recorded on a real Azure DevOps project with a made-up shop. The organization's name is replaced on screen and waits are sped up. Install with pip install git+https://github.com/jacob-adm/ado-board-agent.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jusptbvzcp), 2026-12-26

---

ado-board-agent tells you when a card can't be done. This one wants free delivery from 50 euros, but an agreed test says 75. The agent in harness-2609 changes nothing and writes the reason on the card.

**What it shows:** Terminal recording. A test named test_free_from_75_as_in_the_contract says that 74.99 euros still pays for delivery. AGENTS.md says existing tests may not be changed. ado-board-agent claim 38 and run 38 start the agent. The answer is that card 38 is blocked because the agent changed nothing. The comment on the card explains the conflict between the card and the test. The card is back in state New with the tag agent-blocked. To try again, answer the comment and replace that tag with ready. last-comment is a small script for this clip that prints a card's newest comment with az devops invoke. The agent set in .ado-board-agent.json is h2609 --mode bypass --max-cost 1 with claude-opus-5-5. Recorded on a real Azure DevOps project with a made-up shop. The organization's name is replaced on screen and waits are sped up. Install with pip install git+https://github.com/jacob-adm/ado-board-agent.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5juspswz76m), 2026-12-26

---

ado-board-agent takes an Azure DevOps card to a pull request. harness-2609 writes the code, the tests run, and only then the pull request opens. Merging stays with you. The shop is made up.

**What it shows:** Terminal recording. Card 36 asks for delivery to Belgium at 5.95 euros. ado-board-agent claim 36 takes it. ado-board-agent run 36 starts the coding agent in a separate worktree, which took 22 seconds. ado-board-agent report 36 runs python3 -m unittest, pushes the branch and prints the address of the pull request. az repos pr show says it is active. The change adds the price and a new test file. The agent set in .ado-board-agent.json is h2609 --mode bypass --max-cost 1 with claude-opus-5-5. Recorded on a real Azure DevOps project with a made-up shop. The organization's name is replaced on screen and waits are sped up. Install with pip install git+https://github.com/jacob-adm/ado-board-agent.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5juspskoe2k), 2026-12-26

---

ado-board-agent keeps two agents off the same card. Both go for one Azure DevOps card at the same moment. One gets it. The other is told no before it starts any work. The shop is made up.

**What it shows:** Terminal recording with two clones of one repository, alice and bob. ado-board-agent next shows card 32, Delivery costs for Belgium, state New. xargs -P2 then starts ado-board-agent claim 32 in both clones at once. bob gets claimed True. alice gets the message that card 32 was changed by somebody else at the same moment, not claimed. After that, next says no card has the tag ready. A card is offered when it has the tag ready, and a claim replaces that tag with agent-working. Recorded on a real Azure DevOps project with a made-up shop. The organization's name is replaced on screen and waits are sped up. Install with pip install git+https://github.com/jacob-adm/ado-board-agent.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jusps6xca4), 2026-12-26

## Releases

- 2026-12-25: [v0.1.0](https://github.com/jacob-adm/ado-board-agent/releases/tag/v0.1.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5jhtbdk7fb2)
