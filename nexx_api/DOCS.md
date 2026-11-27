# Nexx API

Backend API for the Nexx mobile app (scenes, rooms, favourites, houseplan,
energy). Install from this store; Home Assistant pulls a prebuilt image, so
there is no on-device build.

## Configuration

Set these in the add-on's **Configuration** tab:

- `firebase_service_account` — to enable push notifications, paste your Firebase
  Admin SDK service-account JSON here as a **single line (minified)**. Home
  Assistant's field is single-line, so a pretty-printed multi-line paste will be
  mangled and push will stay disabled. Minify it first, e.g.
  `jq -c . service-account.json`. Leave blank to run without push.
- `entity_whitelist`, `energy_*`, `name`, `address` — see the mobile app setup.

## Updates

Enable **Auto update** on the add-on page for hands-off updates, or update
manually when Home Assistant shows "Update available".
