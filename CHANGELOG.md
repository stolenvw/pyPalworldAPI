# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Historical entries before changelog adoption were backfilled from git commit history
and may be less complete than newer releases.

## [Unreleased]

## [0.3.3] - 2026-12-22

> **Upgrading?** [Refresh the game database](README.md#fastest-start) to apply these fixes. Rebuilding the API alone does not update an existing database.

### Fixed

- Corrected boss drops, quantities and rates in English and Simplified Chinese. Boss lookups and `drop` filters now use the boss's own default loot when available, excluding zero-rate slots and level- or area-specific rewards.
- Golden Chikipi and Boss Golden Chikipi now have distinct names in both languages. Their Lucky Chikipi skill describes Golden Egg production, and the boss drops a Golden Egg and 1–2 Ancient Civilization Parts.

## [0.3.2] - 2026-12-19

> **Upgrading?** [Refresh the game database](README.md#fastest-start) to use the new data. Rebuilding the API alone does not update an existing database.

### Added

- Added 11 unnumbered Terraria creatures to `/pals/?dexkey=-1`, including Eye of Cthulhu and Demon Eye. They appear as breeding parents, not offspring.

### Changed

- The game database now includes 301 Pal records, 325 boss records and 44,851 breeding results for Palworld `1.1.0.106683`.

### Fixed

- Restored 17 missing Paldeck entries, including Sekhmet, and 16 boss records in English and Simplified Chinese. Restored drops for Bellanoir and Bellanoir Libero.
- Restored the Pal Surgery Table building, Hyper Glider and Flamethrower technologies and recipes, the Flamethrower item, and two named NPC variants.
- Corrected breeding results so Chikipi and Teafant produce Chikipi. Swapping parents still returns the same offspring without duplicate entries.

## [0.3.1] - 2026-12-19

### Changed

- Updated the locked development dependencies `certifi`, `multidict`, `soupsieve`, and `urllib3` to address nine Dependabot alerts.

### Fixed

- Restored 65 building icons referenced by the v0.3.0 database and corrected the Git ignore rules that excluded them. Update the API files or rebuild the container to serve the icons. No database reload is needed for upgrades from v0.3.0.

## [0.3.0] - 2026-12-19

### Added

- Find resource nodes by resource and map with `/resource-locations/`. Discover available categories with `/map-location-categories/` and `/resource-locations/categories/`.
- Autocomplete map category keys, short resource keys, and resource names with `maplocationcategory`, `resourcecategory`, and `resourcelocation`.
- Added resource, fishing, egg, and loot locations to the SQL snapshot, bringing coverage to 34,640 locations across 39 categories.

### Changed

- The MySQL snapshot now ships as `mysqldb/PalAPI.sql.gz`. Docker Compose imports it automatically on first initialization. For manual imports, decompress it first or pipe it into MySQL.
- Refreshed the English and Simplified Chinese data, icons, and Pal maps for Palworld `v1.1.0.106683`.
- Moved location overlays from `/public/images/maps/` to `/public/images/map_locations/` and `/public/images/resource_maps/`. Use each location's `MapImage` path instead of constructing a URL.
- Updated the FastAPI and SQLAlchemy stacks and development tools. Install from `uv.lock` with `uv sync` instead of `requirements.txt`.

### Fixed

- Widened `AIResponse` to 50 characters in `pals` and `bosspals` so longer game values import without truncation.
- Removed duplicate resource placements from the bundled location data.

## [0.2.0] - 2026-07-20

### Added

- Added `/map-locations/` for bundled world and tree map location lookups, with `category` and `map` filters.
- Added `maplocations` support to `/all/{category}`.
- Added the shipped `maplocations` SQL table plus bundled map-location overlay images and icon assets.
- Added checked-in Python project metadata and lockfiles for `uv`-managed installs.

### Changed

- Updated Docker and local-run setup to install locked dependencies with `uv` and run the packaged app as `pyPalworldAPI.mainapi:app`.
- Updated Compose health checks so the API waits for healthy MySQL services instead of only started containers.
- Updated FastAPI/OpenAPI version metadata to read from the project version in `pyproject.toml`.
- Refreshed bundled Pal map images alongside the new map-location asset set.

### Deprecated

- The legacy `/breeding/?name=...` query parameter alias is deprecated and will be removed in a future version. Use `egg`, or use `p1` and `p2` for parent-pair lookups.

## [0.1.2] - 2026-07-18

### Fixed

- Corrected the localized skill autocomplete query to build the MySQL `JSON_TABLE` expression safely, fixing requests that could fail when querying `/autocomplete/skill/`.

## [0.1.1] - 2026-07-18

### Fixed

- Restored `autocomplete/npc` results in the shipped query behavior.
- Flattened autocomplete scalar query results before pagination validation so autocomplete responses serialize correctly as `AutoCompletePage[str]`.
- Updated the API description metadata to report parsed game data `v1.0.1.100619`.

## [0.1.0] - 2026-07-18

### Added

- Localized `lang` support for item, crafting, gear, food effect, tech tree, build object, NPC, elixir, breeding, `/all/{category}`, and autocomplete lookups backed by shipped `*I18n` tables.
- `skill` autocomplete sourced from Pal skill JSON, including localized skill-name autocomplete when a supported `lang` value is used.
- New shipped localization tables, unique constraints, and language/name indexes in the SQL schema for translated data lookups.
- New bundled route examples in `examples/README.md`, `examples/http.md`, and `examples/python.md`.

### Changed

- Refreshed the bundled Palworld SQL snapshot and image assets through game data `v1.0.1.100619`.
- Switched breeding lookups to resolve from Pal IDs and localized names instead of relying on name-only breeding rows.
- Added non-response source fields such as `DevName` and `SourceKey` to internal models to support more stable data joins while keeping them excluded from API output.
- Updated Python and API dependency pins, including FastAPI, SQLModel, SQLAlchemy, Pydantic, and Uvicorn.
- Reworked the README to keep GitHub-facing setup and route guidance concise while moving longer request examples into `examples/`.
- Breaking behavior change: clients that previously loaded Simplified Chinese data without a language parameter must now send `lang=zh-Hans`. Requests without `lang` now use the default English dataset.

### Fixed

- `/all/breeding` pagination now resolves breeding output to the API response model before page validation.
- Docs now call out shipped localization behavior, the `/passive/` localization limitation

## [0.0.9] - 2026-07-12

### Added

- `Aura.Image` in pal and boss pal API responses and response examples.
- New pal records in the bundled SQL dump, including Eidrolon, Eidrolon Ignis, Dandilord, Astralym, Renjishi, and Aegidron.
- New bundled partner-skill and pal icon assets required by the refreshed game data.

### Changed

- Refreshed the bundled Palworld SQL snapshot with updated pal, boss, and tech-tree data.
- Replaced several missing or outdated bundled pal and boss images in the shipped data payload.

### Fixed

- `/pals/` and `/bosspals/` OpenAPI examples now show the `Aura.Image` field.
- Cleaned the shipped `Fire Arrow` tech-tree description text in the SQL dump.

## [0.0.8] - 2026-07-10

### Added

- Game data updated through `v1.0.0.100427`.
- `bLegalInGame` field to `Items`.
- `CraftExpRate` field to `Crafting`.
- `BuildExpRate` field to `BuildObjects`.
- `IgnoreStun` and `IgnoreCombi` fields to `NPC`.
- `IgnoreStun`, `IgnoreCombi`, and `FirstDefeatRewardItemID` fields to `Pals`.
- `IgnoreStun`, `IgnoreCombi`, and `FirstDefeatRewardItemID` fields to `BossPals`.

### Changed

- Expanded SQL text storage for long description fields across multiple models.
- Increased `WikiImage` length for `Pals` and `BossPals`.
- Increased `AIResponse` length for `NPC`.
- Refreshed bundled game assets, including NPC icons and other in-game images.

## [0.0.7] - 2024-11-30

### Added

- Game data from v0.3.11

## [0.0.6] - 2024-11-30

### Added

- Game data from v0.3.6
- Get autocomplete to help with discord bots slash command autocomplete
    ```http
    GET /autocomplete/{category}/?name=
    ```
- Container for user database, that uses a different storage volume (`db-user-data`).  This allows you to delete the `db-data` volume when doing updates to get the new api data without losing all the user accounts. *_Only made if `COMPOSE_PROFILES` is set to `USE_OAUTH2`._
- Environment variables for OAuth
    - `MYSQL_USER_DATABASE` Database to store user accounts.
    - `SQL_USER_HOST` MySQL host for user accounts.
    - `COMPOSE_PROFILES` To use OAuth set to `USE_OAUTH2` else leave blank.
    - `SECRET_KEY` Used for making tokens.
    - `ACCESS_TOKEN_EXPIRE_MINUTES` How many minutes should a access token be valid for.
    - `REFRESH_TOKEN_EXPIRE_DAYS` How many days should a refresh token be valid for. When refreshing an access token a new refresh token will be issued if its getting close to expiring.
    - `ADMIN_NAME` Name of admin account that will be auto made if users table does not already exist, will be made with a default password of `pyPalworldAPI`
- API endpoints for OAuth
    - `/oauth2/login/` Used to login and get an access and refresh token. *_Logging in again will make all current access/refresh tokens invalid._
    - `/oauth2/refresh/` Used to get new access token after current one expired, will also give new refresh token if its close to expiring.
    - `/oauth2/validate` Used to check if access token is still valid.
    - `/user/changepassword/` Allows users with `APIUser:ChangePassword` scope to change there password. *_Will make all current access/refresh tokens invalid._
    - `/user/me/` Allows users with `APIUser:Read` scope to get username and scopes associated with the access token there using.
    - `/admin/adduser/` Allows user with `APIAdmin:Write` scope to add new users.
    - `/admin/chpass/` Allows user with `APIAdmin:Write` scope to change other users passwords. *_Will make all there current access/refresh tokens invalid._
    - `/admin/deleteuser/` Allows user with `APIAdmin:Write` scope to delete a user.
    - `/admin/users/` Allows user with `APIAdmin:Write` scope to list all users in the database.
    - `/admin/userdisable/` Allows user with `APIAdmin:Write` scope to disable a users account.
    - `/admin/chscope/` Allows user with `APIAdmin:Write` scope to change a users scopes.
- OAuth scopes
    - `APIAdmin:Write` Needed to use `/admin/*` endpoints.
    - `APIUser:Read` Needed to get info from API.
    - `APIUser:ChangePassword` Needed to use `/user/changepassword/` endpoint.
- `Curl` and `Python` request samples to the `/redoc` URL.

### Changed

- api folder name to pyPalworldAPI (Posable breaking change for people not using docker.)
- bcrypt to version 4.2.0
- fastapi to version 0.111.1
- fastapi-pagination to version 0.12.26
- pydantic to version 2.8.2
- SQLAlchemy to version 2.0.31
- sqlmodel to version 0.0.21
- uvicorn to version 0.30.4
- Most of the error returns to be format shown below, (Validation Error is still the same.)
    ```json
    {
        "status": 0,
        "message": "string"
    }
    ```

## [0.0.5] - 2024-6-27

### Changed

- "Boss" Pals HP, EnemyReceiveDamageRate, EnemyInflictDamageRate to new values from v0.2.4.0

## [0.0.4] - 2024-5-14

### Added

- Game data from v0.2.2.0

### Changed

- ITEM_NAME_PalSummon name from "Bellanoir's Slab" to "Summoning Altar"

## [0.0.3] - 2024-4-14

### Added

- Game data from v0.2.0.6
- Items passive skills
- Pal stats:
    - EnemyMaxHPRate
    - EnemyReceiveDamageRate
    - EnemyInflictDamageRate
- Pals IsRaidBoss
- BossPals IsRaidBoss
- FoodEffects Interaval
- SickPal RecoveryProbabilityPercentageInPalBox
- NPC IsRaidBoss
- Elixir
- New Breeding data (have checked some of them, if you find ones that are wrong let me know)

### Changed

- Some images to new version from v0.2.0.6

## [0.0.2] - 2024-3-13

### Added

- Get paginate return of full category
    ```http
    GET /all/{category}
    ```
- NPC information.

### Changed

- fastapi to version 0.110.0
- fastapi-pagination to version 0.12.19
- pydantic to version 2.6.3
- SQLAlchemy to version 2.0.28
- uvicorn to version 0.28.0
- get pals to take multiple params to filter results more
- get bosspals to take multiple params to filter results more

### Fixed

- Docs successful response example value, to show example instead of just "string"
