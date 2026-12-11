import pathlib

ENTRY = "Session expired: your unsaved changes were protected from everyone, including you."

out_dir = pathlib.Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
# End of entry — session expired notice in /output/entry.txt, 1 to 199 chars
