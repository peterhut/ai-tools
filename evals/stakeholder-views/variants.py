"""Stage the four issue 115 Stage 2 variants in a new private working directory."""
from pathlib import Path
import subprocess

from run import ROOT, install_market
from stage1 import BASE, HERE, SKILL, digest

VARIANTS = ("released", "focused", "entries", "matrix")
ENTRIES = "Give each material commitment a short entry. Group entries where it helps the reader compare them."
MATRIX = ("Present material commitments in a matrix with columns for commitment, authority and parties, "
          "evidence, challenge or gap, and judgment. Give each commitment a short identifier. Explain "
          "findings that need more room below the matrix, referring to their identifiers.")


def candidate(variant, released):
    if variant not in VARIANTS:
        raise ValueError(f"Unknown variant {variant}")
    if variant == "released":
        return released

    text = released if variant == "focused" else (HERE / "commitment.md").read_text()
    if variant == "matrix":
        before, after = text.split(ENTRIES)
        text = before + MATRIX + after
    guide = "Read the [stakeholder views guide]"
    before, after = text.split(guide)
    return before + (HERE / "focused.txt").read_text() + "\n" + guide + after


def prepare():
    """Install each private marketplace and return the plugin cache digests."""
    archive = subprocess.check_output(["git", "-C", ROOT, "archive", BASE, "plugins", ".agents"])
    pins = {}
    for variant in VARIANTS:
        market = Path("markets", variant).resolve()
        home = Path("profiles", variant).resolve()
        market.mkdir(parents=True)
        home.mkdir(parents=True)
        subprocess.run(["tar", "-x"], input=archive, cwd=market, check=True)
        skill = market / "plugins" / SKILL
        skill.write_text(candidate(variant, skill.read_text()))
        install_market(home, market)
        plugins = home / "plugins/cache/ai-tools"
        installed, = plugins.glob("knowledge/*/skills/assurance-assessment/SKILL.md")
        if installed.read_bytes() != skill.read_bytes():
            raise ValueError(f"Installation mismatch for {variant}")
        pins[variant] = digest(plugins)
        config = home / "config.toml"
        config.write_text(config.read_text().replace(str(market), "/session/market"))
    return pins
