import os
import sys
from pathlib import Path

def ensure_directories():
    for folder in ["input", "output", "cache", "logs", "prompts"]:
        os.makedirs(folder, exist_ok=True)

def validate_config_file(config_path="settings.yaml"):
    if not Path(config_path).exists():
        print(f"❌ Config file not found: {config_path}")
        sys.exit(1)
    else:
        print(f"✅ Using config: {config_path}")
