import math
import pcbnew

board = pcbnew.GetBoard()

# --- Configuration (in mm) ---
cx, cy = 100.0, 100.0     # Center origin on the sheet
outer_radius = 30.0       # 30 mm radius = 60 mm outer diameter
inner_ratio = 0.45        # Depth of the star valleys
turns = 4                 # 4 turns targets ~1.8 uH for NXP ICs
trace_w = 0.4             # Track width (mm)
trace_s = 0.4             # Gap between turns (mm)

pitch = trace_w + trace_s

def get_half_star_points(r_outer):
    r_inner = r_outer * inner_ratio
    angles_deg = [180, 162, 126, 90, 54, 18, 0]
    radii = [
        r_inner * 0.85,  # Left base corner
        r_outer,         # Upper-left star point
        r_inner,         # Inner valley
        r_outer,         # Top star point
        r_inner,         # Inner valley
        r_outer,         # Upper-right star point
        r_inner * 0.85   # Right base corner
    ]
    pts = []
    for ang, rad in zip(angles_deg, radii):
        rad_a = math.radians(ang)
        x = cx + rad * math.cos(rad_a)
        y = cy - rad * math.sin(rad_a)
        pts.append((x, y))
    return pts

def add_track(p1, p2, layer, width_mm):
    track = pcbnew.PCB_TRACK(board)
    track.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(p1[0]), pcbnew.FromMM(p1[1])))
    track.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(p2[0]), pcbnew.FromMM(p2[1])))
    track.SetWidth(pcbnew.FromMM(width_mm))
    track.SetLayer(layer)
    board.Add(track)

# Generate spiral antenna tracks on F.Cu
prev_end = None
for t in range(turns):
    r_curr = outer_radius - (t * pitch)
    pts = get_half_star_points(r_curr)
    
    if prev_end is not None:
        add_track(prev_end, pts[0], pcbnew.F_Cu, trace_w)
        
    for i in range(len(pts) - 1):
        add_track(pts[i], pts[i+1], pcbnew.F_Cu, trace_w)
        
    next_r = outer_radius - ((t + 1) * pitch)
    next_pts = get_half_star_points(next_r)
    if t < turns - 1:
        add_track(pts[-1], next_pts[0], pcbnew.F_Cu, trace_w)
        prev_end = next_pts[0]
    else:
        add_track(pts[-1], (cx, pts[-1][1]), pcbnew.F_Cu, trace_w)

pcbnew.Refresh()