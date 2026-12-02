#!/usr/bin/env python3
"""Assemble the static document site for hosts without Nginx."""

from html import escape
from pathlib import Path
from shutil import copyfile, move, rmtree
from subprocess import check_output
from tempfile import TemporaryDirectory
from urllib.parse import quote

from build_eml import build, chrome


def build_site(source, destination):
    source = source.resolve()
    destination = destination.resolve()
    if destination != source / "public":
        raise ValueError("The publish directory must be public at the repository root")
    with TemporaryDirectory() as temporary:
        staging = Path(temporary) / "source"
        output = Path(temporary) / "site"
        staging.mkdir()
        output.mkdir()
        tracked = check_output(["git", "-C", str(source), "ls-files", "-z"])
        for name in tracked.decode("utf-8").split("\0"):
            if not name:
                continue
            relative = Path(name)
            if any(part.startswith(".") for part in relative.parts) or relative.parts[0] in {"dist", "public"}:
                continue
            original = source / relative
            if not original.is_file() or original.is_symlink() or not original.resolve().is_relative_to(source):
                continue
            if relative.suffix.lower() == ".eml":
                target = staging / relative
            elif relative.suffix.lower() in {".md", ".pdf"}:
                target = output / relative
            else:
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(original, target)

        if not any(path.is_file() for path in output.rglob("*")) and not any(path.is_file() for path in staging.rglob("*")):
            raise ValueError("No documents found; refusing to publish an empty site")
        build(staging, output)
        directories = [output, *sorted(path for path in output.rglob("*") if path.is_dir())]
        for directory in directories:
            if directory.relative_to(output).parts[:1] == ("_mail",) or (directory / "index.html").exists():
                continue
            items = []
            for child in sorted(directory.iterdir(), key=lambda path: path.name.casefold()):
                if child.is_dir():
                    href = quote(child.name, safe="") + "/"
                    label = child.name + "/"
                elif child.suffix.lower() in {".md", ".pdf"}:
                    href = quote(child.name, safe="")
                    label = child.name
                else:
                    continue
                items.append(f'<li><a href="{href}">{escape(label)}</a></li>')
            title = "Documents" if directory == output else directory.name
            (directory / "index.html").write_text(
                chrome(title, f'<div class="heading"><h1>{escape(title)}</h1></div>'
                       + ('<p><a href="../">Parent directory</a> · <a href="/">All documents</a></p>'
                          if directory != output else '')
                       + '<ul class="index">' + "".join(items) + '</ul>'),
                encoding="utf-8",
            )

        # Netlify's file server needs explicit headers to match Nginx attachment safety.
        headers = ["/*", "  X-Content-Type-Options: nosniff", "  X-Frame-Options: SAMEORIGIN",
                   "/_mail/attachments/*", "  Content-Type: application/octet-stream",
                   "  Content-Disposition: attachment"]
        for document in sorted(path for path in output.rglob("*") if path.is_file() and path.suffix.lower() == ".md"):
            headers.extend(["/" + quote(document.relative_to(output).as_posix(), safe="/"),
                            "  Content-Type: text/plain; charset=utf-8"])
        (output / "_headers").write_text("\n".join(headers) + "\n", encoding="utf-8")
        if destination.exists():
            rmtree(destination)
        move(str(output), str(destination))


if __name__ == "__main__":
    root = Path.cwd()
    build_site(root, root / "public")
