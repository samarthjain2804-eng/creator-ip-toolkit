"""Structured takedown-notice drafts for unauthorised uploads."""

from __future__ import annotations


def takedown_notice(*, owner: str, work: str, url: str, contact: str = "") -> str:
    """Return a draft notice with the fields platforms usually request."""
    for label, value in (("owner", owner), ("work", work), ("url", url)):
        if not value.strip():
            raise ValueError(f"{label} must not be empty")
    contact_line = contact.strip() or "[your email address]"
    return "\n".join(
        [
            "Subject: Copyright takedown request",
            "",
            "Hello,",
            "",
            f"I am the rights holder / authorised representative for the "
            f"musical work and/or sound recording titled \"{work.strip()}\", "
            f"owned by {owner.strip()}.",
            "",
            "The following upload uses this work without authorisation:",
            f"  {url.strip()}",
            "",
            "I have a good-faith belief that the use is not authorised by "
            "the rights holder, its agent, or the law. The information in "
            "this notice is accurate.",
            "",
            "Please remove or disable access to the infringing material and "
            "confirm once done.",
            "",
            f"Contact: {contact_line}",
            "",
            "[Full name]",
            "[Date]",
            "",
            "_Draft generated with Creator IP Toolkit. Check the platform's "
            "own form and requirements before sending; not legal advice._",
            "",
        ]
    )
