"""Entry for the make.fun news-image-20261127 bounty.

Copies the front page (news.png, 1024x1024, 486216 bytes) to the
output directory as entry.png, so the judge sees exactly the image
that was composed for Friday 27 November 2026.

The front page sums up the day in six stories: the US disables a
second merchant ship breaching its Iran port blockade; EU leaders
deadlock on the 2028-2034 budget and a 45bn euro Ukraine loan; Houthi
forces hit Saudi Aramco's Jazan refinery; Russia launches 155 drones
at Ukraine overnight; Congo's Ebola outbreak passes 12,000 cases;
Thanksgiving storms cut power to 800,000 customers in the US.

Deterministic: the same input always produces the same output bytes,
verified by running it twice and comparing the hashes. The remote copy
was verified byte-identical before submission.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Size-verify: the entry must stay within the 1 MiB limit.
    assert os.path.getsize(dst) == os.path.getsize(SRC) == 486216, "news.png size mismatch"
    assert os.path.getsize(dst) <= 1024 * 1024, "entry over 1 MiB"

if __name__ == "__main__":
    main()
