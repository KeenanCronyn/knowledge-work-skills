# Installation and updates

Review the source before enabling any external skill. Skills are instructions, not trusted system policy; they do not grant access to your data or automatically authorise actions. Installation features and availability depend on the product and account.

## 1. Get the files

Choose a ZIP from the [catalogue](../README.md), or clone/download the repository and build:

```bash
python -m pip install -r requirements-dev.txt
python scripts/build.py
```

The build outputs `dist/skills/<name>/skill.zip` (one top-level skill folder containing its `SKILL.md`), `dist/release/<name>.zip` (same archive with a distinct download name), a collection ZIP, and SHA-256 checksums. The collection ZIP is for transport, not a single skill upload. Extract it to get the independent ZIPs. No need to install all the skills.

## 2. ChatGPT

For accounts with Skills enabled, open [Skills](https://chatgpt.com/skills) or Plugins → Skills. Use Add → Upload from your computer and select the ZIP for the skill. Review any upload or security warnings. The official documentation supports installation of standalone skills and workspace sharing. For explicit use, name the skill in the prompt or select it in the mention menu if your interface offers it. A multiple-file selection may be possible in your UI, but bulk import of a collection ZIP and automatic GitHub synchronisation have not been verified.

[Official OpenAI guide: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). The icon/metadata and invocation preferences are OpenAI-specific optional metadata, not a universal guarantee about activation or UI. Workspace administrators may restrict installation.

## 3. Claude (web or desktop)

According to the current [Claude help guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude), use Plugins → Add → Upload plugin for a skill ZIP, or Customize → Skills → Add/Create/Upload a skill in the older interface. Follow its prompts, enable the skill, and use the skill by name or ask a task that matches its description. See [custom skill packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) for the top-level-folder ZIP structure. Individual ZIPs are designed to match that structure; live upload and invocation were not tested in Claude. If the host rejects optional `agents/` metadata, copy the skill folder without `agents/` and re-zip the folder; do not remove sources, references or licence notices. No marketplace manifest is included.

## 4. Claude Code and Codex

Clone/download the repository, review a selected complete skill folder and copy it into the agent's skill directory. For project-local use, use `.claude/skills/<skill-name>/` (Claude Code) or `.agents/skills/<skill-name>/` (Codex). For user-wide use, follow the host's documented home-directory equivalents. Start a fresh session and request the skill by name. [OpenAI's CLI installation guide](https://developers.openai.com/api/reference/cli) lists these directory conventions and a GitHub CLI skill installer; check `gh skill install --help` for your installed CLI version and the repository support before using that optional method. Do not assume that CLI installation synchronises the web chat product's skills. This repository has not been tested with the GitHub skill installer.

## 5. Update

A tagged GitHub release is a versioned snapshot of the repository. Download the newer individual ZIP and use the host's supported update/reinstall controls, or replace the reviewed skill folder in your local coding-agent setup. Avoid keeping conflicting versions with identical skill names. Do not assume chat apps automatically pull future GitHub changes. For organisation-shared skills, use your workspace's own sharing and update controls; propagation semantics may differ.

## 6. Check that it works

Try a representative positive example and a negative control in a fresh session, preferably with no duplicate skill installed. Ask for observable outputs (e.g., Grilling should ask a round of questions and wait; Interrogate should assess evidence and risks rather than silently edit). Confirm the host's skill activation indication where available. An answer resembling the method is not proof the packaged instructions loaded.

See [manual testing](TESTING.md). These instructions reflect documentation reviewed on 9 December 2026, not live tests across every host.
