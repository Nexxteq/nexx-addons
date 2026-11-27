# Nexx Conversation

The AI conversation engine for Nexx — text chat (HTTP) and real-time voice
(LiveKit). Install from this store; Home Assistant pulls a prebuilt, obfuscated
image, so there is no on-device build.

## Bring your own keys

Set these in the add-on's **Configuration** tab:

- `OPENAI_API_KEY` — **required** (the LLM).
- Voice (optional): `LIVEKIT_URL` / `LIVEKIT_API_KEY` / `LIVEKIT_API_SECRET`,
  `DEEPGRAM_API_KEY`, and a `TTS_PROVIDER` (`deepgram`/`openai`/`elevenlabs`/`polly`).
- `JEV_API_KEY` (optional) — enables the native-intent router and the
  automation/scene/timer verifier. Without it, those features fall back to the
  plain LLM.
- `NEXX_API_URL` — points at the Nexx API add-on. The default
  (`http://eba3886d-nexx-api:3000`) is correct when the Nexx API is installed
  from this same store. If you run the API elsewhere, set the hostname shown on
  the Nexx API add-on's info page.

## Updates

Enable **Auto update** on the add-on page for hands-off updates, or update
manually when Home Assistant shows "Update available".
