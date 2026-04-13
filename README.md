# OpenRouter Configuration Tool for Claude Code

Interactive CLI tool to configure Claude Code to use OpenRouter's free models. Simplifies setup of OpenRouter API credentials and model selection for the Claude VSCode extension.

## Features

- **API Key Setup**: Securely configure OpenRouter API authentication
- **Free Model Discovery**: Auto-fetch available free models from OpenRouter API
- **Flexible Model Selection**: Choose same model for all tiers or different models per tier (Haiku/Sonnet/Opus)
- **Cross-Platform**: Works on Linux, macOS, Windows
- **Cross-Editor**: Compatible with all Claude Code editors (VSCode, JetBrains, web)

## Prerequisites

- Python 3.7+
- OpenRouter API key ([get one free](https://openrouter.ai))
- Claude Code installed and configured

## Installation

```bash
git clone https://github.com/yourusername/openrouter-claude-config.git
cd openrouter-claude-config
```

No external dependencies required (uses Python standard library).

## Usage

```bash
python3 set_openrouter_key.py
```

### Interactive Steps

1. **Enter API Key**: Paste your OpenRouter API key
2. **Verify Settings Path**: Confirms where settings will be saved
3. **Model Discovery**: Fetches free models from OpenRouter or uses fallback list
4. **Model Selection Mode**: Choose operation mode:
   - **same**: All model tiers use the same model
   - **different**: Pick specific model for Haiku, Sonnet, and Opus
5. **Model Selection**: Select from numbered list
6. **Confirmation**: Settings saved to Claude configuration directory

### Settings Locations

Settings are auto-detected and saved to:

- Linux/macOS: `~/.claude/settings.json`
- Alternative: `~/.config/claude/settings.json`
- macOS (older): `~/Library/Application Support/Claude/settings.json`

### Configuration Output

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "sk-or-...",
    "ANTHROPIC_BASE_URL": "https://openrouter.ai/api",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "model-id",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "model-id",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "model-id"
  }
}
```

## Free Models

Script fetches current free models from OpenRouter. Known free models include:

- **Gemini 2.0 Flash Exp**: Latest Google vision/reasoning model
- **Llama 3 8B Instruct**: Meta's 8B parameter model
- **Phi 3 Mini 128K**: Microsoft's efficient model (128K context)
- **MythoMax L2 13B**: Gryphe's creative/chat model
- **Openchat 7B**: Community-driven model

Fallback list included for offline operation.

## How It Works

1. **API Key Validation**: Tests key against OpenRouter API
2. **Model Listing**: Fetches and filters for `pricing.prompt === 0 && pricing.completion === 0`
3. **Settings Merge**: Loads existing Claude settings and adds/updates OpenRouter config
4. **Atomic Write**: Saves updated settings as formatted JSON

## Error Handling

- **Missing API Key**: Exits with error message
- **Invalid Settings Path**: Auto-creates directory structure
- **API Failures**: Falls back to known free models list
- **Network Timeouts**: 10-second timeout with graceful fallback

## Troubleshooting

**Settings not detected?**

- Check `~/.claude/settings.json` exists in home directory
- Verify Claude Code is installed

**API key rejected?**

- Verify key is from [openrouter.ai](https://openrouter.ai)
- Check key has active account/credits
- Try fetching models manually: `curl -H "Authorization: Bearer YOUR_KEY" https://openrouter.ai/api/v1/models`

**Models won't load?**

- Check internet connection
- Script will use fallback list automatically
- Verify API key validity

**Changes not appearing in Claude?**

- Restart Claude Code after running script
- Verify settings saved to correct location
- Check `.claude/settings.json` contains env vars

## Requirements

Python standard library only:

- `json` - Settings file parsing
- `os` - Cross-platform path handling
- `sys` - Exit codes
- `urllib` - HTTP requests to OpenRouter API

## License

MIT License - See LICENSE file

## Contributing

Contributions welcome. Submit issues or pull requests on GitHub.

## References

- [OpenRouter Documentation](https://openrouter.ai/docs)
- [Claude Code Settings](https://claude.ai/code)
- [Free Model Offerings](https://openrouter.ai/models)
