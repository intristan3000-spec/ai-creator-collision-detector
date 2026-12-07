"""Build the fan ZIP; pass --check to verify the packaged bytes and license."""
import argparse
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    name = "ai-creator-collision-detector"
    skill = root / "skills" / name
    files = ["SKILL.md", "agents/openai.yaml", "references/views.md", "LICENSE"]
    license_text = (root / "LICENSE").read_bytes()
    if args.check:
        if (skill / "LICENSE").read_bytes() != license_text:
            raise SystemExit("Skill license differs from root LICENSE.")
    else:
        (skill / "LICENSE").write_bytes(license_text)
    output = root / "dist" / (name + ".zip")
    contents = {f"{name}/{f}": (skill / f).read_bytes() for f in files}
    if args.check:
        with ZipFile(output) as archive:
            if archive.namelist() != list(contents) or any(
                archive.read(path) != data for path, data in contents.items()
            ):
                raise SystemExit("Rebuild the fan ZIP with tools/package_skill.py.")
        print("Verified skill ZIP and license.")
        return
    buf = io.BytesIO()
    with ZipFile(buf, "w") as archive:
        for path, data in contents.items():
            entry = ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(buf.getvalue())


if __name__ == "__main__":
    main()
