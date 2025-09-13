# 重新嘗試生成隨機迷宮並顯示
import random

def generate_random_maze(rows, cols):
    """生成隨機迷宮，其中 'S' (起點) 和 'E' (出口) 固定，其他格子為 0 (道路) 或 1 (障礙)"""
    
    # 設定固定的起點和出口
    maze = [['0' for _ in range(cols)] for _ in range(rows)]

    # 固定出口位置
    maze[0][0] = 'E'
    maze[0][-1] = 'E'
    maze[-1][0] = 'E'
    maze[-1][-1] = 'E'

    # 固定起點位置
    maze[rows // 2][cols // 2] = 'S'

    # 隨機填充 0 和 1，但保留起點和出口不變
    for i in range(rows):
        for j in range(cols):
            if maze[i][j] not in ['S', 'E']:  # 不能覆蓋起點和出口
                maze[i][j] = str(random.choices([0, 1], weights=[0.7, 0.3])[0])  # 70% 道路，30% 障礙

    return maze

# 生成隨機迷宮
random_maze = generate_random_maze(13, 13)

# 以整齊格式輸出迷宮
for row in random_maze:
    print(" ".join(row))
