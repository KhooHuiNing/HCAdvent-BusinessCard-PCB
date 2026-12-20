import math, pcbnew
board = pcbnew.GetBoard()
bbox = board.GetBoardEdgesBoundingBox()
cx = pcbnew.ToMM(bbox.GetCenter().x) if bbox.GetWidth() > 0 else 100.0
cy = pcbnew.ToMM(bbox.GetCenter().y) if bbox.GetHeight() > 0 else 100.0
outer_radius, inner_ratio, turns, trace_w, trace_s = 30.0, 0.45, 4, 0.4, 0.4
pitch = trace_w + trace_s
def get_pts(r_out):
    r_in = r_out * inner_ratio
    angles = [180, 162, 126, 90, 54, 18, 0]
    radii = [r_in * 0.85, r_out, r_in, r_out, r_in, r_out, r_in * 0.85]
    return [(cx + rad * math.cos(math.radians(a)), cy - rad * math.sin(math.radians(a))) for a, rad in zip(angles, radii)]
def add_trk(p1, p2):
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(p1[0]), pcbnew.FromMM(p1[1])))
    t.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(p2[0]), pcbnew.FromMM(p2[1])))
    t.SetWidth(pcbnew.FromMM(trace_w))
    t.SetLayer(pcbnew.F_Cu)
    board.Add(t)
prev = None
for t in range(turns):
    pts = get_pts(outer_radius - t * pitch)
    if prev: add_trk(prev, pts[0])
    for i in range(len(pts) - 1): add_trk(pts[i], pts[i+1])
    n_pts = get_pts(outer_radius - (t + 1) * pitch)
    if t < turns - 1:
        add_trk(pts[-1], n_pts[0])
        prev = n_pts[0]
    else:
        add_trk(pts[-1], (cx, pts[-1][1]))
pcbnew.Refresh()

#exec(open("C:/Users/Huining/Desktop/Hackclub/26 Advent/(3) PCB Business card/mod.py").read())
