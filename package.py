"""Build and check the portable Agent700 skill with the Python standard library."""

from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parent
SLUG = "use-agent700"
FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/api-recipes.md",
    "references/connections.md",
    "references/first-use.md",
    "references/live-checks.md",
)


def build():
    names = list(FILES)
    if (ROOT / "LICENSE").is_file():
        names.append("LICENSE")
    payload = {}
    for name in names:
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError(f"Refusing a linked file at {name}")
        data = path.read_bytes()
        content = data.decode("utf-8")
        if not content.strip():
            raise ValueError(f"Empty file at {name}")
        if re.search(r"app_a7_[A-Za-z0-9_-]{12,}|Bearer\s+[A-Za-z0-9._-]{20,}|-----BEGIN .*PRIVATE KEY", content, re.I):
            raise ValueError(f"Check {name} for credentials")
        if name == "SKILL.md":
            if not content.startswith("---\n") or "\nname: " + SLUG + "\n" not in content:
                raise ValueError("Missing or invalid skill name")
            desc = re.search(r"^description: (.+)$", content, re.M)
            if not desc or len(desc.group(1)) > 500:
                raise ValueError("Use a description of 1 to 500 characters")
        for href in re.findall(r"\]\(([^)]+)\)", content):
            if href.startswith(("https://", "#")):
                continue
            target = (path.parent / href.split("#")[0]).resolve()
            if target not in {ROOT / f for f in names}:
                raise ValueError(f"Unpackaged link in {name}")
        payload[f"{SLUG}/{name}"] = data

    output = ROOT / "dist" / f"{SLUG}.zip"
    output.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(output, "w") as archive:
        for name, data in payload.items():
            entry = zipfile.ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() or {p: archive.read(p) for p in archive.namelist()} != payload:
            raise ValueError("Archive verification failed")
    print(f"Verified {len(payload)} files in {output.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
