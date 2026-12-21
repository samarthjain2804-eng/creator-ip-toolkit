"""Sample-clearance checklist generation.

Educational only: clearance depends on the specific recording, composition,
contracts and jurisdiction involved.
"""

from __future__ import annotations


def clearance_checklist(
    *,
    uses_master: bool,
    recognisable: bool,
    commercial: bool,
    interpolates_composition: bool = False,
) -> list[str]:
    """Return an ordered checklist for the described sample use."""
    items: list[str] = []

    if uses_master:
        items.append(
            "Master side: identify the owner of the sound recording you "
            "sampled (usually the label or artist) and request a master-use "
            "licence in writing before release."
        )
    if uses_master or interpolates_composition:
        items.append(
            "Composition side: identify the songwriters/publishers of the "
            "underlying musical work and request publishing clearance; a "
            "master licence alone does not clear the composition."
        )
    if recognisable:
        items.append(
            "The sample is recognisable: do not rely on it being 'too short "
            "to matter'. Short but identifiable uses are routinely claimed."
        )
    else:
        items.append(
            "Even if the sample is heavily processed, keep session files and "
            "notes showing what was used, in case a claim arrives later."
        )
    if commercial:
        items.append(
            "Commercial release: budget for licence fees and/or a royalty "
            "share, and clear before distribution — retroactive clearance "
            "after a song performs is usually more expensive."
        )
    else:
        items.append(
            "Non-commercial/free release still needs permission in "
            "principle; 'free download' is not a defence by itself."
        )
    items += [
        "Check whether the source track has multiple owners (featured "
        "artists, producers, estates) — one yes may not be enough.",
        "Get the licence scope in writing: territory, term, media, and "
        "whether it covers remixes, live use and sync.",
        "Give your distributor/label the clearance paperwork before upload "
        "so the release is not blocked or muted by content-ID systems.",
        "If clearance is refused or unaffordable, replay/interpolate only "
        "with composition clearance, or remove the sample entirely.",
    ]
    return items
