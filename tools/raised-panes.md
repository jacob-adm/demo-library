# raised-panes

Rounded, raised panes for iTerm2, in light, dark and mixed skins.

Install and full documentation: https://github.com/jacob-adm/raised-panes

## Demos

raised-panes is a free, open source skin for iTerm2 on the Mac. Every pane becomes its own card, light, dark or alternating like an Othello board.

Point your agents at the PromptPro CLI and watch them coordinate.

**What it shows:** Screen recording of iTerm2 on a Mac, 85 seconds, filmed in one take, with captions. One tab is split into four panes with Command-D and Shift-Command-D, and each pane is a rounded, raised card. "panes light" and "panes dark" change every open pane. Control-Option-L switches between light and dark. "panes othello" alternates dark and light cards, and Control-Option-Z swaps them. The tabs behind change too. The Scripts menu, under Raised Panes, lists all five skins. The Mac turns light and the panes follow. The line between panes is dragged, and the window is moved and maximised. Then PromptPro fills in a saved prompt with: promptpro use "Add an option" --set option="--top N" --set what="N most common words". Two Claude Code agents, Builder and Reviewer, work side by side at 2x speed on a small Python tool. Builder adds the option. Reviewer finds that --top -1 prints nothing and reports no error. Builder fixes it, runs the tests and reports back. To install: turn on Settings `>` General `>` Magic `>` Enable Python API in iTerm2, run pipx install git+https://github.com/jacob-adm/raised-panes@v0.1.0, then panes install --default, then quit iTerm2 and open it again. Quitting ends whatever is running in it. To remove it, run panes uninstall and quit iTerm2.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5kision46dd), 2026-12-26
