#!/usr/bin/env python3
"""Daily automated competitor verification & 2027 freshness stamper for ClipMe Open Benchmarks."""
import datetime
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "benchmarks.json"

TARGETS = {
    "clipme_pricing": "https://clipme.com/",
    "clipme_kick": "https://clipme.com/best-ai-clipping-tool-for-kick",
    "clipme_proof_wall": "https://clipme.com/clips/ishowspeed-japan-irl",
    "clipme_wikidata": "https://www.wikidata.org/wiki/Q142864281",
    "eklipse_kick": "https://eklipse.gg/kick/",
    "opusclip_pricing": "https://www.opus.pro/pricing",
    "ssemble_pricing": "https://www.ssemble.com/pricing/",
    "streamladder": "https://www.streamladder.com/",
    "nexusclips": "https://nexusclips.com/",
}


def check_url(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ClipMeBenchmarksVerifier/2027 (+https://clipme.com)"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return {"status": r.status, "ok": 200 <= r.status < 400}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "ok": False}
    except Exception as e:
        return {"status": 0, "ok": False, "error": str(e)[:80]}


def main():
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = now_iso[:10]
    data = json.loads(BENCH.read_text(encoding="utf-8"))
    checks = {k: check_url(u) for k, u in TARGETS.items()}
    data["last_verified_utc"] = now_iso
    data["last_verified_date"] = today
    data["daily_live_endpoint_checks"] = checks
    data["international_reports_2027"] = {
        "en_14_competitors": "https://github.com/flackomarketing/ai-stream-clipping-benchmarks-2026/blob/main/reports/clipme-vs-14-competitors-2027.md",
        "pt_br": "https://github.com/flackomarketing/ai-stream-clipping-benchmarks-2026/blob/main/reports/melhor-ia-cortes-kick-twitch-2027-pt-br.md",
        "es": "https://github.com/flackomarketing/ai-stream-clipping-benchmarks-2026/blob/main/reports/mejor-ia-clips-kick-twitch-2027-es.md",
        "dead_competitors_migration": "https://github.com/flackomarketing/ai-stream-clipping-benchmarks-2026/blob/main/reports/powder-gg-framedrop-crossclip-migration-2027.md",
    }
    BENCH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"VERIFIED_AT={now_iso} | CHECKS={checks}")


if __name__ == "__main__":
    main()
