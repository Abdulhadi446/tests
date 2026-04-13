#!/usr/bin/env python3
import json
import os
import sys
import urllib.request
import urllib.error

def get_settings_file_path():
    """Get the path to the Claude settings file."""
    home_dir = os.path.expanduser("~")
    possible_paths = [
        os.path.join(home_dir, ".claude", "settings.json"),
        os.path.join(home_dir, ".config", "claude", "settings.json"),
        os.path.join(home_dir, "Library", "Application Support", "Claude", "settings.json"),
    ]

    for path in possible_paths:
        if os.path.exists(path):
            return path

    return os.path.join(home_dir, ".claude", "settings.json")

def fetch_free_models(api_key):
    """Fetch free models from OpenRouter API."""
    url = "https://openrouter.ai/api/v1/models"
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {api_key}")
    req.add_header("HTTP-Referer", "https://claude.ai")
    req.add_header("X-Title", "Claude Code OpenRouter Config")

    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.load(response)
            models = data.get('data', [])
            free_models = []
            for model in models:
                pricing = model.get('pricing', {})
                prompt_cost = pricing.get('prompt', '0')
                completion_cost = pricing.get('completion', '0')
                if float(prompt_cost) == 0 and float(completion_cost) == 0:
                    free_models.append({
                        'id': model.get('id'),
                        'name': model.get('name', model.get('id')),
                        'description': model.get('description', '')
                    })
            return free_models
    except Exception as e:
        print(f"Warning: Could not fetch models from OpenRouter: {e}")
        return None

def main():
    print("OpenRouter API Key Setup for Claude Code")
    print("=" * 40)

    api_key = input("Enter your OpenRouter API key: ").strip()
    if not api_key:
        print("Error: API key cannot be empty.")
        sys.exit(1)

    settings_path = get_settings_file_path()
    print(f"\nSettings file: {settings_path}")

    settings_dir = os.path.dirname(settings_path)
    if not os.path.exists(settings_dir):
        try:
            os.makedirs(settings_dir)
            print(f"Created directory: {settings_dir}")
        except Exception as e:
            print(f"Error creating directory: {e}")
            sys.exit(1)

    settings = {}
    if os.path.exists(settings_path):
        try:
            with open(settings_path, 'r') as f:
                settings = json.load(f)
            print("Loaded existing settings.")
        except json.JSONDecodeError as e:
            print(f"Error reading existing settings: {e}")
            print("Creating new settings file.")
        except Exception as e:
            print(f"Error reading settings file: {e}")
            sys.exit(1)

    if "env" not in settings:
        settings["env"] = {}

    settings["env"]["ANTHROPIC_AUTH_TOKEN"] = api_key
    settings["env"]["ANTHROPIC_BASE_URL"] = "https://openrouter.ai/api"

    print("\nFetching free models from OpenRouter...")
    free_models = fetch_free_models(api_key)

    if free_models is None or len(free_models) == 0:
        print("Using fallback list of known free models.")
        free_models = [
            {'id': 'openrouter/free', 'name': 'OpenRouter Free (default)', 'description': 'Router to free models'},
            {'id': 'google/gemini-2.0-flash-exp:free', 'name': 'Gemini 2.0 Flash Exp (free)', 'description': 'Google'},
            {'id': 'meta-llama/llama-3-8b-instruct:free', 'name': 'Llama 3 8B Instruct (free)', 'description': 'Meta'},
            {'id': 'microsoft/phi-3-mini-128k-instruct:free', 'name': 'Phi 3 Mini 128K Instruct (free)', 'description': 'Microsoft'},
            {'id': 'gryphe/mythomax-l2-13b:free', 'name': 'MythoMax L2 13B (free)', 'description': 'Gryphe'},
            {'id': 'nousresearch/hermes-3-llama-3-8b:free', 'name': 'Hermes 3 Llama 3 8B (free)', 'description': 'Nous Research'},
            {'id': 'openchat/openchat-7b:free', 'name': 'OpenChat 7B (free)', 'description': 'OpenChat'},
            {'id': 'openbmb/minicpm-v:free', 'name': 'MiniCPM-V (free)', 'description': 'OpenBMB'},
        ]

    print("\nAvailable free models:")
    for i, model in enumerate(free_models, 1):
        print(f"{i}. {model['id']}")

    print("\nDo you want all models set to the same model (same) or each different (different)?")
    mode = input("Answer (same/different): ").strip().lower()

    if mode == 'same':
        while True:
            try:
                choice = input(f"\nSelect model for all (1-{len(free_models)}): ").strip()
                choice_num = int(choice)
                if 1 <= choice_num <= len(free_models):
                    selected_model = free_models[choice_num - 1]['id']
                    break
                else:
                    print(f"Enter 1-{len(free_models)}")
            except ValueError:
                print("Number only")
    elif mode == 'different':
        selected_models = {}
        for model_type in ['haiku', 'sonnet', 'opus']:
            while True:
                try:
                    choice = input(f"\nSelect {model_type.capitalize()} model (1-{len(free_models)}): ").strip()
                    choice_num = int(choice)
                    if 1 <= choice_num <= len(free_models):
                        selected_models[model_type] = free_models[choice_num - 1]['id']
                        break
                    else:
                        print(f"Enter 1-{len(free_models)}")
                except ValueError:
                    print("Number only")
    else:
        print("Invalid choice")
        exit(1)

    if mode == 'same':
        settings["env"]["ANTHROPIC_DEFAULT_HAIKU_MODEL"] = selected_model
        settings["env"]["ANTHROPIC_DEFAULT_OPUS_MODEL"] = selected_model
        settings["env"]["ANTHROPIC_DEFAULT_SONNET_MODEL"] = selected_model
    else:
        settings["env"]["ANTHROPIC_DEFAULT_HAIKU_MODEL"] = selected_models['haiku']
        settings["env"]["ANTHROPIC_DEFAULT_OPUS_MODEL"] = selected_models['opus']
        settings["env"]["ANTHROPIC_DEFAULT_SONNET_MODEL"] = selected_models['sonnet']

    try:
        with open(settings_path, 'w') as f:
            json.dump(settings, f, indent=2)
        print(f"\nSuccessfully updated settings file: {settings_path}")
        if mode == 'same':
            print(f"\nAll models set to: {selected_model}")
        else:
            print(f"\nModels set as:")
            print(f"  Haiku: {selected_models['haiku']}")
            print(f"  Sonnet: {selected_models['sonnet']}")
            print(f"  Opus: {selected_models['opus']}")
    except Exception as e:
        print(f"Error writing settings file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
