# git-overlap

Git commands that show which branches change the same files and which pairs conflict.

Install and full documentation: https://github.com/jacob-adm/git-overlap

## Demos

git-overlap can find the agent branches that went stale. Main moved on and two of six no longer merge into it. Three others change the same line, so pick one. Nothing is checked out. The shop is made up.

**What it shows:** Terminal recording with a made-up shop project and six branches. git for-each-ref --format='%(refname:short)' refs/heads/agent/ `|` tee branches.txt lists them. awk '{ print `"main\t"` $0 }' branches.txt `|` git pairmerge `|` awk -F `'\t'` '$3 == "conflict" { print $2 `"\t"` $4 }' prints agent/rounding and agent/tax, both in cart.py. Update those before they can land. git footprint main `<` branches.txt `|` git overlap `|` git pairmerge --onto main shows three pairs in conflict over search.py. git status shows that no tracked file changed. git footprint, git overlap and git pairmerge all come with the package. It finds text conflicts only, so two branches can merge and still break each other. Install with pip install git-overlap.

**The terminal session in the clip:**

```console
shop $ git for-each-ref --format='%(refname:short)' refs/heads/agent/ | tee branches.txt
agent/export
agent/mail
agent/rounding
agent/search
agent/tax
agent/tidy
shop $ awk '{ print "main\t" $0 }' branches.txt | git pairmerge | awk -F '\t' '$3 == "conflict" { print $2 "\t" $4 }'
agent/rounding	cart.py
agent/tax	cart.py
shop $ git footprint main < branches.txt | git overlap | git pairmerge --onto main | awk -F '\t' '$3 == "conflict" { print $4 }' | sort | uniq -c
   3 search.py
shop $ git status --short --branch
## main
?? branches.txt
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6exiodf), 2026-12-25

---

git-overlap can catch two agents giving the same number to a database change. Both made a file 0002 with a different name, so git merges them without a conflict. A short script from the docs lists both. The clinic is made up.

**What it shows:** Terminal recording with a made-up clinic project. The branch agent/phone adds migrations/0002_add_phone.sql and agent/names adds migrations/0002_split_name.sql. git merge-tree --write-tree agent/phone agent/names finds no conflict. git for-each-ref --format='%(refname:short)' refs/heads/agent/ `|` git footprint main lists the files each branch adds. sh same-number.sh runs that list through a short awk script and prints only the two files that share migrations/0002. The script is in docs/recipes.md of the repository. Renumber one of them before both have run. git footprint comes with the package. Install with pip install git-overlap.

**The terminal session in the clip:**

```console
clinic $ for b in phone names; do git diff --stat=60 main...agent/$b | head -1; done
 migrations/0002_add_phone.sql | 1 +
 migrations/0002_split_name.sql | 1 +
clinic $ git merge-tree --write-tree agent/phone agent/names > /dev/null && echo no conflict
no conflict
clinic $ git for-each-ref --format='%(refname:short)' refs/heads/agent/ | git footprint main
agent/front	A	front.txt
agent/names	A	migrations/0002_split_name.sql
agent/phone	A	migrations/0002_add_phone.sql
clinic $ sh same-number.sh
migrations/0002	agent/names	migrations/0002_split_name.sql
migrations/0002	agent/phone	migrations/0002_add_phone.sql
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmus2xjo2), 2026-12-25

---

git-overlap can find the file you started and forgot. Its git footprint command lists what each work folder changes, even files you never committed. In this made-up shop the lost PDF invoice sits in the search folder.

**What it shows:** Terminal recording of a made-up project with one git worktree per branch. A file was started and never committed, so git log --all --oneline -- `'*pdf*'` prints nothing.

To find it, name every worktree and compare it with main:
```sh
printf 'worktree:%s\n' ../shop-* | git footprint main
```

Each line is the worktree, a status and a file. A means added, M means modified. The line that matters is worktree:../shop-search, A, shop/invoice_pdf.py. The file is still there, unfinished.

git footprint comes with the git-overlap package. Install it with pip install git-overlap. For branches instead of worktrees use git branch --format='%(refname:short)' `|` git footprint main. Add --json for output a program can read.

**The terminal session in the clip:**

```console
shop $ git log --all --oneline -- '*pdf*'

shop $ ls -d ../shop-*
../shop-cart	../shop-emails	../shop-login	../shop-search

shop $ printf 'worktree:%s\n' ../shop-* | git footprint main
worktree:../shop-cart	M	shop/cart.py
worktree:../shop-emails	A	shop/emails.py
worktree:../shop-login	A	shop/login.py
worktree:../shop-search	A	shop/invoice_pdf.py
worktree:../shop-search	A	shop/search.py

shop $ cat ../shop-search/shop/invoice_pdf.py
def invoice_pdf(order):
    """One page per order, logo at the top."""
    # TODO: add the tax line
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5h2i2aba3cf), 2026-12-24

---

git-overlap can tell you which branch to merge last. It tries every pair in memory and names the files that collide. Here five made-up branches wait and one of them is in the way of three. The other four merge cleanly.

**What it shows:** Terminal recording on a made-up repository. git pairmerge tests every pair of five branches and finds three conflicts, all with the branch discounts. The other four branches then merge one after another.

**The terminal session in the clip:**

```console
demo $ cat ../pairs.sh; sh ../pairs.sh | git-pairmerge | grep conflict
#!/bin/sh
# Every pair of branches except main, once.
git for-each-ref --format='%(refname:short)' refs/heads | grep -v '^main$' |
awk '{for (i in b) print b[i] "\t" $0; b[NR] = $0}'
currency	discounts	conflict	pay.py
discounts	gift-cards	conflict	cart.py
discounts	vat	conflict	tax.py

demo $ sh ../pairs.sh | git-pairmerge | awk '/conflict/ {print $1; print $2}' | sort | uniq -c | sort -rn
   3 discounts
   1 vat
   1 gift-cards
   1 currency

demo $ for b in vat currency gift-cards emails; do git merge -q --no-edit $b >/dev/null && echo merged $b; done
merged vat
merged currency
merged gift-cards
merged emails
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fjin7lw7yo), 2026-12-24

---

git-overlap can catch two agents changing the same file. A short git hook looks into every worktree before a commit, even at work nobody has committed yet. Here agent A has to wait for one file and commits the other.

**What it shows:** Terminal recording of a git pre-commit hook that uses git-overlap. A commit to cart.py is stopped because another worktree is changing that file. A commit to pay.py goes through.

**The terminal session in the clip:**

```console
demo $ git worktree list | sed "s#.*/##"; cat .git/hooks/pre-commit
shop     0e165a1 [agent-a]
agent-b  0e165a1 [agent-b]
#!/bin/sh
# Is another agent changing the same file right now?
unset GIT_INDEX_FILE
trees=$(git worktree list --porcelain | sed -n 's/^worktree /worktree:/p')
files=$(echo "$trees" | git footprint main) || exit 1
echo "$files" | git overlap --with "worktree:$PWD" | cut -f3 |
  sed 's/.*/WAIT  & is being changed in another worktree/' | grep . && exit 1
exit 0

demo $ git commit -am "Round the total"
WAIT  cart.py is being changed in another worktree

demo $ git commit -am "Return the order"
[agent-a 508156b] Return the order
 1 file changed, 1 insertion(+), 1 deletion(-)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fe5em45lcv), 2026-12-24

---

git-overlap shows which branches will conflict before anyone merges them. It helps when several coding agents work on one repository at once. Here four branches touch two files and only one pair really conflicts.

**What it shows:** Terminal recording of git-overlap on a demo repository with four branches. It lists the files each branch changes and finds two pairs that share a file. A merge tried in memory shows one pair conflicts and the other merges cleanly.

**The terminal session in the clip:**

```console
demo $ git branch --list 'agent-*' --format '%(refname:short)' | tee ../branches
agent-1/discount
agent-2/tax
agent-3/send
agent-4/receive

demo $ git footprint main < ../branches | tee ../files
agent-1/discount	M	cart.py
agent-2/tax	M	cart.py
agent-3/send	M	mail.py
agent-4/receive	M	mail.py

demo $ git overlap < ../files | tee ../pairs
agent-1/discount	agent-2/tax	cart.py
agent-3/send	agent-4/receive	mail.py

demo $ git pairmerge < ../pairs
agent-1/discount	agent-2/tax	conflict	cart.py
agent-3/send	agent-4/receive	clean
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5emghepc7kc), 2026-12-23

## Releases

- 2026-12-24: [v0.9.0](https://github.com/jacob-adm/git-overlap/releases/tag/v0.9.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gpvyswmglt)
