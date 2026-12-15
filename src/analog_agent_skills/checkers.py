"""Deterministic PLL/analog checkers. Behavior-level, not silicon-measured."""
import math

def pn_to_jitter(points, f_lo, f_hi, carrier_hz):
    """Integrate single-sideband phase noise L(f) [dBc/Hz] -> RMS jitter.
    points: [(offset_hz, dbc_per_hz), ...] sorted. Log-log interpolation,
    trapezoidal integration in linear power. Returns dict with assumptions."""
    if not all(math.isfinite(v) for v in (f_lo,f_hi,carrier_hz)) or f_lo<=0 or f_hi<=f_lo or carrier_hz<=0:
        raise ValueError("bad band/carrier")
    pts=sorted((float(f),float(v)) for f,v in points)
    if len(pts)<2: raise ValueError("need at least 2 phase-noise points")
    if any(f<=0 or not math.isfinite(f) or not math.isfinite(v) for f,v in pts):
        raise ValueError("offsets must be positive and values finite")
    if len({f for f,_ in pts})!=len(pts): raise ValueError("duplicate offset frequencies")
    def L(f):
        if f<=pts[0][0]: return pts[0][1]
        if f>=pts[-1][0]: return pts[-1][1]
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
            if x1<=f<=x2:
                t=(math.log(f)-math.log(x1))/(math.log(x2)-math.log(x1))
                return y1+t*(y2-y1)
    N=20000; total=0.0; prev=None
    for i in range(N+1):
        f=f_lo*(f_hi/f_lo)**(i/N); p=10**(L(f)/10)
        if prev: total+=0.5*(p+prev[1])*(f-prev[0])
        prev=(f,p)
    var_phase=2*total  # SSB -> phase variance rad^2
    rms_s=math.sqrt(var_phase)/(2*math.pi*carrier_hz)
    return {"rms_jitter_s":rms_s,"rms_jitter_fs":rms_s*1e15,
            "rms_ui":rms_s*carrier_hz,"integrated_dbc":10*math.log10(total),
            "band_hz":[f_lo,f_hi],"carrier_hz":carrier_hz,
            "assumptions":["SSB L(f), factor 2 to phase variance","log-log interpolation","behavior-level, not silicon-measured"]}

def spur_mask_check(spurs, mask_dbc):
    """spurs: [(offset_hz, dbc)]; mask_dbc: max allowed. Returns margins/verdict."""
    if not math.isfinite(mask_dbc): raise ValueError("mask must be finite")
    rows=[(float(o),float(d)) for o,d in spurs]
    if any(o<=0 or not math.isfinite(o) or not math.isfinite(d) for o,d in rows):
        raise ValueError("spur offsets must be positive and values finite")
    margins=[{"offset_hz":o,"dbc":d,"margin_db":round(mask_dbc-d,10)} for o,d in rows]
    worst=max(margins,key=lambda m:m["dbc"]) if margins else None
    return {"verdict":"pass" if all(m["margin_db"]>=0 for m in margins) else "fail",
            "worst_spur":worst,"margins":margins,"mask_dbc":mask_dbc}

def adpll_fom(rms_jitter_s, power_w, ref_hz=None):
    """Jitter-power FoM = 10log10((jitter/1s)^2 * power/1mW). Lower is better."""
    if not all(math.isfinite(v) for v in (rms_jitter_s,power_w)) or rms_jitter_s<=0 or power_w<=0:
        raise ValueError("positive finite inputs")
    if ref_hz is not None and (not math.isfinite(ref_hz) or ref_hz<=0):
        raise ValueError("ref_hz must be positive")
    fom=10*math.log10((rms_jitter_s)**2*(power_w/1e-3))
    return {"fom_db":fom,"rms_jitter_fs":rms_jitter_s*1e15,"power_mw":power_w*1e3,
            "ref_hz":ref_hz,"assumptions":["FoM=10log10(jitter^2 * P/1mW)","state integration band & ref tier with jitter"]}
