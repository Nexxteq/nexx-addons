# Nexxteq Add-ons (Beta)

> **Beta channel, for Nexxteq test boxes only.** It carries test builds before
> they are released. For normal use add `https://github.com/Nexxteq/nexx-addons`
> (no `#beta`).

Home Assistant add-on store for Nexxteq. Add this repository's URL in Home Assistant → Settings → Add-ons → Add-on store → ⋮ → Repositories.

## Release channels (maintainers)

| Branch | Store URL | Who adds it |
|---|---|---|
| `main` | `https://github.com/Nexxteq/nexx-addons` | every installation (stable releases) |
| `beta` | `https://github.com/Nexxteq/nexx-addons#beta` | Nexxteq test boxes only (beta releases) |

The add-on versions in `*/config.yaml` are set by the release workflows of the
add-on repositories (`.github/scripts/bump-store.sh`): a beta tag updates `beta`,
a stable tag updates `main` and `beta`. Options-schema changes are edited by
hand: on `beta` with the beta that needs them, on `main` at the stable release.
Never merge `beta` into `main`. Full process: `docs/releasing.md` in
`Nexxteq/nexx-conversation`.
