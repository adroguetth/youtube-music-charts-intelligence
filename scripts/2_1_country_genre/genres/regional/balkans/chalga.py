"""
Chalga
============================================================================
Bulgarian musical genre (Balkans) fusing pop, Bulgarian folk, turbo-folk,
and Romani music, with a strong presence in the Bulgarian diaspora.

Metadata
--------
MACRO       : "Chalga"
LEVEL       : "regional"
REGION      : "Balkans"
COUNTRY     : "Bulgaria"
DIASPORA    : ["Bulgaria", "Greece", "Turkey", "North Macedonia", "Serbia",
               "Romania", "Spain", "Germany", "United States"]
LANGUAGE    : ["Bulgarian", "Romani", "Turkish"]
ERA         : "1990s–present"

Features
--------
- Maps aliases and synonyms of "chalga" and associated scenes (Bulgarian
  pop-folk, Bulgarian turbo-folk, Bulgarian Romani music).
- Includes subgenres: chalga pop, chalga folk, chalga Romani, modern
  chalga, wedding chalga.
- Accepted aliases: "Turbo-folk" (when the AI confuses the Balkan scene),
  "Pop" (when the AI returns the generic macro), "Folk" (when the AI
  prioritizes the folk root).
- Normalizes variants in Bulgarian ("чалга"), English, and Spanish.

Dependencies
------------
- Internal: none (leaf data module).
- External: none (pure Python).
- Downstream: `genres/__init__.py` (merge), `genre_detector` (via
  `GENRE_MAPPINGS`).

Requirements
------------
- None.

Notes
-----
- **Classification**: regional (Balkans), not local, because its scene and
  influence cross Bulgaria, Greece, Turkey, North Macedonia, Serbia, and
  the diaspora. Although the country of origin is Bulgaria, it shares an
  ecosystem with Turbo-folk (Serbia), Manele (Romania), Tallava (Kosovo),
  and Laïko (Greece).
- **Aliases**: if the AI returns "Turbo-folk" for a Bulgarian chalga
  artist, it is accepted as an alias (see SUBGENRE_ALIASES). If it returns
  generic "Pop", it is remapped to "Chalga" via REGIONAL_MACROS
  (country=Bulgaria).
- **Multi-country**: in the six-country phase, this macro activates when
  `country == "Bulgaria"` or when the AI returns it explicitly. If the
  artist is from another Balkan country, it is remapped to that country's
  regional macro (Turbo-folk, Manele, Tallava, Laïko) via REGIONAL_MACROS.
- **Excludes**: Turbo-folk (Serbia), Manele (Romania), Tallava
  (Kosovo/Albania), Laïko (Greece). They are sibling macros in the Balkan
  family, not Chalga subgenres.

Author: Alfonso Droguett
Repository: https://github.com/adroguetth/youtube-music-charts-intelligence
Email: adroguett.consultor@gmail.com
"""

from typing import Dict, Tuple


# =============================================================================
# CHALGA — CANONICAL MAPPING TABLE
# =============================================================================
# Keys are normalized source labels; values are the canonical
# (macro_genre, canonical_genre, original_variant) tuples consumed by `detect_genre()`.

GENRE_MAPPINGS: Dict[str, Tuple[str, str, str]] = {
    ###############################################################################
    # Balkans
    ###############################################################################

    ## Chalga / Pop-folk (Bulgaria)
    'chalga': ('Chalga', 'Chalga Pop', 'chalga'),
    'чалга': ('Chalga', 'Chalga Pop', 'чалга'),
    'popfolk': ('Chalga', 'Chalga / Pop-Folk (Bulgaria)', 'popfolk'),
    'pop-folk bulgaro': ('Chalga', 'Chalga / Pop-Folk (Bulgaria)', 'pop-folk bulgaro'),
    'etno pop': ('Chalga', 'Chalga / Pop-Folk (Bulgaria)', 'etno pop'),
    'payner style': ('Chalga', 'Chalga / Pop-Folk (Bulgaria)', 'payner style'),
    'chalgа': ('Chalga', 'Chalga Pop', 'chalgа'),
    'pop-folk búlgaro': ('Chalga', 'Chalga Pop', 'pop-folk búlgaro'),
    'bulgarian pop-folk': ('Chalga', 'Chalga Pop', 'bulgarian pop-folk'),
    'pop folk búlgaro': ('Chalga', 'Chalga Pop', 'pop folk búlgaro'),
    'chalga pop': ('Chalga', 'Chalga Pop', 'chalga pop'),
    'pop chalga': ('Chalga', 'Chalga Pop', 'pop chalga'),
    'chalga folk': ('Chalga', 'Chalga Folk', 'chalga folk'),
    'folk chalga': ('Chalga', 'Chalga Folk', 'folk chalga'),
    'chalga tradicional': ('Chalga', 'Chalga Folk', 'chalga tradicional'),
    'chalga romani': ('Chalga', 'Chalga Romaní', 'chalga romani'),
    'chalga romaní': ('Chalga', 'Chalga Romaní', 'chalga romaní'),
    'romani chalga': ('Chalga', 'Chalga Romaní', 'romani chalga'),
    'chalga gitana': ('Chalga', 'Chalga Romaní', 'chalga gitana'),
    'chalga moderna': ('Chalga', 'Chalga Moderna', 'chalga moderna'),
    'modern chalga': ('Chalga', 'Chalga Moderna', 'modern chalga'),
    'chalga contemporanea': ('Chalga', 'Chalga Moderna', 'chalga contemporanea'),
    'chalga de boda': ('Chalga', 'Chalga de Boda', 'chalga de boda'),
    'wedding chalga': ('Chalga', 'Chalga de Boda', 'wedding chalga'),
    'chalga nupcial': ('Chalga', 'Chalga de Boda', 'chalga nupcial'),
    'chalga búlgara': ('Chalga', 'Chalga Pop', 'chalga búlgara'),
    'bulgarian chalga': ('Chalga', 'Chalga Pop', 'bulgarian chalga'),
    'chalga bulgare': ('Chalga', 'Chalga Pop', 'chalga bulgare'),
    'chalga bulgara': ('Chalga', 'Chalga Pop', 'chalga bulgara'),
}
