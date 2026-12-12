"""Read XRD coordinate labels without converting values or assuming a wavelength."""

from __future__ import annotations

import re

_ANGLE = re.compile(
    r"(?:2\s*[-_]?\s*(?:theta|θ)|two[\s_-]*theta|diffraction\s*angle|两倍衍射角|衍射角)", re.I
)
_COORDINATE = re.compile(
    r"(?P<name>2\s*[-_]?\s*(?:theta|θ)|Q|d(?:[\s_-]*spac(?:e|ing))?|TOF|E)"
    r"(?:\s*[,，]\s*(?P<unit>.+)|\s*[(\[](?P<suffix>[^)\]]+)[)\]])?",
    re.I,
)


def _x_payload(header: str) -> str | None:
    """Accept GSAS-II's 'x, Q (A-1)' and the 'X (Q, A-1)' table layout."""
    text = header.strip()
    if not text or text[0].casefold() != "x":
        return None
    value = text[1:].lstrip(" ,，")
    if (value.startswith("(") and value.endswith(")")) or (value.startswith("[") and value.endswith("]")):
        value = value[1:-1]
    return value.strip()


def is_publication_x(header: str) -> bool:
    payload = _x_payload(header)
    return payload is not None and (payload in {"", "?"} or bool(_COORDINATE.fullmatch(payload)))


def xrd_axis_title(header: str, metadata: tuple[tuple[str, str], ...] = ()) -> str:
    """Honor explicit units. A bare powder x needs the instrument type to identify it."""
    payload = _x_payload(header)
    if payload == "":
        kinds = {value.strip().upper() for key, value in metadata if key.strip().lower() == "instparm: type"}
        if len(kinds) == 1:
            kind = kinds.pop()
            if re.fullmatch(r"P[XN][CBTE]", kind):
                return {"T": "TOF", "E": "E", "C": "2θ", "B": "2θ"}[kind[-1]]
        return header
    value = header.strip() if payload is None else payload
    match = _COORDINATE.fullmatch(value)
    if match:
        name = match["name"]
        title = "2θ" if _ANGLE.fullmatch(name) else name
        unit = (match["unit"] or match["suffix"] or "").strip()
        return f"{title} ({unit})" if unit else title
    angle = _ANGLE.match(value)
    if angle:
        suffix = value[angle.end():].strip(" ()[]")
        return f"2θ ({suffix})" if suffix else "2θ"
    return header
