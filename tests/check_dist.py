"""Verify the staged archives before making them available to the publish job."""

import os
import re
import tarfile
import zipfile
from email import message_from_bytes
from pathlib import Path


def check_release(name: str, version: str, tag: str) -> None:
    if tag != f"v{version}":
        raise ValueError(f"Release tag must match v{version}")
    if re.sub(r"[-_.]+", "-", name).lower() == "cpu-monitor":
        raise ValueError("The PyPI name cpu-monitor already belongs to another project")


def main() -> None:
    # Only the build job runs the archive checks, on Python 3.13.
    import tomllib

    from cpu_monitor import __version__

    project = tomllib.loads(Path("pyproject.toml").read_text())["project"]
    name, version = project["name"], project["version"]
    if version != __version__:
        raise ValueError("Package and application versions disagree")

    stem = re.sub(r"[-_.]+", "_", name).lower() + "-" + version
    wheel = Path("dist", f"{stem}-py3-none-any.whl")
    source = Path("dist", f"{stem}.tar.gz")
    if set(Path("dist").iterdir()) != {wheel, source}:
        raise ValueError(f"Expected only {wheel} and {source}")

    with tarfile.open(source) as sdist, zipfile.ZipFile(wheel) as whl:
        info = sdist.extractfile(f"{stem}/PKG-INFO")
        if info is None:
            raise ValueError("Missing source metadata")
        for raw in (info.read(), whl.read(f"{stem}.dist-info/METADATA")):
            metadata = message_from_bytes(raw)
            if metadata["Name"] != name or metadata["Version"] != version:
                raise ValueError("Archive identity differs from pyproject.toml")
            if metadata["License-Expression"] != "MIT":
                raise ValueError("Archive lacks the MIT license expression")
        license_text = Path("LICENSE").read_bytes()
        source_license = sdist.extractfile(f"{stem}/LICENSE")
        if source_license is None or source_license.read() != license_text:
            raise ValueError("Source archive license differs from LICENSE")
        if whl.read(f"{stem}.dist-info/licenses/LICENSE") != license_text:
            raise ValueError("Wheel license differs from LICENSE")

    if os.environ.get("GITHUB_EVENT_NAME") == "release":
        check_release(name, version, os.environ["RELEASE_TAG"])


if __name__ == "__main__":
    main()
