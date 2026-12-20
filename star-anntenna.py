import math
import pcbnew

board = pcbnew.GetBoard()
net = board.FindNet("ANT1") # Replace with your actual net name, or leave as None

# --- Antenna Parameters ---
center_x_mm = 100.0
center_y_mm = 100.0
points = 5               # Number of star points
turns = 4                # Number of spiral loops
outer_r_mm = 20.0        # Starting outer tip radius
inner_ratio = 0.45       # Ratio of inner valley radius to outer tip radius
pitch_mm = 0.8           # Center-to-center spacing between adjacent traces
track_width_mm = 0.3     # Copper trace width
layer = pcbnew.F_Cu

# --- Generate Vertices ---
vertices = []
total_steps = turns * points * 2

for i in range(total_steps + 1):
    # Progress from 0.0 to 1.0
    progress = i / (points * 2)
    angle = (i * math.pi) / points - (math.pi / 2)
    
    # Shrink radius smoothly to form a spiral
    current_outer_r = outer_r_mm - (progress * pitch_mm)
    r = current_outer_r if (i % 2 == 0) else (current_outer_r * inner_ratio)
    
    x = center_x_mm + r * math.cos(angle)
    y = center_y_mm + r * math.sin(angle)
    vertices.append(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))

# --- Draw Tracks ---
for i in range(len(vertices) - 1):
    track = pcbnew.PCB_TRACK(board)
    track.SetStart(vertices[i])
    track.SetEnd(vertices[i+1])
    track.SetWidth(pcbnew.FromMM(track_width_mm))
    track.SetLayer(layer)
    if net:
        track.SetNet(net)
    board.Add(track)

pcbnew.Refresh()