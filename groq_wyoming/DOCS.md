# Groq Speech-to-Text (Wyoming)

Runs [wyoming_openai](https://github.com/roryeckel/wyoming_openai) against Groq's
Whisper API, so anything that speaks the Wyoming protocol can use Groq for
speech-to-text. The main use is as the upstream of **Assist Speaker ID**, which
only accepts a Wyoming server.

## Configuration

| Option | Meaning |
|---|---|
| `groq_api_key` | Your Groq API key (console.groq.com → API Keys). |
| `model` | `whisper-large-v3` (most accurate) or `whisper-large-v3-turbo` (cheaper). |
| `language` | Two-letter language code sent to Groq, e.g. `en` or `pt`. |
| `prompt` | Optional vocabulary hint: room and device names the model should expect. |
| `log_level` | Log detail. |

The server listens on port 10300 inside the Home Assistant network only. Point
Assist Speaker ID's **Speech-to-text server** at `tcp://<this app's hostname>:10300`
(the hostname is shown on the app's Info page).
