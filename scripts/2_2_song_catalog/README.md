# Script 2.2 — Song Catalog & Genre Resolution

> **Status:** prototype documentation (temporarily kept in `scripts/2_2_song_catalog/README.md`).
> **Last updated:** 2026-12-21
> **Python:** 3.7+ (standard library only; no third-party dependencies)
> **Author:** Alfonso Droguett — <adroguett.consultor@gmail.com>
> **Repository:** <https://github.com/adroguetth/youtube-music-charts-intelligence>

---

## Table of Contents

1. [Overview](#1-overview)
2. [Current Snapshot](#2-current-snapshot)
3. [Repository Layout](#3-repository-layout)
4. [Quick Start — Commands](#4-quick-start--commands)
5. [Shared Taxonomy](#5-shared-taxonomy)
6. [Macro-Genres and Scenes](#6-macro-genres-and-scenes)
7. [Resolution Algorithm in Detail](#7-resolution-algorithm-in-detail)
8. [Public API Reference](#8-public-api-reference)
9. [Worked Examples](#9-worked-examples)
10. [Script 2.2 Pipeline Integration](#10-script-22-pipeline-integration)
11. [Development Guide](#11-development-guide)
12. [Validation & Quality Checks](#12-validation--quality-checks)
13. [Known Limitations](#13-known-limitations)
14. [Full Macro-Genre Catalog](#14-full-macro-genre-catalog)

---

## 1. Overview

Script 2.2 builds the canonical **song catalog** from the weekly YouTube Charts
databases produced by Script 1, enriched with the artist metadata database
(country, detailed genre, macro-genre, source) produced by Script 2.1.

The `genres` subpackage implements the **genre resolution subsystem**:

- It merges the complete shared taxonomy (`scripts/genres/global` and
  `scripts/genres/regional`) into one mapping table.
- It resolves an arbitrary number of raw genre labels — one per artist or
  collaborator — into:
  - `genre` (canonical detailed genre, or `Multi-genre`),
  - `macro_genre` (always derived from `genre`, or `Multi-genre`),
  - `genre_scene` (display scene, or `Multi-scene`),
  - plus the normalized labels used as evidence (known labels canonicalized,
    unknown labels reported as `UNKNOWN:<raw>`).
- It enforces a deterministic cascade:
  1. **canonical majority** (>50% of votes),
  2. **weighted detailed-genre leader** (role- and source-weighted votes),
  3. **leading-macro representative** (first voted genre in the winning macro),
  4. **`Multi-genre`** fallback.
- It keeps `macro_genre` derived — the macro is never voted directly.
- It validates the taxonomy, scene tables and sentinels with
  `validate_taxonomy()`.
- It ships a diagnostic report (`genres.report`) that validates the taxonomy
  and returns `0` when consistent, otherwise `1`.
- Resolution logic is packaged under `resolver/`, ETL under `migration/`,
  persistence under `storage/`, and artist utilities under `utils/`, with
  compatibility facades for the former single-file modules.

Script 2.1 is **not modified**; Script 2.2 consumes its artist database as an
external input.

### Design Principles

| Principle | Implementation |
|---|---|
| Single taxonomy source | Shared dictionaries under `scripts/genres/`; never duplicate labels in the resolver. |
| Deterministic output | Same input + same sources → same `(genre, macro_genre, genre_scene, normalized)`. |
| No invented labels | Every resolved genre must be a canonical label (or `Multi-genre`); macro fallback only returns a label that actually voted. |
| Macro derived, never voted | `macro_genre = GENRE_TO_MACRO[genre]`; macro votes are only used to pick a representative when no detailed leader exists. |
| Pure data + pure functions | Leaf taxonomy modules are static dictionaries; resolver/normalization/voting are pure functions. Only `config.py` performs path creation/logging side effects. |
| Order sensitivity documented | Macro-representative fallback is order-sensitive; canonical majority is order-insensitive. |
| Unknown-safe | Unknown labels become `UNKNOWN:<raw>` and are excluded from evidence; they never count in majority or weighted votes. |

---

## 2. Current Snapshot

| Metric | Value |
|---|---:|
| Variant entries in `GENRE_MAPPINGS` | **4,814** |
| Canonical genres in `GENRE_TO_MACRO` | **2,427** |
| Macro-genres in `MACRO_GENRES` | **121** (15 global + 106 regional) |
| Regions in `MACRO_REGIONS` / `REGION_TO_SCENE` | **11** (+ `Global`) |
| Unique scene labels | **18** (7 global-scene labels + 11 regional-scene labels) |
| Resolution version written to catalog rows | **`v11`** |

Current taxonomy report output:

```text
GENRE RESOLUTION TAXONOMY REPORT
taxonomy: 4814 variants | 2427 canonical genres | 121 macros
regions : 106 regional macros + 15 global macros | 11 region scenes + 15 global scenes
display : 18 unique scene labels
voting  : main x1.5, collaborator x0.5; sources: musicbrainz x1.5, wikidata x1.3, infobox x1.2
version : v11

TAXONOMY OK: labels, macros, scenes and regions agree
RESULT: taxonomy valid
```

---

## 3. Repository Layout

### 3.1 Script 2.2 top level

```text
scripts/2_2_song_catalog/
├── README.md                 # This document (temporary location)
├── __init__.py               # Package metadata and public API
├── __main__.py               # `python3 -m scripts.2_2_song_catalog` CLI entry point
├── config.py                 # Paths, regex, shared logger
├── catalog_summary.py        # Prints catalog statistics after migration
├── migrate.py                # Compatibility facade for `migration/`
├── resolver.py               # Compatibility facade for `resolver/`
├── migration/
│   ├── __init__.py           # Exports `migrate_data`
│   ├── orchestrator.py       # Coordinates phases 1-9
│   ├── source.py             # Week identifier and latest source DB
│   ├── chart_tables.py       # Chart table discovery and pair extraction
│   ├── connections.py        # Open/close SQLite connections and cleanup
│   └── phases/
│       ├── __init__.py
│       ├── repair.py         # Phase 5: repair incomplete/outdated rows
│       ├── extract.py        # Phase 6: extract chart pairs
│       ├── insert.py         # Phase 7: insert unseen songs
│       └── reporting.py      # Phase 8: statistics and recent samples
├── resolver/
│   ├── __init__.py           # Public API
│   ├── models.py             # `TrackResolution`
│   ├── countries.py          # Country/continent and per-country fallback
│   ├── artist_info.py        # Artist lookup expansion and roles
│   └── resolution.py         # Country rules and genre resolution
├── storage/
│   ├── __init__.py           # Storage API
│   ├── models.py             # `ArtistMetadata`
│   ├── schema.py             # CREATE TABLE / ALTER TABLE
│   ├── catalog.py            # Catalog statistics
│   └── artist_lookup.py      # Lookup normalization and loading
├── utils/
│   ├── __init__.py           # Historical utility exports
│   ├── artist_key.py         # `normalize_name`, `artist_key`
│   ├── artist_splitter.py    # Separators, placeholders and roles
│   ├── artist_parser.py      # Compatibility facade
│   └── db_utils.py           # Compatibility facade for `storage/`
├── dictionaries/
│   ├── __init__.py
│   ├── continent_map.py      # COUNTRY_TO_CONTINENT
│   └── genre_hierarchy.py    # GENRE_HIERARCHY, DEFAULT_GENRE, DEFAULT_COUNTRY
└── genres/                   # GENRE RESOLUTION SUBSYSTEM (core of this README)
    ├── __init__.py           # Taxonomy merge, canonical-label cleanup, lookups
    ├── macro_genres.py       # MACRO_GENRES (list of 121 exact macro labels)
    ├── macro_levels.py       # GLOBAL_MACROS, MACRO_REGIONS, MACRO_TO_SCENE, REGION_TO_SCENE
    ├── stopwords.py          # GENRE_STOPWORDS (nationalities + generic descriptors)
    ├── report.py             # Taxonomy diagnostic report (module entry point)
    └── resolution/
        ├── __init__.py       # Public re-exports
        ├── constants.py      # Sentinels, RESOLUTION_VERSION, role weights, multipliers
        ├── normalization.py  # normalize_text, canonicalize, canonicalize_metadata
        ├── voting.py         # _majority, source weights, weighted votes, leader
        ├── resolution.py     # resolve(), scene_of_macro()
        └── validation.py     # validate_taxonomy()
```

### 3.2 Shared taxonomy sources

```text
scripts/genres/
├── global/                   # 15 leaf mapping modules (one per global macro)
│   ├── __init__.py           # merges global GENRE_MAPPINGS
│   ├── alternative.py
│   ├── classical.py
│   ├── country.py
│   ├── electronic_dance.py
│   ├── experimental_prog_art.py
│   ├── folklore_raices.py
│   ├── hip_hop_rap.py
│   ├── jazz_blues.py
│   ├── metal.py
│   ├── pop.py
│   ├── post_punk_new_wave.py
│   ├── punk.py
│   ├── rnb_soul.py
│   ├── rock.py
│   └── soundtrack.py
└── regional/                 # 11 region folders (104 leaf modules, 106 region macros)
    ├── __init__.py           # merges regional GENRE_MAPPINGS (import order below)
    ├── africa/               # 32 modules
    ├── americas/             # 11 modules
    ├── balkans/              # 5 modules
    ├── central_asia/         # 4 modules
    ├── europe/               # 9 modules (schlager.py defines 2 macros)
    ├── north_asia/           # 1 module
    ├── oceania/              # 7 modules
    ├── oriental_asia/        # 8 modules (c_pop_c_rock.py defines 2 macros)
    ├── south_asia/           # 10 modules
    ├── southeast_asia/       # 14 modules
    └── western_asia/         # 3 modules
```

Regional merge order in `scripts/genres/regional/__init__.py`:

```text
americas → europe → balkans → oriental_asia → southeast_asia →
south_asia → western_asia → central_asia → north_asia → africa → oceania
```

Later modules win on duplicate keys; duplicates are not expected by design.
Every leaf module exports `GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]]`
whose values are `(macro_genre, canonical_genre, original_variant)` and whose
keys are normalized source labels.

---

## 4. Quick Start — Commands

All commands are run from the repository root:

`/home/alfonso/Desktop N°2/youtube-music-charts-intelligence-main`

### 4.1 Run the taxonomy diagnostic

```bash
python3 -B -m scripts.2_2_song_catalog.genres.report
```

- Prints taxonomy size, macro/region coverage, scene counts, role weights,
  source multipliers and resolution version.
- Runs `validate_taxonomy()`.
- Returns exit code `0` when the taxonomy is valid, otherwise `1`.

### 4.2 Compatibility entry points

The facades `migrate.py`, `resolver.py`, `utils/artist_parser.py` and
`utils/db_utils.py` keep the previous import paths working. New code should
import from `migration`, `resolver`, `utils.artist_key`,
`utils.artist_splitter` and `storage` directly.

`migrate.py` (`SOURCE_DIR`, `TARGET_DIR`, `TARGET_DB_NAME`, `logger`),
`resolver.py` / `resolver/__init__.py` (`logger`) and `utils/db_utils.py`
(`ARTIST_DB_PATH`, `logger`) resolve those attributes from `config` on
access through a module-level `__getattr__`, so no stale snapshots exist.
Patch attributes on `config` (for example `config.TARGET_DIR = tmp`), not
on the facades; `catalog_summary.list_catalog_summary()` also reads
`config.TARGET_DIR` and `config.TARGET_DB_NAME` at call time.

### 4.3 Compile check (no bytecode written)

```bash
python3 -B -m compileall -q scripts/2_2_song_catalog/genres
```

### 4.4 Clean bytecode artifacts

```bash
find scripts/2_2_song_catalog scripts/genres -name '__pycache__' -type d -exec rm -rf {} + 2>/dev/null
find scripts/2_2_song_catalog scripts/genres -name '*.pyc' -delete 2>/dev/null
```

### 4.5 Run taxonomy validation only

```bash
python3 -B - <<'PY'
from scripts.2_2_song_catalog.genres.resolution import validate_taxonomy
warnings = validate_taxonomy()
print("TAXONOMY OK" if not warnings else "\n".join(warnings))
PY
```

### 4.6 Run the full Script 2.2 catalog pipeline

```bash
python3 -B -m scripts.2_2_song_catalog
```

This runs the ETL pipeline (`migrate_data()`), then prints the catalog summary.
It requires:

- Source chart database under
  `charts_archive/1_download-chart/databases/`
  (most recent file matching `youtube_charts_YYYY-Www.db`),
- Script 2.1 artist database at
  `charts_archive/2_1.countries-genres-artist/artist_countries_genres.db`,
- Write access to `charts_archive/2_2.build-song-catalog/build_song.db`.

Prefer `PYTHONDONTWRITEBYTECODE=1` or `python3 -B` during verification to avoid
creating `__pycache__` folders.

---

## 5. Shared Taxonomy

### 5.1 Data shape

Every leaf mapping dict has entries of the shape:

```python
GENRE_MAPPINGS[variant_key] = (macro_genre, canonical_genre, original_variant)
```

Example (from `scripts/genres/global/pop.py`):

```python
'pop':       ('Pop', 'Pop', 'pop'),
'dance pop': ('Pop', 'Dance Pop', 'dance pop'),
'dance-pop': ('Pop', 'Dance Pop', 'dance-pop'),
'dancepop':  ('Pop', 'Dance Pop', 'dancepop'),
```

- `variant_key` is the normalized lookup key from the source label.
- `canonical_genre` is the canonical detailed genre label.
- `original_variant` preserves the original spelling.
- The macro string in column 1 must exactly match an entry of `MACRO_GENRES`
  (spacing, hyphens, capitalization and diacritics are significant).

### 5.2 Merging into `genres.GENRE_MAPPINGS`

`scripts/2_2_song_catalog/genres/__init__.py`:

1. Imports `scripts.genres.global` with `importlib.import_module`
   (`global` is a reserved Python keyword).
2. Imports `scripts.genres.regional`.
3. Merges global first, then regional:
   `GENRE_MAPPINGS.update(global); GENRE_MAPPINGS.update(regional)`.

### 5.3 Canonical-label cleanup

`_clean_canonical_label(canonical)`:

- strips a trailing parenthetical descriptor: `\s*\([^)]*\)\s*$`,
- strips a leading `General `,
- strips a trailing ` General`,
- returns the original canonical if cleaning would empty it.

`_normalize_canonical_labels()` applies the cleaned label **only when every
canonical that cleans to the same string belongs to a single macro-genre**.
This avoids merging distinct canvases across macros (for example two different
macros sharing a cleaned spelling) while normalizing benign `General`/parenthetical
duplicates inside one macro.

### 5.4 Derived lookups

```python
GENRE_TO_MACRO: Dict[str, str] = {
    canonical: macro
    for macro, canonical, _original_variant in GENRE_MAPPINGS.values()
}
```

- Every canonical genre maps to exactly one macro.
- `GENRE_MAPPINGS` is **not** validated at import time; run
  `validate_taxonomy()` explicitly (the report does this automatically).
- A canonical genre that is only reached through a macro-genre label is not
  inferred by `GENRE_TO_MACRO` alone; `canonicalize_metadata()` bridges macro
  labels to a representative as described in Section 7.

### 5.5 Taxonomy totals by region

| Region | Macros | Source leaf modules | Variant entries | Canonical genres | Scene |
|---|---:|---:|---:|---:|---|
| Global | 15 | 15 | 788 | 292 | 7 scene labels across the 15 macros |
| Americas | 11 | 11 | 822 | 304 | Latin |
| Europe | 10 | 9 | 133 | 101 | European Pop |
| Balkans | 5 | 5 | 66 | 13 | Balkan Pop |
| Oriental Asia | 9 | 8 | 506 | 215 | East Asian Pop |
| Southeast Asia | 14 | 14 | 807 | 397 | Southeast Asian Pop |
| South Asia | 10 | 10 | 534 | 297 | South Asian Pop |
| Western Asia | 3 | 3 | 112 | 62 | West Asian Pop |
| Central Asia | 4 | 4 | 181 | 96 | Central Asian Pop |
| North Asia | 1 | 1 | 48 | 42 | North Asian Pop |
| Africa | 32 | 32 | 592 | 466 | African Pop |
| Oceania | 7 | 7 | 225 | 142 | Oceanian Pop |
| **Total** | **121** | **119** | **4,814** | **2,427** | **18 unique scene labels** |

Notes:

- Europe has 10 macros in 9 files because `europe/schlager.py` defines both
  `Schlager` and `Iskelmä`.
- Oriental Asia has 9 macros in 8 files because
  `oriental_asia/c_pop_c_rock.py` defines both `C-Pop/C-Rock` and
  `TW-Pop/TW-Rock`.
- 119 source leaf modules + 2 aggregator `__init__.py` files = the `scripts/genres`
  tree; regional source leaf modules total 104 (15 global + 104 regional = 119).

---

## 6. Macro-Genres and Scenes

### 6.1 Global macros (15) and their scenes

`GLOBAL_MACROS` in `macro_levels.py` is a set of 15 labels. Their display scenes
come from `MACRO_TO_SCENE`, not from `REGION_TO_SCENE` (Script 2.1 labels every
global macro with region `Global`, so an explicit global-macro scene table is
required).

| Global macro | Scene | Votes/majority behavior inside the macro |
|---|---|---|
| `Pop` | `Global Pop/Rock` | same-macro combinations resolve within `Pop` |
| `Rock` | `Global Pop/Rock` | same |
| `Alternative` | `Global Pop/Rock` | same |
| `Metal` | `Global Pop/Rock` | same |
| `Punk` | `Global Pop/Rock` | same |
| `Post-Punk/New Wave` | `Global Pop/Rock` | same |
| `Experimental/Prog/Art` | `Global Pop/Rock` | same |
| `Jazz/Blues` | `Jazz & Blues` | own scene; not `Global` |
| `Hip-Hop/Rap` | `Urban` | same |
| `R&B/Soul` | `Urban` | same |
| `Electrónica/Dance` | `Electronic` | same |
| `Country` | `Folk & Country` | same |
| `Folklore/Raíces` | `Folk & Country` | same |
| `Classical` | `Classical` | same |
| `Soundtrack` | `Soundtrack` | same |

### 6.2 Regions (11) and their scenes

`MACRO_REGIONS` maps every one of the 121 macros to either `Global` (15) or one
of the 11 regions below. `REGION_TO_SCENE` maps each region to its scene.

| Region | Macro count | Scene |
|---|---:|---|
| Americas | 11 | `Latin` |
| Europe | 10 | `European Pop` |
| Balkans | 5 | `Balkan Pop` |
| Oriental Asia | 9 | `East Asian Pop` |
| Southeast Asia | 14 | `Southeast Asian Pop` |
| South Asia | 10 | `South Asian Pop` |
| Western Asia | 3 | `West Asian Pop` |
| Central Asia | 4 | `Central Asian Pop` |
| North Asia | 1 | `North Asian Pop` |
| Africa | 32 | `African Pop` |
| Oceania | 7 | `Oceanian Pop` |

### 6.3 Scene derivation rules

`scene_of_macro(macro_genre)` in `resolution/resolution.py`:

1. If `macro_genre` is in `MACRO_TO_SCENE` (the 15 global macros), return that
   global scene.
2. Else if `macro_genre` is in `MACRO_REGIONS`, return
   `REGION_TO_SCENE.get(region, "Multi-scene")`.
3. Else return `"Multi-scene"`.

Consequences:

- A resolved genre always has a valid macro; its scene comes from the macro.
- Cross-macro combinations inside one region can return
  `genre = Multi-genre`, `macro_genre = Multi-genre` but a **real shared scene**,
  because `resolve()` computes the scenes of all voted macros and returns the
  single shared scene when all agree. Example:
  `["Afrobeats", "Amapiano"] → ("Multi-genre", "Multi-genre", "African Pop")`.
- If the voted macros span different scenes, the scene becomes `Multi-scene`.
  Example: `["Pop", "Rock", "Jazz"]` → macro scenes are `Global Pop/Rock`
  and `Jazz & Blues` → `Multi-scene`.

### 6.4 Sentinels

Defined in `resolution/constants.py`:

| Constant | Value |
|---|---|
| `MULTI_GENRE` | `"Multi-genre"` |
| `MULTI_SCENE` | `"Multi-scene"` |
| `RESOLUTION_VERSION` | `"v11"` |

`validate_taxonomy()` explicitly checks that `MULTI_GENRE` is never a key in
`GENRE_TO_MACRO`.

---

## 7. Resolution Algorithm in Detail

### 7.1 End-to-end flow

```text
raw_genres: List[str]           sources: Optional[List[Optional[str]]]
        │                                 │
        ▼                                 ▼
  validate lengths (ValueError if sources length ≠ raw_genres length)
        │
        ▼
  for each (raw, source):
      canonical = canonicalize_metadata(raw)
      if canonical is None:
          unknown.append(f"UNKNOWN:{raw}")
      else:
          genres.append(canonical)
          candidates.append((canonical, 1.0, source))
        │
        ▼
  normalized = genres + unknown     # known canonical labels first, then unknowns
        │
        ├── genres empty → ("Multi-genre", "Multi-genre", "Multi-scene", normalized)
        │
        ▼
  macros = [GENRE_TO_MACRO[g] for g in genres]
        │
        ▼
  Step 1: _majority(genres)          strict > 50% on occurrence counts
        │  found → genre = majority
        ▼  not found
  Step 2: weighted votes              candidate weight = role weight × source multiplier
          genre_votes, macro_votes
        │
        ├── _leader(genre_votes) found → genre = detailed leader
        ▼  no detailed genre leader
  Step 3: _leader(macro_votes) found → genre = first voted genre in that macro
        │                                (original vote order)
        ▼  no macro leader (tie) or no genres
  Step 4: genre = "Multi-genre"
        │
        ▼
  macro = GENRE_TO_MACRO.get(genre, "Multi-genre")
        │
        ├── macro != "Multi-genre" → scene = scene_of_macro(macro)
        └── macro == "Multi-genre" → scenes = {scene_of_macro(m) for m in macros}
                                     scene = the single shared scene if len == 1
                                             else "Multi-scene"
```

### 7.2 Input normalization — `normalize_text()`

`resolution/normalization.py`:

- Converts to lowercase.
- Strips leading/trailing whitespace.
- Collapses internal whitespace runs to one space.
- Strips edge punctuation from:
  `.,;:¿?¡!()[]"'«»…–—`

No Unicode NFKC normalization is performed; the pipeline is lowercase + regex
based. Accents are preserved (for example `é`, `í`, `ä` remain distinct where
the taxonomy distinguishes them).

### 7.3 Stopwords — `GENRE_STOPWORDS`

`stopwords.py` defines 60 lowercase entries:

- **Nationalities / demonyms (45):** `american`, `british`, `canadian`,
  `australian`, `indian`, `korean`, `japanese`, `mexican`, `spanish`, `french`,
  `german`, `italian`, `brazilian`, `argentine`, `colombian`, `chilean`,
  `peruvian`, `venezuelan`, `cuban`, `dominican`, `african`, `nigerian`,
  `south african`, `kenyan`, `egyptian`, `moroccan`, `israeli`, `turkish`,
  `russian`, `ukrainian`, `polish`, `swedish`, `norwegian`, `danish`,
  `finnish`, `dutch`, `belgian`, `swiss`, `austrian`, `portuguese`, `greek`,
  `irish`, `scottish`, `welsh`, `english`.
- **Generic descriptors (15):** `famous`, `popular`, `well-known`, `acclaimed`,
  `award-winning`, `multi-platinum`, `grammy`, `grammy-winning`, `oscar`,
  `oscar-winning`, `best-selling`, `successful`, `influential`, `legendary`,
  `iconic`.

If `normalize_text(raw)` equals any stopword, `canonicalize()` returns `None`
and the raw label is reported as `UNKNOWN:<raw>`. Descriptive musical terms
that can name a genre (for example `classical`, `traditional`) are intentionally
excluded from the stopword list.

### 7.4 Raw-label canonicalization — `canonicalize()`

Lookup cascade in order:

1. **Empty check:** empty/None → `None`.
2. **Normalize:** `text_norm = normalize_text(raw_genre)`.
3. **Empty/stopword:** empty or in `GENRE_STOPWORDS` → `None`.
4. **Direct mapping:** `text_norm in GENRE_MAPPINGS` → return
   `GENRE_MAPPINGS[text_norm][1]`.
5. **Hyphen/space variants:**
   - `text_no_hyphen = text_norm.replace("-", " ")`
   - `text_with_hyphen = text_norm.replace(" ", "-")`
   - Try both against `_CANONICAL_BY_NORMALIZED`.
6. **Variant mapping keys:** try `text_no_hyphen` and `text_with_hyphen` as keys
   of `GENRE_MAPPINGS`.
7. **Longest-match whole-token substring scan:**
   - Iterate `_SORTED_GENRE_VARIANTS` sorted by length descending.
   - Skip variants of length ≤ 3.
   - Match only when the variant appears as whole tokens:
     `(?<![a-z0-9])<escaped variant>(?![a-z0-9])`.
   - First (longest) match wins and returns its canonical genre.
8. Otherwise return `None`.

Notes:

- Keys are matched after normalization; raw labels are never rewritten in the
  source dictionaries.
- Longest-first ordering prevents shorter genre names from winning inside longer
  variants.
- Whole-token boundaries prevent partial-word matches (for example matching a
  genre name in the middle of a longer unrelated word).

### 7.5 Metadata canonicalization — `canonicalize_metadata()`

`resolve()` uses `canonicalize_metadata` (not strict `canonicalize`) for every
raw label, because Script 2.1 can store a **macro-genre label** when the detailed
genre is still missing.

Behavior:

- Normalize the raw label.
- If the normalized text matches a macro name (`_MACRO_BY_NORMALIZED`):
  1. Call `canonicalize(raw_label)`.
  2. If the result is a canonical genre whose macro equals that macro, use it.
  3. Otherwise fall back to `_REPRESENTATIVE_BY_MACRO[macro]`, the first
     canonical genre registered for that macro in `GENRE_MAPPINGS`.
- If it is not a macro label, delegate to `canonicalize(raw_label)`.

This mirrors Script 2.1's representative rule while keeping `canonicalize()`
strict: `canonicalize()` never accepts macro-only labels through this bridge.
Labels that are neither an official macro nor a canonical genre (for example
`Otro`, `Regional Mexican` or a misspelled macro) return `None`; `resolve()`
excludes them from evidence and reports them as `UNKNOWN:<raw>`.

### 7.6 Majority rule — `_majority()`

- Counts occurrences of each canonical genre in `genres`.
- The most frequent genre wins only if `count * 2 > len(genres)` (strict
  majority, >50%).
- Ties or ≤50% return `None`.
- Sources are ignored at this step; majority is purely occurrence-based.
- Duplicates count per artist (two artists voting the same genre count twice).
- Because the threshold is strict, a 50/50 split is never a majority.

### 7.7 Role and source weighting — `_source_multiplier()` and `_weighted_votes()`

- Each artist starts with a role weight supplied by the resolver:
  **main artist 1.5**, **collaborator 0.5**. `resolve()` accepts an optional
  aligned `weights` list; an omitted/`None` entry defaults to `1.0`.
- `_source_multiplier(source)` lowercases the source label and multiplies by
  every matching key of `SOURCE_MULTIPLIERS` found as a substring.

| Source substring | Multiplier |
|---|---:|
| `musicbrainz` | 1.5 |
| `wikidata` | 1.3 |
| `infobox` | 1.2 |
| no source / no match | 1.0 |

- Matching is substring-based, so `"MusicBrainz"` and `"musicbrainz_api"` both
  receive `1.5`.
- Final candidate weight = `role_weight × source_multiplier`; therefore a main
  artist with a MusicBrainz source weighs `1.5 × 1.5 = 2.25`, while a featured
  artist without source weighs `0.5 × 1.0 = 0.5`.
- Role and source weights are ignored by the strict canonical-majority step;
  they only participate in the weighted leader step.
- `_weighted_votes(candidates)` accumulates two weight tables:
  - `genre_votes[canonical] += candidate_weight`
  - `macro_votes[macro] += candidate_weight`

### 7.8 Leader selection — `_leader()`

- Sorts vote totals descending.
- If there is more than one entry and the top two totals are equal, returns
  `(None, top_weight)` — a tie has no leader.
- Otherwise returns `(winner, weight)`.

### 7.9 Leading-macro representative — `_first_voted_in_macro()`

If the weighted detailed-genre vote has no leader, the weighted macro vote is
consulted:

- If there is a strict leading macro, scan the original `genres` list in vote
  order and return the first canonical genre whose macro equals the leading
  macro.
- This step never invents a label: only a label that actually voted can be
  returned.
- Order sensitivity: `["Pop", "Dance Pop"]` (1:1 genre tie) resolves to `Pop`
  as the first voted genre inside macro `Pop`; `["Dance Pop", "Pop"]` resolves
  to `Dance Pop`.
- If the macro vote is tied, there is no macro leader → `Multi-genre`.

### 7.10 Final derivation

- If `genre` resolved to a real canonical genre:
  - `macro_genre = GENRE_TO_MACRO[genre]`.
  - `genre_scene = scene_of_macro(macro_genre)`.
- If `genre == "Multi-genre"`:
  - `macro_genre = "Multi-genre"`.
  - Compute the scene of each voted genre's macro:
    - exactly one unique scene → that scene;
    - more than one unique scene → `"Multi-scene"`.
- If there are no canonicalized genres at all:
  - return `("Multi-genre", "Multi-genre", "Multi-scene", normalized)`.

### 7.11 Unknown labels

- Unknown raw labels are stored as `UNKNOWN:<raw>` in the returned normalized
  list and excluded from all votes.
- Normalized list ordering: all known canonical labels first (in original
  input order), then unknown labels (in original input order).
- If all labels are unknown, the result is
  `("Multi-genre", "Multi-genre", "Multi-scene", ["UNKNOWN:...", ...])`.
- The report's `unknown` expectation compares the set of raw labels the case
  declares against the set extracted from `UNKNOWN:` entries in `normalized`.
- Example: `["Otro", "Pop", "Pop", "Dance Pop"]` normalized becomes
  `["Pop", "Pop", "Dance Pop", "UNKNOWN:Otro"]`, and the majority is `Pop`.

### 7.12 Order sensitivity summary

| Rule | Order-sensitive? | Why |
|---|---|---|
| Canonical majority | No | Counts occurrences; only frequency matters. |
| Weighted detailed-genre leader | No | Total weight per canonical genre is order-independent. |
| Weighted macro leader | No | Total weight per macro is order-independent. |
| Leading-macro representative | **Yes** | Returns the first voted genre in the leading macro. |
| Shared-scene fallback for Multi-genre | No | Set of macro scenes is order-independent. |

---

## 8. Public API Reference

### 8.1 `scripts.2_2_song_catalog.genres` (`genres/__init__.py`)

| Export | Type | Description |
|---|---|---|
| `GENRE_MAPPINGS` | `Dict[str, Tuple[str, str, str]]` | Merged and canonical-cleaned mapping of variant key → `(macro, canonical, original_variant)`. |
| `GENRE_TO_MACRO` | `Dict[str, str]` | Derived canonical genre → macro-genre map. |
| `MACRO_GENRES` | `List[str]` | Ordered list of 121 valid macro-genre labels. |
| `GLOBAL_MACROS` | `Set[str]` | The 15 global macro-genres. |
| `MACRO_REGIONS` | `Dict[str, str]` | Macro → region label (`Global` or one of 11 regions). |
| `GENRE_STOPWORDS` | `Set[str]` | 60 stopword tokens rejected before lookup. |

### 8.2 `scripts.2_2_song_catalog.genres.resolution`

Exports:

| Name | Signature / Value | Description |
|---|---|---|
| `resolve` | `(raw_genres: List[str], sources: Optional[List[Optional[str]]] = None, weights: Optional[List[Optional[float]]] = None) -> Tuple[str, str, str, List[str]]` | Main cascade. Raises `ValueError` when `sources` or `weights` length differs from `raw_genres`. Since 21 Dec 2026 `weights` carries role weights (main 1.5, collaborator 0.5) multiplied by source multipliers. |
| `scene_of_macro` | `(macro_genre: str) -> str` | Global scene table → regional scene table → `Multi-scene`. |
| `canonicalize` | `(raw_genre: str) -> Optional[str]` | Strict raw-label canonical lookup. |
| `canonicalize_metadata` | `(raw_label: str) -> Optional[str]` | Script 2.1-aware lookup with macro-label representative bridging. |
| `validate_taxonomy` | `() -> List[str]` | Returns inconsistency warnings; `[]` means clean. |
| `MULTI_GENRE` | `"Multi-genre"` | No resolved genre sentinel. |
| `MULTI_SCENE` | `"Multi-scene"` | No resolved scene sentinel. |
| `RESOLUTION_VERSION` | `"v11"` | Version persisted in catalog rows. |

`normalize_text(text: str) -> str` is available from
`genres.resolution.normalization`; it is not re-exported by the package because
it is an implementation helper.

### 8.3 Constants — `genres.resolution.constants`

```python
MULTI_GENRE = "Multi-genre"
MULTI_SCENE = "Multi-scene"
RESOLUTION_VERSION = "v11"
MAIN_ARTIST_WEIGHT = 1.5
COLLABORATOR_WEIGHT = 0.5
SOURCE_MULTIPLIERS = {
    "musicbrainz": 1.5,
    "wikidata": 1.3,
    "infobox": 1.2,
}
```

### 8.4 Report — `genres.report`

- `main() -> int`: prints the taxonomy summary, role/source weights,
  resolution version and validation result.
- Run as `python3 -m scripts.2_2_song_catalog.genres.report`.
- Calls `validate_taxonomy()`; prints `TAXONOMY OK` or the warning list.
- Exit code `0` when validation returns no warnings, otherwise `1`.

### 8.5 Resolution package layout

- `genres.resolution` is the single import path for resolution helpers:
  `RESOLUTION_VERSION`, `resolve`, `scene_of_macro`, `canonicalize`,
  `canonicalize_metadata`, `validate_taxonomy`, `MULTI_GENRE`, `MULTI_SCENE`.
- `genres.resolution.normalization` also exposes `normalize_text`.
- The former legacy resolution shim was removed; use
  `python3 -m scripts.2_2_song_catalog.genres.report` for diagnostics.

### 8.6 Validation — `validate_taxonomy()`

Checks performed (returns list of warning strings, never raises):

1. `set(GENRE_TO_MACRO.values())` must be a subset of `MACRO_GENRES`.
2. `set(MACRO_TO_SCENE)` must equal `GLOBAL_MACROS` exactly (reports missing
   and extra keys).
3. `set(REGION_TO_SCENE)` must equal `set(MACRO_REGIONS.values()) - {"Global"}`
   exactly.
4. `MULTI_GENRE` must not be a key in `GENRE_TO_MACRO`.
5. Every scene value in `MACRO_TO_SCENE` and `REGION_TO_SCENE` must be a
   non-empty string.
6. `MULTI_SCENE` must be a non-empty string.
7. Every entry in `GENRE_HIERARCHY` must belong to `MACRO_GENRES`.
8. `GENRE_HIERARCHY` and `COUNTRY_TO_CONTINENT` must cover the same
   countries (no hierarchy country without continent and no continent
   country without hierarchy).

---

## 9. Worked Examples

All examples below were executed against the current code and produce these
exact outputs.

### 9.1 Same macro, 1:1 macro-representative fallback

```python
from scripts.2_2_song_catalog.genres.resolution import resolve

resolve(["Pop", "Dance Pop"])
# ('Pop', 'Pop', 'Global Pop/Rock', ['Pop', 'Dance Pop'])

resolve(["Dance Pop", "Pop"])
# ('Dance Pop', 'Pop', 'Global Pop/Rock', ['Dance Pop', 'Pop'])
```

Both inputs tie 1:1 at detailed-genre level. Macro votes are `Pop = 2.0`, so the
leading macro is `Pop`; the first voted genre in that macro becomes `genre`.

### 9.2 Canonical majority (order-insensitive)

```python
resolve(["Pop", "Pop", "Dance Pop"])
# ('Pop', 'Pop', 'Global Pop/Rock', ['Pop', 'Pop', 'Dance Pop'])
```

`Pop` occurs 2 of 3 (>50%), so Step 1 decides immediately.

### 9.3 Cross-macro tie inside the same region

```python
resolve(["Afrobeats", "Amapiano"])
# ('Multi-genre', 'Multi-genre', 'African Pop', ['Afrobeats', 'Amapiano'])
```

Macro votes are tied 1:1 → `Multi-genre`; both macros belong to `Africa` whose
scene is `African Pop`, so the shared-scene fallback returns `African Pop`.

### 9.4 Cross-macro tie across different scenes

```python
resolve(["Pop", "Rock"])
# ('Multi-genre', 'Multi-genre', 'Global Pop/Rock', ['Pop', 'Rock & Roll'])

resolve(["Pop", "Rock", "Jazz"])
# ('Multi-genre', 'Multi-genre', 'Multi-scene', ['Pop', 'Rock & Roll', 'Jazz'])
```

- Note the canonical labels: `Rock` canonicalizes to `Rock & Roll` in the
  current mapping.
- `Pop` and `Rock` share the `Global Pop/Rock` scene → `Global Pop/Rock`.
- Adding `Jazz` introduces the `Jazz & Blues` scene → `Multi-scene`.

### 9.5 Unknown label excluded from evidence

```python
resolve(["Otro", "Pop", "Pop", "Dance Pop"])
# ('Pop', 'Pop', 'Global Pop/Rock',
#  ['Pop', 'Pop', 'Dance Pop', 'UNKNOWN:Otro'])
```

`Otro` is not canonicalized; normalized labels are known canonicals first,
unknown labels appended.

### 9.6 Source-weighted row

```python
resolve(
    ["Grunge", "Grunge", "Post-Grunge"],
    ["wikidata", None, "musicbrainz"],
)
# ('Grunge', 'Alternative', 'Global Pop/Rock',
#  ['Grunge', 'Grunge', 'Grunge'])
```

Here the source list ensures weighting metadata is exercised; the canonical
labels all reduce to `Grunge`.

### 9.7 Role-weighted collaboration (main + feat.)

```python
resolve(["Pop", "Rock"], [None, None], [1.5, 0.5])
# ('Pop', 'Pop', 'Global Pop/Rock', ['Pop', 'Rock & Roll'])

resolve(["Pop", "Rock"], [None, None], [0.5, 1.5])
# ('Rock & Roll', 'Rock', 'Global Pop/Rock', ['Pop', 'Rock & Roll'])
```

The resolver assigns weight 1.5 to the first credited artist (main) and 0.5 to
every following collaborator parsed from `feat.`, `ft.`, `&`, `and`, `y`, etc.
Role weights multiply with source multipliers in the weighted-leader step.

### 9.8 Strict canonicalize vs metadata bridge

```python
from scripts.2_2_song_catalog.genres.resolution import (
    canonicalize,
    canonicalize_metadata,
)

canonicalize("Dance-Pop")
# 'Dance Pop'

canonicalize("Otro")
# None

canonicalize_metadata("Jazz/Blues")
# 'Blues'   # macro label bridged to its first registered canonical representative
```

---

## 10. Script 2.2 Pipeline Integration

### 10.1 Configuration — `config.py`

| Name | Value / purpose |
|---|---|
| `REPO_ROOT` | Two parents above `config.py` (`Path(__file__).parent.parent.parent`). |
| `SOURCE_DIR` | `REPO_ROOT / "charts_archive" / "1_download-chart" / "databases"`. |
| `ARTIST_DB_PATH` | `REPO_ROOT / "charts_archive" / "2_1.countries-genres-artist" / "artist_countries_genres.db"`. |
| `TARGET_DIR` | `REPO_ROOT / "charts_archive" / "2_2.build-song-catalog"`. Created at import time with `mkdir(parents=True, exist_ok=True)`. |
| `TARGET_DB_NAME` | `"build_song.db"`. |
| `DB_FILENAME_PATTERN` | `re.compile(r"youtube_charts_20\d{2}-W\d{1,2}\.db$")`. |
| `logger` | `logging.Logger` named `"2_2_catalog"`, level `INFO`, stream handler to `sys.stdout`, propagate disabled. |

`config.py` is the single source of truth for paths and logging. The
compatibility facades (`migrate.py`, `resolver.py`, `utils/db_utils.py`) do
not snapshot path or logger values at import time; they forward the
historical attribute names to `config` via module-level `__getattr__`.
`catalog_summary.list_catalog_summary()` reads `config.TARGET_DIR` and
`config.TARGET_DB_NAME` on each call, so redirecting `config` attributes in
tests or callers affects the migration and the summary consistently.

### 10.2 Resolution package — `resolver/`

`resolver.py` is a compatibility facade over `resolver.models`,
`resolver.countries`, `resolver.artist_info` and `resolver.resolution`.

`TrackResolution` is a `NamedTuple`:

```python
class TrackResolution(NamedTuple):
    country: str
    genre: str
    macro_genre: str
    genre_scene: str
```

`get_continent(country)` normalizes whitespace and returns
`COUNTRY_TO_CONTINENT.get(country, "Unknown")`; blank and `Unknown` values
return `"Unknown"`.

`_default_genre(country)`:

- Normalizes the country key and walks
  `GENRE_HIERARCHY.get(country) or [DEFAULT_GENRE]`.
- Calls `resolve([macro_label])` on each entry in order.
- Returns the first entry whose `genre != MULTI_GENRE` together with its derived
  macro and scene.
- Defaults: `DEFAULT_COUNTRY = "Unknown"`, `DEFAULT_GENRE = "Pop"`.

`infer_genre_by_country(artists_info)`:

- For each artist, `_pick_label()` chooses the vote label: a `genre` that
  canonicalizes wins; otherwise a `macro_genre` that canonicalizes is used.
  If neither resolves, the raw label is kept so `resolve()` can report it as
  `UNKNOWN:<label>`.
- Pairs each label with the artist's `source` and role `weight`.
- Tracks `has_usable_label` using `canonicalize_metadata(label) is not None`.
- If no usable label exists, returns `_default_genre(country)`.
- Otherwise calls the genre-first `resolution.resolve(labels, sources)` and
  returns `(genre, macro_genre, genre_scene)`.

`resolve_country_and_genre(artists_info)` — country selection first, then genre:

1. **No artists:** returns default country/genre from `_default_genre(DEFAULT_COUNTRY)`.
2. **Single artist:** uses that artist's country (or default) and
   `infer_genre_by_country([info])`.
3. **Multi-artist, no known country:** keeps default country and infers genre
   from all artist labels.
4. **Country Rules 1–4:**
   - Lookup countries are whitespace-normalized; blank strings and the
     `Unknown` placeholder become `None`, so they are not treated as a known
     country by the resolver.
   - majority percentage = `majority_count / len(known)`: only artists with a
     known country vote and form the denominator; unknown-country artists
     abstain.
   - **Rule 1 — absolute majority:** `majority_pct > 0.5` → winning country.
   - **Rule 2 — exact 50/50 split between 2 known countries:**
     `majority_pct == 0.5 and distinct_countries == 2` → majority country.
   - **Rule 4 — everything else:** returns
     `TrackResolution("Multi-country", MULTI_GENRE, MULTI_GENRE, MULTI_SCENE)`.
5. **Genre for the winning country:** inferred only from that country's artists
   via `infer_genre_by_country(majority_artists)`.

The former Rule 3 (relative majority below 50% on a single continent) is
unreachable once shares are computed over known artists: with one or two
known countries the leader always reaches at least 50%. Country selection
therefore no longer depends on `continent_map.py`; `get_continent()` remains
a public helper.

`get_artist_info(artist_names, artist_lookup)`:

- Checks the full `"Artist Names"` string with `artist_key()` against the
  lookup first. A registered act such as `Felipe e Rodrigo` resolves as a
  single `"main"` credit (weight 1.5).
- If the full string is not registered, splits it with `parse_artist_roles()`,
  which assigns `"main"` (weight 1.5) to the first parsed artist and
  `"collaborator"` (weight 0.5) to the rest.
- Looks up each name with `artist_key(name)`.
- Emits per-artist dicts with keys `name`, `country`, `genre`, `macro_genre`,
  `source`, `role`, `weight`; unknown artists get `None` for all metadata
  fields but keep their role and weight.

### 10.3 ETL pipeline — `migration/`

`migrate.py` is a compatibility facade over `migration.orchestrator`.
Source selection lives in `migration/source.py`, chart discovery in
`migration/chart_tables.py`, connection handling in
`migration/connections.py`, and phases 5-8 in `migration/phases/`.

High-level phases:

1. Locate the most recent chart database in `SOURCE_DIR`.
2. Load the Script 2.1 artist lookup from `ARTIST_DB_PATH`.
3. Open a read-only source connection and a read/write target connection;
   discover every chart table in the source database.
4. Initialize/migrate the target `artist_track` schema.
5. Repair existing records with unknown/incomplete fields or an outdated
   `resolution_version`.
6. Extract `(artist, track)` pairs from chart tables:
   - legacy `chart_data`,
   - `chart_data_global`,
   - `chart_data_<country>`.
7. Resolve country and genre for each new pair and insert it.
8. Verify integrity and report statistics.

Key details:

- Table discovery inspects `sqlite_master`; chart tables are processed in
  deterministic order: `chart_data_global`, legacy `chart_data`, then country
  tables alphabetically.
- Pairs are deduplicated across tables preserving first-seen order; a song
  charting in several countries enters the catalog once.
- `artists_found` stores `"matched/total"` (for example `"2/3"`); blank or
  `Unknown` countries are not counted as matched.
- Every row stores `genre`, derived `macro_genre`, `genre_scene`, and
  `resolution_version`; a row is repaired when any field is missing/unknown or
  its version differs from `RESOLUTION_VERSION` (`"v11"`).
- `(artist_names, track_name)` is enforced by the unique index
  `ux_artist_track_natural_key`; schema initialization removes duplicate legacy
  rows keeping the lowest `id`, and Phase 7 uses `ON CONFLICT DO NOTHING` so
  concurrent migrations cannot insert duplicates.
- Repair counts only rows actually modified (`rowcount > 0`); rows with a
  `NULL` natural key are not selected, and rows removed concurrently are
  reported as skipped instead of repaired.
- Errors during a single insert/update or per-row resolution/parsing are
  logged and do not abort the whole pipeline; total error count is reported
  at the end. A failed commit is logged, rolled back when possible, closes
  both connections and exits with code `1`.
- Progress is reported every 25% of the batch.
- Transactions commit explicitly after each phase; connection and schema
  initialization failures close any already-open connection before exiting.

### 10.4 Storage and catalog schema — `storage/`

`storage/schema.py` owns `initialize_target_schema(connection)`;
`storage/catalog.py` owns statistics; `storage/artist_lookup.py` loads the
Script 2.1 metadata; `utils/db_utils.py` is a compatibility facade.

`initialize_target_schema(connection)` creates/updates `artist_track`:

| Column | Type | Notes |
|---|---|---|
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | surrogate id |
| `artist_names` | `VARCHAR(200) NOT NULL` | raw artist names field |
| `track_name` | `VARCHAR(200) NOT NULL` | track title |
| `artist_country` | `TEXT NOT NULL` | resolved country (default `'Unknown'` on migration) |
| `genre` | `TEXT NOT NULL` | resolved genre (default `'Multi-genre'`) |
| `macro_genre` | `TEXT NOT NULL` | derived macro (default `'Multi-genre'`) |
| `genre_scene` | `TEXT NOT NULL` | derived scene (default `'Multi-scene'`) |
| `resolution_version` | `TEXT NOT NULL` | `"v11"` for current rows (default `''` on migration) |
| `artists_found` | `TEXT` | `"matched/total"` |

If the table exists, missing columns are added with `ALTER TABLE` and safe
defaults. On every initialization, duplicate `(artist_names, track_name)` rows
are deleted keeping the lowest `id`, then
`CREATE UNIQUE INDEX IF NOT EXISTS ux_artist_track_natural_key ON
artist_track(artist_names, track_name)` is ensured; Phase 7 inserts with
`ON CONFLICT(artist_names, track_name) DO NOTHING`. `load_artist_lookup()` reads Script 2.1's `name_key` when available
or derives it with `artist_key()`; missing `genre`/`source` columns are read as
`None`.

### 10.5 Utilities

**`utils/artist_key.py`, `utils/artist_splitter.py` and `utils/artist_parser.py`**

- `utils/artist_key.py` owns `normalize_name()` and `artist_key()`.
- `utils/artist_splitter.py` owns separators, placeholders and
  `parse_artist_list()` / `parse_artist_roles()`.
- `utils/artist_parser.py` is a compatibility facade re-exporting both.
- `artist_key(name)`: identity-key normalization compatible with Script 2.1
  (`name_key` column) — accent folding, apostrophe removal, punctuation and
  whitespace collapsing, token-level case folding; preserves intentionally
  mixed-case tokens such as `LiSA`.
- `normalize_name(name)`: legacy fuzzy normalization (lowercase, collapse
  whitespace, remove non-word characters); not used for catalog lookup.
- `parse_artist_list(text)`: normalizes all Unicode whitespace (including
  non-breaking spaces) to single spaces, replaces parentheses, square
  brackets, and curly braces with spaces so adjacent tokens do not fuse, and
  splits separators `feat.`, `ft.`, `featuring`, `f/`, `w/`, `with`, `&`,
  `and`, `y`, `e`, `con`, `com`, `avec`, `mit`, `et`, `und`, `junto a/con`,
  `x`, `×`, `+`, `vs`/`versus`, `presented by`, and commas. Matching is
  case-insensitive; `feat.`/`ft.` also match without a trailing space (for
  example `Alice feat.Bob`), while the other separators keep their
  surrounding spaces. Placeholders such as `various`, `various artists`,
  `unknown`, and Spanish equivalents are filtered. Empty and
  punctuation-only tokens are discarded, but valid single-character artist
  names (for example `X`) are preserved.

**`dictionaries/continent_map.py`**

- `COUNTRY_TO_CONTINENT`: canonical country name → continent label (`America`,
  `Europe`, `Africa`, `Asia`, `Oceania`; lookup fallback `"Unknown"`). Keys
  cover every Script 2.1 canonical country plus common aliases.

**`dictionaries/genre_hierarchy.py`**

- `GENRE_HIERARCHY`: country → ordered list of dominant macro labels (most to
  least culturally dominant). Every entry must belong to `MACRO_GENRES`, and
  its country set matches `COUNTRY_TO_CONTINENT`.
- `DEFAULT_GENRE = "Pop"`, `DEFAULT_COUNTRY = "Unknown"`.

**`catalog_summary.py`**

- `list_catalog_summary()` prints catalog statistics after a successful
  migration (called by `__main__.main()`).

**`__main__.py`**

- Calls `migrate_data()`; if exit code `0`, calls `list_catalog_summary()`
  wrapped in `try/except` so a summary failure never masks a successful
  migration.
- Returns `0` on success, `1` on failure/error, `130` on `KeyboardInterrupt`.

---

## 11. Development Guide

### 11.1 Adding aliases/variants to the taxonomy

1. Edit the appropriate leaf module under `scripts/genres/global/` (global macro)
   or `scripts/genres/regional/<region>/` (regional macro).
2. Add entries of the form
   `'variant label': ('Exact Macro Name', 'Canonical Genre', 'variant label')`.
3. Ensure the macro string is present exactly in `MACRO_GENRES`.
4. If you add a new leaf module, import and merge it in the corresponding
   package `__init__.py` (`scripts/genres/global/__init__.py` or the region's
   `scripts/genres/regional/<region>/__init__.py`).
5. Validate: `validate_taxonomy()` and the taxonomy report must be clean.

### 11.2 Adding a new macro-genre

1. Register the exact label in `genres/macro_genres.py` (`MACRO_GENRES`).
2. Assign it a region in `genres/macro_levels.py`:
   - global macro → add to `GLOBAL_MACROS` and `MACRO_TO_SCENE`;
   - regional macro → add to `MACRO_REGIONS`; if a new region is introduced,
     add it to `REGION_TO_SCENE` and update its aggregators.
3. Add the source mapping leaf module under `scripts/genres/...` and wire it in
   the matching `__init__.py`.
4. Check `validate_taxonomy()` (fails if scene/region coverage, hierarchy
   labels, or country-dictionary alignment is incomplete).

### 11.3 Conventions

- Never invent output labels: use canonical labels from `scripts/genres/` or
  the sentinels `Multi-genre` / `Multi-scene`.
- Keep the shared taxonomy under `scripts/genres/` as the single source of
  truth; do not duplicate label tables in Script 2.2.
- Keep resolution pure and deterministic: the resolver reads the in-memory
  artist lookup and static taxonomy only.

---

## 12. Validation & Quality Checks

Recommended verification sequence after any change:

```bash
# 1. Compile everything without writing bytecode
python3 -B -m compileall -q scripts/2_2_song_catalog

# 2. Run the taxonomy diagnostic
PYTHONDONTWRITEBYTECODE=1 python3 -B -m scripts.2_2_song_catalog.genres.report

# 3. Remove bytecode artifacts
find scripts/2_2_song_catalog scripts/genres -name '__pycache__' -type d -exec rm -rf {} + 2>/dev/null
find scripts/2_2_song_catalog scripts/genres -name '*.pyc' -delete 2>/dev/null
```

Expected on a clean tree:

```text
TAXONOMY OK: labels, macros, scenes and regions agree
RESULT: taxonomy valid
```

The legacy shim prints the same result. Additional checks:

- No `__pycache__` directories or `.pyc` files remain under
  `scripts/2_2_song_catalog` or `scripts/genres`.
- `validate_taxonomy()` returns `[]`.
- The report exit code is `0`.

---

## 13. Known Limitations

- **No automated test suite is shipped.** The package is pure and testable, but
  the former `genres/tests/` case dictionaries were removed to keep production
  resolution independent from test data. Any future tests should target the
  resolver/parser behavior directly without becoming runtime lookup tables.
- **`RESOLUTION_VERSION` is `v11`.** The role-weight rule (main x1.5,
  collaborator x0.5) changed resolution behavior, so rows written under `v10`
  or earlier are repaired automatically on the next run because their stored
  version differs from `RESOLUTION_VERSION`.
- **The artist lookup is loaded fully into memory.** This is intentional for
  O(1) lookups per run; catalog growth increases startup memory.

---

## 14. Full Macro-Genre Catalog

All 121 macro-genres, grouped by region. Every name must match
`MACRO_GENRES` exactly (spacing, hyphens, accents).

### Global (15)

`Pop`, `Rock`, `Alternative`, `Metal`, `Punk`, `Post-Punk/New Wave`,
`Experimental/Prog/Art`, `Hip-Hop/Rap`, `Electrónica/Dance`, `R&B/Soul`,
`Jazz/Blues`, `Folklore/Raíces`, `Country`, `Classical`, `Soundtrack`.

### Americas (11)

`Bachata`, `Brazilian Regional`, `Calypso / Soca`, `Cumbia`,
`Dancehall/Reggae`, `Funk Brasileiro`, `Reggaetón/Trap Latino`,
`Regional Mexicano`, `Tango`, `Tropical/Salsa/Merengue/Bolero`, `Vallenato`.

### Europe (10)

`Alpine Folk`, `Canzone Italiana`, `Chanson`, `Dansband`, `Electroswing`,
`Flamenco / Copla`, `Iskelmä`, `Klezmer`, `Roma Music`, `Schlager`.

### Balkans (5)

`Chalga`, `Laïko`, `Manele`, `Tallava`, `Turbo-folk`.

### Oriental Asia (9)

`C-Pop/C-Rock`, `HK-Pop/HK-Rock`, `J-Pop/J-Rock`, `K-Pop/K-Rock`,
`Macanese Pop/Rock`, `Mongolian Pop/Rock/Metal`, `TW-Pop/TW-Rock`,
`Tibetan Pop/Rock`, `Uyghur Pop/Rock`.

### Southeast Asia (14)

`Bruneian Pop/Rock`, `Burmese Pop/Rock`, `Cambodian Pop/Rock`,
`Hmong Pop/Rock`, `Indonesian Pop/Dangdut`, `Karen Pop/Rock`, `Lao Pop/Rock`,
`Malaysian Pop`, `OPM`, `Papuan Pop/Rock`, `Singaporean Pop`, `T-Pop/T-Rock`,
`Timorese Pop/Rock`, `V-Pop/V-Rock`.

### South Asia (10)

`Afghan Pop/Rock`, `Bangladeshi Pop/Rock`, `Bhutanese Pop/Rock`,
`Indian Pop`, `Kashmiri Pop/Rock`, `Maldivian Pop/Rock`, `Nepali Pop/Rock`,
`Northeast Indian Pop/Rock`, `Pakistani Pop`, `Sri Lankan Pop/Rock`.

### Western Asia (3)

`Arabic Pop/Rock`, `Israeli Pop/Rock`, `Turkish Pop/Rock`.

### Central Asia (4)

`Balochi Pop/Rock`, `Kurdish Pop/Rock`, `Q-pop/Q-rock`, `Uzbek Pop/Rock`.

### North Asia (1)

`Siberian Indigenous Pop/Rock`.

### Africa (32)

`Afro-soul`, `Afrobeats`, `Amapiano`, `Apala`, `Benga`, `Bongo`,
`Bongo Flava`, `Coladeira`, `Coupé-Décalé`, `Ethio-jazz`, `Fuji`, `Funaná`,
`Gengetone`, `Gnawa`, `Highlife`, `Isicathamiya`, `Jùjú`, `Kapuka`,
`Kizomba/Zouk`, `Kuduro`, `Kwaito`, `Marrabenta`, `Maskandi`, `Mbalax`,
`Mbaqanga`, `Mbube`, `Ogene`, `Sakara`, `Shangaan Electro`,
`Soukous/Ndombolo`, `Taarab`, `Zim Dancehall`.

### Oceania (7)

`Aboriginal Australian Pop/Rock`, `Hawaiian Pop/Rock`, `Māori Pop/Rock`,
`PNG Pop/Rock`, `Pacific Electronica`, `Pasifika Pop/Rock`,
`Torres Strait Islander Pop/Rock`.

---

---

*Prototype README — move to `doc_en/` when finalized.*
