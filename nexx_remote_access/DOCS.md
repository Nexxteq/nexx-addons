# Nexx Remote Access

Lets your installer help you remotely through their AI assistant, **only when you allow it**.

- Your installer asks for access with a short reason. Every admin of this home gets a push in the
  Nexx app.
- Tap **Allow for 1 hour** or **Deny**. Nothing happens without that tap.
- During access the installer's assistant has full control of Home Assistant (devices,
  automations, settings, updates, logs). It can also do what a technician on site would: make,
  restore and download backups, read logs, check, restart, update or roll back Home Assistant
  (also when Home Assistant itself is stopped), start, stop, update and configure add-ons (passwords
  in their settings are never shown), and read and change files in the Home Assistant config folder.
  A downloaded backup holds everything in your home. While Home Assistant is stopped you can't
  revoke from the app; access still ends after the hour. Access ends after 1 hour at the latest, and you can end
  it at any time from the app (**Revoke now**).
- When access starts, every admin gets a push. When it ends, Nexx compares the home with how it was
  just before: new, removed or changed users, add-ons (and their settings), integrations, custom
  components, HACS downloads, dashboard resources, automations and scripts. The list is pushed to the
  admins and shown in the Nexx app until the next access. If the add-on was stopped during access,
  the list comes when it starts again. It shows names only, not what changed inside an automation or
  script; it can't see tokens created for other users (a new user does show); a custom component
  copied in by hand shows only after Home Assistant restarts. If the check fails, the push says so.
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

## Permissions

The add-on asks Home Assistant for: access to Home Assistant Core (used by the installer's assistant
during an access, and to list admins and send pushes), the Supervisor "manager" role and the Home
Assistant config folder (both used only during an access, for the backup, log, Home Assistant,
add-on and file tools above). It never manages itself through those tools. Only the access grant
signed by Nexxteq for this home, accepted by one of your admins, opens the connection.

## Option

- `control_plane_url`: Nexxteq's server. Leave the default.
