"""Start wyoming_openai against Groq, configured from the app options."""

import json
import os
import sys

OPTIONS_PATH = "/data/options.json"
GROQ_URL = "https://api.groq.com/openai/v1"


def main() -> None:
    with open(OPTIONS_PATH, encoding="utf-8") as f:
        options = json.load(f)

    api_key = (options.get("groq_api_key") or "").strip()
    if not api_key:
        print("groq_api_key is empty: set it in the app configuration", file=sys.stderr)
        sys.exit(1)

    env = dict(os.environ)
    env.update(
        {
            "WYOMING_URI": "tcp://0.0.0.0:10300",
            "WYOMING_LOG_LEVEL": options.get("log_level", "INFO"),
            "WYOMING_LANGUAGES": options.get("language", "en"),
            "STT_OPENAI_URL": GROQ_URL,
            "STT_OPENAI_KEY": api_key,
            "STT_BACKEND": "OPENAI",
            "STT_MODELS": options.get("model", "whisper-large-v3"),
        }
    )
    prompt = (options.get("prompt") or "").strip()
    if prompt:
        env["STT_PROMPT"] = prompt
    else:
        env.pop("STT_PROMPT", None)

    os.execvpe(sys.executable, [sys.executable, "-m", "wyoming_openai"], env)


if __name__ == "__main__":
    main()
