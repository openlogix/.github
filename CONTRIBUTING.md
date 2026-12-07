# Developing Open Logix with AI

This page is for people who want to change Open Logix itself: its products, packages, website and shared CI. To *use* Open Logix, start at [www.openlogix.org](https://www.openlogix.org). Each repo may add its own page for developers, such as Logix IDE's [DEVELOPERS.md](https://github.com/openlogix/logix-ide/blob/main/DEVELOPERS.md), with its setup and everyday tasks.

## How Open Logix is developed

Open Logix is developed by prompting [Claude Code](https://claude.com/claude-code), an AI coding assistant. A developer describes what should change, in plain language, and Claude Code writes and changes the code, tests, workflows and docs, runs the tests and reports back.

So developers aren't expected to read or write the code, much like the machine code a compiler makes from a high-level language. To change something, describe the change to Claude Code in the repo's folder: what you want and why, not how to code it. Then try it and check that the repo's tests pass. Editing code by hand works too, but the next prompt may change it again without knowing why; put the reason in the AI spec or in the prompt instead.

## What the source of truth is

- **The AI spec:** each repo's `CLAUDE.md`. It holds the repo's goals, requirements, design, decisions and open items, and Claude Code reads it at the start of every session. When the design changes, the AI spec changes with it, in the same pull request.
- **The code and its tests:** what the product does today, and how a change is checked.
- **Not design docs.** A design doc or proposal helps while something is being decided. Once it's built, what it decided lives in the AI spec and the code, and the doc is marked obsolete.

## The rules, and who owns them

- **Org rules** (shared by every Open Logix repo: products, principles, brand, wording, releases, remote updates, CI) live in one place: the website repo's [`CLAUDE.md`](https://github.com/openlogix/openlogix.github.io/blob/main/CLAUDE.md).
- **Repo rules** live in that repo's own `CLAUDE.md`, which points to the org rules for the rest.
- **One owner per rule:** a rule is written once, where it belongs, and other places point to it. When a decision affects several repos, each repo's owner is updated in its own pull request.

Follow both: the org rules everywhere, and each repo's rules in that repo. Claude Code knows them, so when you're unsure which applies, or why, ask it.

## Keep everything in the repos

- **The whole AI spec is checked in.** Never keep rules or know-how in local files that aren't committed (such as a personal `CLAUDE.md` or notes): other developers, and their AI agents, can't see them.
- **Nothing checked in points to a Claude artifact** (a design doc, a slide deck, a Claude Doc or any other claude.ai link). What a repo needs is written in the repo.
- **No personal information** in any repo: no local paths, names or email addresses beyond what git records.

## Learning a repo

Ask Claude Code. Start it in the repo's folder and ask what the repo is, how it's laid out, how it's built and tested, what a rule means or why something was decided. It answers from the AI spec and the code, which are kept complete for exactly that. The repo's README and its developers' page, where it has one, give the setup.

## Pull requests and CI

Changes reach `main` by pull request, and CI is strict: warnings are errors and every check must pass before a merge. Pushing to `main` publishes, so a change that's live at once (such as the website) or that changes what users get (a remote config's `prod-channel.jsonc` or `assign.jsonc`) waits for a maintainer's review. The org rules say more (Strict CI, Remote updates, Pre-releases).

## License

By contributing, you agree that your contributions are licensed under the repo's license, MIT or Apache 2.0, at the option of whoever uses them.
