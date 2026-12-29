# Nexx Bug Reporter

Sends error reports of the Nexx add-ons and the Nexx integration to Nexxteq, so we see bugs without
asking you for logs.

## What is read
Every 5 minutes, the new lines of:
- the logs of the **Nexx API** and **Nexx Conversation** add-ons;
- the **Home Assistant log** (it holds the log of every integration; only error records of the Nexx
  integration, or errors whose trace runs through the Nexx integration's code, are used). This
  includes failed calls the **Nexx app** reported to the integration (which call, its HTTP status, the
  error type and the app version; never what was sent or said).

Reading other add-ons' logs needs the Supervisor "manager" permission. The add-on uses it only to
read those logs and the add-on list. Logs written before the add-on was installed are not sent.

## What is sent
For each kind of error, once per 5 minutes with a count: the Nexx component and its version, the
Home Assistant version, the error type, the place in **our** code (file, line, function), and our
error text. Before it leaves your home the text is filtered word by word: only common English words
used in our own code, version numbers and short numbers are kept; everything else is replaced by
`<redacted>`. So names of people, and of rooms, devices and scenes, are removed unless they are
plain English words (a scene called "good night" stays), and so is anything quoted, words with
accents, e-mails, IP and web addresses, tokens, passwords and long numbers. Health, religion and
family words are always removed. Errors of other integrations are sent without any text. Your home
is identified only by a random id.

## Turning it off
Set **enabled** to off in this add-on's Configuration tab and restart it, or uninstall the add-on.

## Options
- `enabled` (default on): send reports.
- `relay_url`: the Nexxteq service that receives them. Leave as is.
