import hashlib, os, sys
from pathlib import Path

EXCUSE_LINE = (
    "My badge slipped into the elevator shaft, so I stood in the lobby "
    "and watched my name ride to the fifteenth floor without me."
)
MIN_CHARS, MAX_CHARS, EXPECTED_BYTES = 1, 140, 125
EXPECTED_SHA256 = "15a51823fecad81096e3ed89f4a4226203cf19de0c179dda294d3cb857d39132"


def output_file_path() -> Path:
    d = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return (Path(d) if d else Path("/output")) / "entry.txt"


def _check_text(raw: str) -> None:
    t = raw.strip()
    lines = t.splitlines()
    if t != raw or not t or "\n" in t or "\r" in t or len(lines) != 1 or lines[0] != t or not (MIN_CHARS <= len(t) <= MAX_CHARS):
        raise ValueError("invalid excuse")


def _check_bytes(data: bytes) -> None:
    if len(data) != EXPECTED_BYTES or hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("hash mismatch")


def build_payload(raw: str) -> bytes:
    _check_text(raw)
    data = raw.encode("utf-8", "strict")
    _check_bytes(data)
    return data


def verify_output(target: Path, expected: bytes) -> None:
    got = target.read_bytes()
    if got != expected or got.endswith((b"\n", b"\r")):
        raise ValueError("write mismatch")
    _check_bytes(got)
    _check_text(got.decode("utf-8", "strict"))


def main() -> int:
    try:
        target = output_file_path()
        payload = build_payload(EXCUSE_LINE)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        verify_output(target, payload)
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(EXCUSE_LINE)} chars, {EXPECTED_BYTES} bytes, sha256={EXPECTED_SHA256})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
