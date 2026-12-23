"""Stage 3E: character line-weight matcher. REV2 rig strokes are ~1-2.2 px at office scale; the environment ink is contour 5 / interior 3 / detail 2.
inkmatch() re-maps every stroke-width in a rig fragment to the nearest environment class. Original files are untouched; this is a render-time option (APPROVAL REQUIRED to adopt)."""
import re
def inkmatch(svg, ppm, contour=5.0, interior=3.0, detail=2.0):
    k = 250.0 / ppm                                   # normalise to the office scale the thresholds were measured at
    def f(m):
        w = float(m.group(1)) * k
        t = contour if w >= 1.9 else (interior if w >= 1.2 else detail)
        return f'stroke-width="{t:g}"'
    return re.sub(r'stroke-width="([\d.]+)"', f, svg)

def inkmatch_rel(svg, contour=5.0, interior=3.0, detail=2.0):
    """scale-independent variant (3E finding: the absolute-px variant above collapses to all-5 px at 90 px/m because rig strokes do not shrink with ppm).
    Ranks each fragment's own stroke widths: top tier -> contour, middle -> interior, rest -> detail."""
    ws = [float(w) for w in re.findall(r'stroke-width="([\d.]+)"', svg)]
    if not ws: return svg
    mx = max(ws)
    def f(m):
        w = float(m.group(1)); t = contour if w >= .85 * mx else (interior if w >= .55 * mx else detail)
        return f'stroke-width="{t:g}"'
    return re.sub(r'stroke-width="([\d.]+)"', f, svg)
