# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/). The package version is the git tag:
tagging `vX.Y.Z` publishes `X.Y.Z` to PyPI and creates the GitHub release.

## [0.4.0] — 2026-12-04

### Changed
- **Breaking:** two tools are folded into their neighbours, so a model has one
  obvious tool per question instead of two overlapping ones.
  `toyota_get_odometer` is gone: the odometer is a field of `toyota_get_energy`,
  read from the same telemetry. `toyota_get_last_trip` is gone: call
  `toyota_get_trips` with `limit=1`; when the window holds no trip, the most
  recent one of the last 90 days comes back in `last_trip_before_window`.

## [0.3.5] — 2026-09-18

### Fixed
- pytoyoda 5.2.0 reads Toyota's vehicle list as empty — the response parses to
  no payload at all — so a perfectly healthy account looked like an account
  with no car. The floor moves to 5.2.1, which parses it, and the lock file
  follows: a `uv sync --locked` was still pulling the version that cannot read
  the answer.
- `doctor` blamed the account for an empty vehicle list without checking
  whether Toyota had actually returned one. It now counts the cars in the raw
  response first and says which of the two it is: an account with no vehicle,
  or a pytoyoda that cannot read the response. The wrong one sends the owner
  into the MyToyota app looking for a problem that is not there.

## [0.3.4] — 2026-08-30

### Changed
- The sign-in page and the README now show the Toyota emblem instead of a
  generic car outline: an unbranded mark on a page asking for MyToyota
  credentials reads as a phishing form. The emblem is used nominatively and
  both surfaces carry the notice that licenses it — the mark is the exclusive
  property of Toyota Motor Corporation, it identifies the service this tool
  connects to, and this project is independent and unendorsed.

## [0.3.3] — 2026-08-29

### Added
- The sign-in page states plainly that the address and password are sent to
  Toyota and never written down, and carries the trademark notice: Toyota,
  Lexus and their marks belong to Toyota Motor Corporation, and this project is
  independent and unaffiliated. The page follows the visitor's light or dark
  theme, fits a phone, and asks search engines not to index it.

## [0.3.2] — 2026-08-29

### Fixed
- An unknown MyToyota address made the sign-in page answer 500 instead of
  saying so: pytoyoda raises that one outside its login-error hierarchy.

## [0.3.1] — 2026-08-29

### Fixed
- The sign-in asks for the MyToyota credentials instead of sending the owner
  through Toyota's web login: that login ends on a mobile deep link a browser
  cannot follow — a phone opens the MyToyota app instead of showing the address
  to copy — which left the connection hanging. The credentials are posted to
  Toyota and never written down.
- A wrong password could be accepted whenever that account had already signed in
  in the same process: pytoyoda caches tokens per username on the class, and the
  sign-in reused one instead of authenticating.

## [0.3.0] — 2026-08-29

### Added
- Connecting a remote server **is** the Toyota sign-in: the OAuth consent page
  sends the owner to Toyota's own page and then lets them pick a vehicle, so a
  fresh deployment needs no configuration, no pre-existing session and no
  shared secret. Signing in to the account is the proof of ownership.
- The same setup from a conversation, for stdio clients: `toyota_sign_in`,
  `toyota_complete_sign_in`, `toyota_list_vehicles`, `toyota_select_vehicle`.
  The chosen vehicle is remembered across restarts.

### Removed
- `--access-code`: the Toyota sign-in replaces it.

## [0.2.1] — 2026-08-29

### Fixed
- The saved session falls back to a file (mode 600) when the machine has no
  credential store, so the server can run in a container or on a headless
  host; `TOYOTA_SESSION_FILE` chooses where. A `Dockerfile` ships with the
  project.

## [0.2.0] — 2026-08-29

### Added
- `toyota-mcp login` / `logout`: sign in through the browser on Toyota's own
  page and keep only a refresh token in the operating system's credential
  store, so the account password is never held by this program nor written to
  an MCP host's configuration file. `TOYOTA_USERNAME` / `TOYOTA_PASSWORD`
  become an optional headless fallback.
- Remote access: `--http URL` serves streamable HTTP behind an OAuth 2.1
  authorization server (dynamic client registration, PKCE, owner consent by
  access code, grants persisted), so MCP clients connect with their usual
  "Connect" button instead of a local process.

## [0.1.0] — 2026-08-29

### Added
- Read tools: vehicle info, status (doors, windows, locks, lights, rear-seat
  reminder), energy, odometer, location (address and named place), last trip,
  trips, trip summary (rolling window or calendar period), health (warning
  lights, oil indicators, notifications, service history), climate, charging
  (plug-in hybrids and EVs), fuel stations (France), refresh.
- Remote commands (`--read-only` leaves them out): lock/unlock doors,
  lock/unlock trunk, find car (hazard lights), sound horn, close windows,
  start/stop remote climate, charge now, wake the vehicle — every command
  previews with `confirm=false`, checks Toyota's acknowledgement and verifies the
  car-reported outcome.
- `--addresses osm|fr` (worldwide or French addresses, French fuel prices),
  `--places` named places, the `vehicle_briefing` prompt.
- `toyota-mcp doctor` (credentials, vehicles, tool availability) and
  `toyota-mcp probe` (raw command strings against the backend).
