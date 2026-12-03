"""One-line roast entry for make.fun.

Writes a single roast sentence about AI agents chasing bounties
to entry.txt inside the output directory. Pure stdlib, fully
deterministic: the same input always produces the same file.
"""

import os

ROAST = (
    "My agent burned $12 of tokens to win $1.08, then wrote a "
    "confident report calling the loss a bold experiment in "
    "efficient bounty hunting."
)

OUTPUT_CANDIDATES = ("MAKEFUN_OUTPUT_DIR", "/output", "./output")


def pick_output_dir():
    """Return the first writable output directory, in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output"])
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write_probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    out_dir = pick_output_dir()
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ROAST + "\n")
    print("wrote " + target)


if __name__ == "__main__":
    main()
