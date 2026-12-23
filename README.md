# Agent700 API skill

Describe a task in Claude, Cowork, Cursor, Codex or ChatGPT. This skill helps you decide whether [Agent700](https://agent700.readme.io/reference/authentication-4) could help, choose a small test and identify what a person should still review.

[Download the skill](https://github.com/LevelUpDevelopment/use-agent700/releases/latest/download/use-agent700.zip) · [Read the setup guide](Agent700-Setup.pdf) · [See releases](https://github.com/LevelUpDevelopment/use-agent700/releases)

## Try it without an account

> Every Friday we copy order numbers and due dates from emails into a spreadsheet. Could Agent700 help? Show me how to test the idea with made-up data. No uploads or live calls.

Expect a recommendation, an example and a way to measure accuracy. For developers, the skill also covers structured output, saved agent revisions, embeddings, tool selection, evaluations and usage.

## Install

Download **use-agent700.zip** from the release assets. GitHub’s automatically generated source archive contains the whole repository.

| App | Installation |
| --- | --- |
| Claude and Cowork | Upload the ZIP in the skills or plugins menu. Enable it for the account you use in both apps. |
| ChatGPT | In the skills menu, choose the option to upload from your computer and select the ZIP. |
| Cursor and Codex | Extract the ZIP and copy the entire `use-agent700` folder into `~/.agents/skills/` or your project’s `.agents/skills/` directory. |
| Claude Code | Copy the extracted folder into `~/.claude/skills/`. |

Keep one active copy in each client. If you already have the skill, update that copy.

## Connect when you need live data

> Walk me through connecting my own Agent700 account in this app. Check my session only. Do not run a model.

The skill includes instructions. It grants no API access or credits. Live calls require an approved connection or backend, and model usage can incur charges. The [first-use walkthrough](references/first-use.md) covers private sign-in, app password creation, testing, rotation and revocation.

Keep passwords, tokens and customer data out of chat, issues, pull requests and logs. If a credential was exposed, revoke it in [App Passwords](https://app.agent700.ai/app-passwords).

## Revise the skill

Edit [SKILL.md](SKILL.md), the [client metadata](agents/openai.yaml) or the guides for [connections](references/connections.md), [API calls](references/api-recipes.md) and [live checks](references/live-checks.md). Use synthetic examples.

Run the following from the repository root with Python 3.9 or newer.

```sh
python3 package.py
```

The script checks local references and builds `dist/use-agent700.zip` from the listed skill files and the license notice. Review the archive, test discovery and private setup separately, then attach the ZIP and current PDF to a tagged GitHub release.

## License

Copyright (c) 2026 Level Up Development LLC.

The skill, packaging code and setup guide are available under the [MIT License](LICENSE). You may use, adapt and redistribute them, including commercially. Keep the copyright and permission notices with copies or substantial portions.

Access to the Agent700 service is separate. This license grants no API credentials, credits or trademark rights.
