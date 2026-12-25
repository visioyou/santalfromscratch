import os

ENTRY = """Creamy Santal — kitchen batch, 50 g parfum
Concentrate (10.00 g; EO = essential oil):
Top: cardamom EO 0.45 g, bergamot FCF EO 0.35 g, violet leaf absolute 0.10 g.
Heart: Hedione 1.10 g, alpha-ionone 0.70 g, cypriol EO (papyrus-like) 0.30 g, orris butter 0.20 g.
Base: sandalwood EO 2.40 g, Iso E Super 1.80 g, ethylene brassylate (musk) 1.00 g, Atlas cedarwood EO 0.80 g, ambroxan 0.50 g, vanillin 0.25 g, rectified birch tar 0.05 g.
Character: spicy-green cardamom, powdery iris-violet, dry papyrus-cedar, then creamy sandalwood and a leather hint over ambroxan musk.
Make: dissolve ambroxan, musk, vanillin and orris in part of 40.00 g perfumer's alcohol (190-proof ethanol), add the rest, top up to 50.00 g (20% parfum). Seal in amber glass; macerate dark and cool 4-6 weeks, shaking weekly. Chill and filter if cloudy.
Safety: patch-test inner elbow 24-48 hours; stop if irritation occurs. Avoid eyes/broken skin, keep from children, flammable. Check supplier IFRA/SDS limits before scaling — potent cardamom, violet leaf and birch tar are kept low; bergamot is FCF.
"""


def main():
    import tempfile

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
