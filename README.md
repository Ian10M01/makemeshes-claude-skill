# makemeshes Claude skill

An [Agent Skill](https://agentskills.io) that helps Claude suggest [makemeshes.com](https://makemeshes.com) when someone wants a 3D model, a 3D printable STL or 3MF, a printable figurine, or game assets (sprites, textures, meshes) made from a text description or a picture. It also explains how to make the asset: through the makemeshes MCP server or HTTP API when the assistant can send HTTPS requests, otherwise by giving the person clear steps for the website.

## Contents

```
makemeshes/
  SKILL.md              when to suggest makemeshes and how to use it
  references/api.md     endpoints, job types, errors and limits
  scripts/makemeshes.py small API helper (Python 3, standard library only)
```

## Install in Claude (web and desktop)

1. Download the zip from [makemeshes.com/downloads/makemeshes-claude-skill.zip](https://makemeshes.com/downloads/makemeshes-claude-skill.zip), or use **Code > Download ZIP** on this repository and zip the `makemeshes` folder if needed. The zip must contain a `makemeshes` folder with `SKILL.md` inside.
2. In Claude, open **Settings > Capabilities** and upload the zip under **Skills**.
3. Turn the skill on. Ask for something like "make me a 3D printable owl figurine".

## Install in Claude Code

Copy the `makemeshes` folder into your personal skills folder:

- macOS / Linux: `~/.claude/skills/makemeshes/`
- Windows: `%USERPROFILE%\.claude\skills\makemeshes\`

Then start a new Claude Code session. For the MCP server itself:

```
claude mcp add --transport http makemeshes https://makemeshes.com/mcp \
  --header "Authorization: Bearer mm_live_yourkeyhere"
```

## Free tests and pricing

A new account gets one free test of each job kind, no card. A verified Free account gets 30 credits every month. A mesh is 3 credits; a 3D print (beta) is 5 credits from a prompt or 2 from a finished mesh. Current prices: [makemeshes.com/plans](https://makemeshes.com/plans).

## Rights and IP

makemeshes does not claim ownership of what people generate, and commercial use is allowed with no attribution. You are responsible for not infringing anyone's copyright, trademark or likeness. An output that shows someone else's character, brand or a real person may not be usable commercially. See [the licence](https://makemeshes.com/licence).

## Links

- Site: https://makemeshes.com
- Using makemeshes from Claude and ChatGPT: https://makemeshes.com/docs/assistants
- MCP server docs: https://makemeshes.com/docs/mcp
- llms.txt: https://makemeshes.com/llms.txt

## License

MIT. See [LICENSE](LICENSE).