# Examples

This folder contains longer usage examples in case you want ready-to-run API references even when `/docs` and `/redoc` are disabled.

## Files

- [http.md](http.md): `curl` examples for data routes, localization, OAuth, user, and admin flows.
- [python.md](python.md): `aiohttp` examples for the same route groups.

## Base URL

Examples use:

```text
http://127.0.0.1
```

If your API is running on another host or port, replace that base URL accordingly. For a custom port, use a base URL such as `http://127.0.0.1:8000`.

## Localization

- Default language: `en`
- Included localized language code: `zh-Hans` (Simplified Chinese)

Example:

```text
/pals/?name=棉悠悠&lang=zh-Hans
```

## Golden Chikipi and boss drops

Use the name for the selected language: `Golden Chikipi` or `黄金皮皮鸡` on `/pals/`,
and `Boss Golden Chikipi` or `首领黄金皮皮鸡` on `/bosspals/`. The `drop` filter
also uses localized item names. See [curl](http.md#golden-chikipi-and-boss-drops)
and [Python](python.md#golden-chikipi-and-boss-drops).

## Finding resources

Start with the [curl](http.md#finding-resources) or [Python](python.md#finding-resources) example. Category lists return full keys such as `resource_chromite`. For autocomplete, choose the result you need:

| Category | Example result |
| --- | --- |
| `maplocationcategory` | `resource_chromite` |
| `resourcecategory` | `chromite` |
| `resourcelocation` | `Chromite` |

Location lookups and these three autocomplete categories use the bundled names and keys, regardless of `lang`.

## Notes

> [!IMPORTANT]
> If `COMPOSE_PROFILES=USE_OAUTH2`, data routes require `Authorization: Bearer ACCESS-TOKEN`.

- OAuth, user, and admin examples apply only when `COMPOSE_PROFILES=USE_OAUTH2`.
- Both location lookups accept `map=world` or `map=tree`. Omit `map` to search both.
- `/oauth2/validate` is a special case and expects `Authorization: OAuth ACCESS-TOKEN`.
- Use `/pals/?dexkey=-1` to list the 11 Terraria creatures available as breeding parents.
- For `/breeding/`, use `egg` for offspring (the `name` alias is deprecated). Supply either parent alone or both in any order. See [HTTP](http.md#breeding-by-parents) and [Python](python.md#breeding-by-parents).
- `skill` autocomplete supports localized Pal skill names when a supported `lang` value is supplied.
- `npc` autocomplete is available again in the current shipped query behavior.
- `/passive/` accepts `lang`, but passive skill lookups currently return the default English passive skill data.
