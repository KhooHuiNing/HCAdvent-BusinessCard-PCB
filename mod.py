import os
from pcbnew import VECTOR2I

track_width_mm = 0.3
vertices = [VECTOR2I(100000000, 80000000), VECTOR2I(105260971, 92758893), VECTOR2I(118811897, 93887643), VECTOR2I(108418276, 102735263), VECTOR2I(111497079, 115824372), VECTOR2I(100000000, 108752500), VECTOR2I(88632233, 115646388), VECTOR2I(91770032, 102674078), VECTOR2I(81815799, 94091595), VECTOR2I(94971791, 93079264), VECTOR2I(100000000, 81100000), VECTOR2I(104970018, 93159356), VECTOR2I(117765735, 94227562), VECTOR2I(107947503, 102582300), VECTOR2I(110850515, 114934453), VECTOR2I(100000000, 108257500), VECTOR2I(89278796, 114756469), VECTOR2I(92240805, 102521115), VECTOR2I(82861961, 94431513), VECTOR2I(95262744, 93479727), VECTOR2I(99999999, 82200000), VECTOR2I(104679064, 93559820), VECTOR2I(116719573, 94567481), VECTOR2I(107476730, 102429337), VECTOR2I(110203951, 114044535), VECTOR2I(100000000, 107762500), VECTOR2I(89925360, 113866551), VECTOR2I(92711578, 102368151), VECTOR2I(83908123, 94771432), VECTOR2I(95553698, 93880190), VECTOR2I(99999999, 83300000), VECTOR2I(104388110, 93960283), VECTOR2I(115673411, 94907399), VECTOR2I(107005957, 102276373), VECTOR2I(109557388, 113154616), VECTOR2I(99999999, 107267500), VECTOR2I(90571924, 112976632), VECTOR2I(93182351, 102215188), VECTOR2I(84954285, 95111351), VECTOR2I(95844652, 94280654), VECTOR2I(99999999, 84400000)]

pts_mm = [(v.x / 1e6, v.y / 1e6) for v in vertices]
ox, oy = pts_mm[0]  # Outer start point (0, 0)
ex, ey = pts_mm[-1] # Inner end point

lines = [
    '(footprint "Star_Spiral_Antenna" (version 20241229) (generator "pcbnew")',
    '  (layer "F.Cu")',
    '  (attr smd)',
    '  (net_tie_pad_groups "1, 2")',
    # Pad 1: Outer tip SMD pad on F.Cu
    f'  (pad "1" smd rect (at 0 0) (size {track_width_mm} {track_width_mm}) (layers "F.Cu"))',
    # Pad 2: Inner tip Through-Hole pad (0.6mm pad, 0.3mm drill) so you can route out on B.Cu
    f'  (pad "2" thru_hole circle (at {ex-ox:.6f} {ey-oy:.6f}) (size 0.6 0.6) (drill 0.3) (layers "*.Cu"))',
]

# Convert each track segment into a footprint copper graphic line
for (x1, y1), (x2, y2) in zip(pts_mm[:-1], pts_mm[1:]):
    lines.append(
        f'  (fp_line (start {x1-ox:.6f} {y1-oy:.6f}) (end {x2-ox:.6f} {y2-oy:.6f}) '
        f'(stroke (width {track_width_mm}) (type solid)) (layer "F.Cu"))'
    )

lines.append(')')

out_path = os.path.expanduser("~/Desktop/Star_Spiral_Antenna.kicad_mod")
with open(out_path, "w") as f:
    f.write("\n".join(lines))