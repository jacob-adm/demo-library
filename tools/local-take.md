# local-take

Makes short video clips with sound from a prompt or a still image, using a model that runs on your Mac. A command and an MCP tool for agents.

Install and full documentation: https://github.com/jacob-adm/local-take

## Demos

local-take refuses to start a video clip when your Mac is short of memory. It needs 16 GB available, and this Mac had 15. Nothing was started, and an agent gets the reason as JSON.

**What it shows:** Terminal recording. local-take check prints disk_free 23.2 GB, memory_available 15.1 GB, swap_used 13.0 GB and "16.0 GB of available memory is needed to start and there is 15.1 GB", exit 1. local-take make "A narrow winter garden behind a brick house, light rain, still camera." prints state refused with the same reason, exit 2, and starts nothing. local-take --json check `|` jq "{exit, errors}" prints exit 1 and the reason as a message in errors. An agent should report a refusal and leave closing programs to the user. The next step is to close a large program and run local-take check again. Exit 0 means a clip can start. Install with pip install git+https://github.com/jacob-adm/local-take, then local-take setup, which shows the model license first and downloads 45 GB.

**The terminal session in the clip:**

```console
film $ local-take check; echo "exit $?"
disk_free	23.2 GB
memory_available	15.1 GB
swap_used	13.0 GB
local-take: 16.0 GB of available memory is needed to start and there is 15.1 GB
exit 1
film $ local-take make "A narrow winter garden behind a brick house, light rain, still camera."; echo "exit $?"
id	20261225-010211-f715
state	refused
local-take: 16.0 GB of available memory is needed to start and there is 15.0 GB
exit 2
film $ local-take --json check | jq "{exit, errors}"
{
  "exit": 1,
  "errors": [
    {
      "message": "16.0 GB of available memory is needed to start and there is 14.6 GB"
    }
  ]
}
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5io2io3vkx7), 2026-12-25

---

local-take lets an AI agent make a video clip on your Mac. The agent checks that there is room, starts the clip, waits, looks at the result and reports what fits. This clip is almost silent, and the agent asks you to listen.

**What it shows:** Terminal recording, the wait is sped up. mcp.json holds {"mcpServers": {"local-take": {"command": "local-take", "args": ["mcp"]}}}. The command is claude -p "Make a two second clip with local-take, seed 8: a small wooden boat on a calm lake at dawn, mist, still camera, clear audible sound of water. Check first, wait until it is done, then look at the stills." --mcp-config mcp.json --allowedTools with the MCP tools take_check, take_start and take_status, plus Read and `Bash(sleep:*)`. The agent reports that boat, lake, light, mist and still camera fit, and that it cannot confirm the sound. The clip then plays twice, a wooden boat on a misty lake. Its sound is almost silent. The clip took about two minutes. Needs an Apple silicon Mac and 16 GB of available memory. Install with pip install git+https://github.com/jacob-adm/local-take, then local-take setup, which shows the model license first and downloads 45 GB.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5io2inpnu3h), 2026-12-25

---

local-take makes short video clips with sound on a Mac, from a description or a still image. The model runs on the Mac, so a clip needs no account or online service. An AI agent can call it as a tool. It made this clip.

**What it shows:** AI-generated clip. Through a frosted window at dusk, a grey-haired person in a red cardigan talks on an old telephone in a warm kitchen, seen from behind, while the camera pulls back.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ejvvtmifyh), 2026-12-23
