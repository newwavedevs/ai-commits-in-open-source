# AI commits in open source

How many commits in well-known open source projects are signed by an AI coding tool? We counted them in 93 projects, from January 2025 to 24 December 2026.

| Period | Commits | Signed by AI | Share | Projects with a signature |
|---|---|---|---|---|
| January to June 2025 | 38,552 | 5 | under 0.1% | 3 of 93 |
| July to December 2025 | 40,121 | 181 | 0.5% | 24 of 93 |
| January to June 2026 | 46,026 | 2,663 | 5.8% | 64 of 93 |
| July to 24 December 2026 | 66,171 | 11,021 | 16.7% | 71 of 93 |

The average hides a wide gap. In the last period the median project is at 3.4%, and three projects (Storybook, Grafana and pandas) produced 56% of all signed commits.

## Files

- [`data/projects.csv`](data/projects.csv): commits and signed commits for each project in four half-year periods.
- [`data/months.csv`](data/months.csv): monthly totals, with a column for each tool.
- [`count.py`](count.py): the script that recognizes a signature. It has no dependencies.

## What counts as a signature

- An AI tool is the author or a co-author of the commit.
- The message has a line such as `Assisted-by`, `AI-assisted` or `Claude-Session` with a tool in it.
- The message has the "Generated with" line that some tools add.

Merge commits and automation bots such as Dependabot and Renovate are left out. So are co-author lines that GitHub adds when someone accepts a suggestion from a review bot.

## Limits

- Signing is voluntary, and some tools do it by default while others do not. The numbers show the least AI use there can be, and they do not rank the tools.
- One signature can stand for one line or for a whole feature.
- Personal agent accounts that do not name a tool, such as `kitten-agent` in Expo, are not counted as signed. We saw about 130 such commits in the last period.
- The projects were chosen by hand because web product teams build on them. They do not stand for all open source. One of the 93, Terraform, has been source available under the Business Source License since 2023. It is kept because product teams use it.
- The month is the date the commit was made final. A squashed pull request counts as one commit.

## Earlier work

[RedMonk](https://redmonk.com/sogrady/2026/07/30/writing-open-source/) and [Andrew Nesbitt](https://nesbitt.io/2026/08/06/a-year-of-ai-disclosure-in-critical-packages.html) measured this before us. We checked our script against [Nesbitt's open data](https://github.com/andrew/critical-ai-scan). In the 63 projects we share, over the same dates, his data marks 2,187 commits. Our script found 2,141 of them and 305 more. Of the 46 it does not count, 30 are curl commits where `Assisted-by` credits a person, and 16 are react-router commits with an `Assisted-By: devx/...` line, which does not name an AI tool.

A study of 128,018 GitHub projects, [Agentic Much? Adoption of Coding Agents on GitHub](https://arxiv.org/abs/2601.18341), estimated that 22% to 29% of them had adopted a coding agent by February 2026. It counts projects and we count commits, so the two figures cannot be compared. A [census of more than 180 million repositories](https://arxiv.org/abs/2606.24429) by Arsham Khosravani and Audris Mockus found Claude Code ahead of every other agent, with 886,122 commits in 17,295 projects up to April 2026. It uses another sample and other methods than ours, so the figures are not the same measurement.

## License

Code: [MIT](LICENSE). Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you use the numbers, please link to this repository.

The scripts and this text were written with Claude Code.

Made by [New Wave Devs](https://newwavedevs.com/), an IT staff augmentation company.
