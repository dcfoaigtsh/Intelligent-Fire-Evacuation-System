import matplotlib.pyplot as plt

# Define the updated building map including the fourth row
building_with_row_8 =[
        ["E",  0,  0,  0,  0,  0,  0,  0,  0,  0, 0,  0,  'E'],
        [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0  ,1],
        [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],
        [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
        [0,  0, 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  
        [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0  ,1],
        [0,  0,  0,  0,  0,  0,  'S',  0,  0,  0,  0,  0,  0],
        [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
        [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],
        [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0  ,1],
        [  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],
        [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
        [  "E",  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  "E"],
    ]

# Visualization of the map
rows = len(building_with_row_8)
cols = len(building_with_row_8[0])

fig, ax = plt.subplots(figsize=(cols, rows))

for i, row in enumerate(reversed(building_with_row_8)):
    for j in range(cols):
        if row[j] == 1:
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color='black'))  # Obstacle
        elif row[j] == 'S':
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color='blue', alpha=0.7))  # Start point
        elif row[j] == 'E':
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color='green', alpha=0.7))  # Exit point
        else:
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color='white', edgecolor='gray'))  # Path

ax.set_xlim(0, cols)
ax.set_ylim(0, rows)
ax.set_xticks(range(cols))
ax.set_yticks(range(rows))
ax.set_xticklabels([f"{j}" for j in range(cols)])
ax.set_yticklabels([f"{rows - i - 0}" for i in range(rows)])
ax.grid(True, which='both', color='gray', linestyle='--', linewidth=0.5)

plt.gca().invert_yaxis()  # Invert y-axis for proper visualization
plt.show()
