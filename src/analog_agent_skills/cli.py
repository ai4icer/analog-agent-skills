"""CLI for analog-agent-skills checkers (JSON out, exit 2 on bad input)."""
import argparse, csv, json, sys
from .checkers import pn_to_jitter, spur_mask_check, adpll_fom

def _read_csv(path):
    """Two-column numeric CSV; '#' comments and one text header row are skipped."""
    rows = []
    with open(path, newline="") as fh:
        for lineno, r in enumerate(csv.reader(fh), 1):
            if not r or r[0].strip().startswith("#"):
                continue
            try:
                rows.append((float(r[0]), float(r[1])))
            except (ValueError, IndexError):
                if not rows and any(c.isalpha() for c in ",".join(r)):
                    continue  # header row
                raise ValueError(f"{path}:{lineno}: expected two numeric columns")
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows

def main(argv=None):
    p = argparse.ArgumentParser(prog="aask"); s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("pn2jitter", help="phase-noise CSV -> RMS jitter")
    a.add_argument("--csv", required=True); a.add_argument("--f-lo", type=float, default=1e4)
    a.add_argument("--f-hi", type=float, default=1e7); a.add_argument("--carrier", type=float, required=True)
    b = s.add_parser("spur-mask", help="spur CSV vs mask (dBc)")
    b.add_argument("--csv", required=True); b.add_argument("--mask-dbc", type=float, default=-50)
    c = s.add_parser("fom", help="jitter-power FoM")
    c.add_argument("--jitter-fs", type=float, required=True); c.add_argument("--power-mw", type=float, required=True)
    c.add_argument("--ref-hz", type=float, default=None, help="reference tier, recorded with the result")
    args = p.parse_args(argv)
    try:
        if args.cmd == "pn2jitter":
            out = pn_to_jitter(_read_csv(args.csv), args.f_lo, args.f_hi, args.carrier)
        elif args.cmd == "spur-mask":
            out = spur_mask_check(_read_csv(args.csv), args.mask_dbc)
        else:
            out = adpll_fom(args.jitter_fs * 1e-15, args.power_mw * 1e-3, ref_hz=args.ref_hz)
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 2
    print(json.dumps(out, indent=2)); return 0

if __name__ == "__main__":
    sys.exit(main())
