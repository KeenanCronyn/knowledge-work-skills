# Installation and updates

These skills use the open [Agent Skills](https://agentskills.io/specification) format: a folder with a `SKILL.md` file and some supporting notes. They contain no scripts, need no API keys and work without editing in any tool that supports the format.

Review any skill before you enable it. Skills are instructions; they do not give an AI tool access to your data or permission to act for you.

## Choose your route

| Your tool | What to do |
|---|---|
| A chat app with a skills page (Claude, ChatGPT) | [Upload a ZIP](#upload-a-zip) |
| A coding agent (Claude Code, Codex, Gemini CLI, GitHub Copilot, Cursor and others) | [Copy a folder](#copy-a-folder) |
| Anything else | [Paste a skill in](#no-skills-feature) |

Pick one or two skills to start. You do not need the whole collection.

## Upload a ZIP

1. Download a skill's ZIP from the [catalogue](../README.md#find-the-right-skill). Do not unzip it.
2. Open your tool's skills page and upload the ZIP:
   - **Claude:** Plugins → Add → Upload plugin. In older versions: Customize → Skills → + → Create skill → Upload a skill. See the [Claude guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
   - **ChatGPT:** Skills, or Plugins → Skills, then Add → Upload from your computer. See the [ChatGPT guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
3. Switch the skill on and ask for it by name in a new chat.

Upload one skill at a time. The collection ZIP, `knowledge-work-skills-individual-zips.zip`, is only for downloading everything at once: extract it, then upload the ZIPs inside. Your plan or workspace administrator may limit uploads.

## Copy a folder

Download or clone this repository, then copy the whole folder for a skill, such as `skills/grilling/`, into your tool's skills folder. Keep the folder name the same as the skill name.

| Tool | One project | All your projects |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/` | `~/.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `.agents/skills/` | `~/.agents/skills/` |
| [Cursor](https://cursor.com/docs/skills) | `.agents/skills/` | `~/.cursor/skills/` |

For another tool, look for "Agent Skills" in its documentation; many use `.agents/skills/`. Start a new session, then ask for the skill by name.

## No skills feature

Open the skill's `SKILL.md`, copy everything below the second `---` line, and paste it into your chat, project instructions or custom assistant. Add your task underneath. If the skill points to a file in `references/` that you need, paste that in too. Small skills such as Bro, Sharpen, Reframe and Grilling work well this way.

## When skills start

Most skills can start on their own when your task matches their description. Arena, Bro, Reframe and Sharpen say "use only when explicitly asked". Tools decide for themselves how closely to follow that, so switch a skill off if it starts when you don't want it.

Each skill also includes `agents/openai.yaml`. This optional file gives OpenAI tools a display name, an icon and the same start rule. Other tools can ignore it, and you don't need to remove it.

## Update

Download the newer ZIP or folder and replace the old one using your tool's own controls. Avoid keeping two versions of a skill with the same name. Do not assume your tool picks up changes from GitHub by itself.

## Check that it works

In a new session, try one prompt that should use the skill and one that should not. See [manual testing](TESTING.md). If your tool shows which skill it is using, check that too: an answer that resembles the method does not prove the skill loaded.

## Build the ZIPs yourself

```bash
python -m pip install -r requirements-dev.txt
python scripts/build.py
```

This creates `dist/release/<name>.zip` for each skill, a collection ZIP and SHA-256 checksums.

Tool names, menus and folder locations were checked against public documentation on 17 December 2026. They can change, and these skills have not been live-tested in every tool listed.
