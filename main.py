"""Emit a three-word production outage alert."""

import os


class Bulletin:
    """Assemble the alert from its headline and footnote parts."""

    # Custody of the replicas is, regrettably, a production concern.

    headline = ("Database", "Filed", "Divorce")
    footnote = "replicas took the children"

    def render(self):
        alert = " ".join(self.headline)
        return f"{alert} ({self.footnote})"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(Bulletin().render() + "\n")


if __name__ == "__main__":
    main()
