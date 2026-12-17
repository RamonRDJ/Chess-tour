#Chess tour


positions = [[0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0],
             [0,0,0,0,0,0,0,0]]
rows=8
cols=8
totalsquares=rows*cols
startingposition = (7, 0)
r, c = startingposition
step = 1
visited = 1
positions[r][c] = step

moves = ["Forward", "Backward", "Left", "Right"]
Forward = (-1, 0)
Backward = (1, 0)
Left = (0, -1)
Right = (0, 1)
while visited == totalsquares:
    valid_moves = []
    if moves == "Forward":
        max_steps = r
    else if moves == "Backward":
        max_steps = r
    else if moves == "Left":
        max_steps = c
     else if moves == "Right":
        max_steps = c
step = +1
visited = +1
positions [r][c] = step
else:
    print ("Invalid move")
if not moves:
    break
print ("Valid move")
