# Nexx Remote Access

Lets your installer help you remotely through their AI assistant, **only when you allow it**.

- Your installer asks for access with a short reason. Every admin of this home gets a push in the
  Nexx app.
- Tap **Allow for 1 hour** or **Deny**. Nothing happens without that tap.
- During access the installer's assistant has full control of Home Assistant (devices,
  automations, settings, updates, logs). Access ends after 1 hour at the latest, and you can end
  it at any time from the app (**Revoke now**).
- The box dials out to Nexxteq; nothing is opened on your router. What the assistant sees passes
  through Nexxteq's servers (never stored) and goes to the AI service your installer uses, which
  may be outside the EU. Nexxteq keeps a record of every access (who, when, why, which actions,
  never their content) for 2 years.

## Setup (installer, once, on site)

1. Install this add-on and start it.
2. Open **Remote Access** in the sidebar and tap **Show claim code**.
3. Enter the code in the Nexxteq installer portal within 15 minutes.
4. Remove your own admin account or other remote access from this home: this add-on replaces it.
   The HA user that opened the claim code can never answer an access request.

Uninstall the add-on to switch remote access off completely.

## Option

- `control_plane_url`: Nexxteq's server. Leave the default.
