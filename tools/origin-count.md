# origin-count

Tells an agent how many separate sources are behind a set of news pages, so republished copies of one report are not counted as separate confirmations. Offline command and MCP tool.

Install and full documentation: https://github.com/jacob-adm/origin-count

## Demos

origin-count can clean up a job search. Agencies copy the same advert, change a line and post it again. It compares the texts and groups the copies. These eight made-up adverts turn out to be three jobs.

**What it shows:** Terminal recording. Eight made-up job adverts are listed. origin-count puts five of them in one group and two in another because they share text, and one stands alone.

**The terminal session in the clip:**

```console
demo $ ls; fold -sw 96 agency-3.txt | head -5
agency-1.txt		agency-3.txt		board-1.txt		company-site.txt
agency-2.txt		agency-4.txt		board-2.txt		museum.txt
URGENT ROLE. Apply today.

You will own the build and release pipeline for a payments platform used by four thousand
shops. The team is six engineers who ship every day and share the on-call week. You will write
Python and Terraform, review the work of coding agents, and decide what is allowed to reach

demo $ origin-count *.txt
1	0,1,2,3,6	-	shared-text
2	4,5	-	shared-text
3	7	-	-
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fhlqjdfn6i), 2026-12-24

---

origin-count tells you how many separate sources are behind a set of web pages. In this demo five news pages report the same event, but three are copies of one report, so there are three sources and not five.

**What it shows:** Five made-up news pages report the same bridge closure. A terminal recording shows origin-count reading them and finding that three share their text. The pages are then coloured by source, showing five pages but three separate sources.

**The terminal session in the clip:**

```console
demo $ ls -1
0-demo-times.html
1-demo-herald.html
2-demo-post.html
3-demo-radio.html
4-demo-weekly.html

demo $ origin-count *.html
1	0,1,2	-	shared-text
2	3	-	-
3	4	-	-
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5eq6qpb2pfr), 2026-12-23
