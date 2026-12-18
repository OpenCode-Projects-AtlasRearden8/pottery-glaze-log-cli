"""Defect detection and troubleshooting guidance for glaze results."""

from typing import Dict, List

KNOWN_DEFECTS: Dict[str, str] = {
    "crawling": "Glaze pulls away from the clay body during firing, leaving bare "
        "spots. Common causes: bisque too dusty/oily, glaze applied too thick, "
        "high clay content, or incompatible engobe under the glaze.",
    "pinholing": "Tiny pin-sized holes in the glaze surface after firing. Common "
        "causes: gases escaping from clay body, underfiring, too much flux, or "
        "poorly mixed glaze.",
    "crazing": "A fine network of cracks in the fired glaze. Common causes: "
        "thermal expansion mismatch between clay and glaze, glaze underfired, or "
        "clay body expanding more than glaze on cooling.",
    "shivering": "Glaze flakes off sharp edges or rims, like paint peeling. Common "
        "causes: clay body expands more than glaze (opposite of crazing), glaze "
        "tension too high, or overfiring.",
    "blistering": "Bubbles or craters on the glaze surface after firing. Common "
        "causes: overfiring, too much flux, applied too thickly, or trapped gases "
        "from organic matter in clay.",
    "dunting": "Cracks in the pottery body itself caused by rapid heating or "
        "cooling, especially around quartz inversion (573 °C) and cristobalite "
        "inversion.",
}


def known_defects() -> List[str]:
    """Return the list of defects this tool can flag."""
    return sorted(KNOWN_DEFECTS.keys())


def detect_keywords(text: str) -> List[str]:
    """Return defect names mentioned anywhere in free text."""
    lowered = text.lower()
    found: List[str] = []
    for defect in known_defects():
        if defect in lowered:
            found.append(defect)
    return found


def flag_defects(defects: List[str]) -> Dict[str, str]:
    """Return troubleshooting guidance for each flagged defect, skipping unknowns."""
    guidance: Dict[str, str] = {}
    for defect in defects:
        key = defect.lower().strip()
        if key in KNOWN_DEFECTS:
            guidance[key] = KNOWN_DEFECTS[key]
    return guidance


def summarize_defects(defects: List[str]) -> str:
    """A plain-English one-line summary of flagged defects."""
    if not defects:
        return "No defects detected."
    joined = ", ".join(defects)
    return f"Defects flagged: {joined}. See flag_defects() for guidance on each."