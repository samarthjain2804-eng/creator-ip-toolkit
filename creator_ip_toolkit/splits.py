"""Split-sheet generation with strict percentage validation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Contributor:
    name: str
    percent: float
    role: str = "Songwriter"


def parse_contributor(raw: str) -> Contributor:
    """Parse ``"Name:percent"`` or ``"Name:percent:role"``."""
    parts = [part.strip() for part in raw.split(":")]
    if len(parts) not in (2, 3) or not parts[0]:
        raise ValueError(
            f"Expected 'Name:percent' or 'Name:percent:role', got {raw!r}"
        )
    try:
        percent = float(parts[1])
    except ValueError as exc:
        raise ValueError(f"Percent must be a number in {raw!r}") from exc
    role = parts[2] if len(parts) == 3 and parts[2] else "Songwriter"
    return Contributor(name=parts[0], percent=percent, role=role)


def make_split_sheet(title: str, contributors: list[Contributor]) -> str:
    """Return a Markdown split sheet, or raise if splits are not 100%."""
    if not title.strip():
        raise ValueError("Title must not be empty")
    if not contributors:
        raise ValueError("At least one contributor is required")
    names = [c.name.casefold() for c in contributors]
    if len(set(names)) != len(names):
        raise ValueError("Duplicate contributor names are not allowed")
    for contributor in contributors:
        if not 0 < contributor.percent <= 100:
            raise ValueError(
                f"{contributor.name}: percent must be between 0 and 100"
            )
    total = round(sum(c.percent for c in contributors), 6)
    if total != 100:
        raise ValueError(f"Splits must add up to 100%, got {total:g}%")

    lines = [
        f"# Split Sheet — {title.strip()}",
        "",
        "| Contributor | Role | Share | Signature | Date |",
        "| --- | --- | ---: | --- | --- |",
    ]
    for contributor in contributors:
        lines.append(
            f"| {contributor.name} | {contributor.role} | "
            f"{contributor.percent:g}% |  |  |"
        )
    lines += [
        "",
        "By signing, each contributor confirms the shares above for the "
        "musical work (composition) unless a separate agreement says "
        "otherwise. Master/recording ownership should be recorded separately.",
        "",
        "_Generated with Creator IP Toolkit. Not legal advice._",
        "",
    ]
    return "\n".join(lines)
