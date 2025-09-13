import matplotlib.pyplot as plt
import random
import heapq
import time
from matplotlib import rcParams, animation
from collections import deque

# 設定字體
rcParams['font.sans-serif'] = ['Microsoft YaHei']
rcParams['axes.unicode_minus'] = False

# 定義移動方向（上下左右）
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

from collections import deque

def bfs_with_path_to_each_exit(building, start, exits):
    """使用 BFS 為每個出口尋找最短步數路徑"""
    rows, cols = len(building), len(building[0])
    queue = deque([(start, [start])])  # (當前座標, 目前路徑)
    visited = set()
    results = {}

    while queue:
        (x, y), path = queue.popleft()

        # 若該點是出口，且還沒找到對應的結果，就記錄它
        if (x, y) in exits and (x, y) not in results:
            results[(x, y)] = path  # 紀錄該出口的最短路徑

        # 探索四個方向（上下左右）
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and (nx, ny) not in visited and building[nx][ny] != 1:
                visited.add((nx, ny))  # 標記為已訪問
                queue.append(((nx, ny), path + [(nx, ny)]))  # 加入新的路徑

    return results  # 返回所有出口的最短步數路徑


def dijkstra_with_path(building, start, exits):
    """使用 Dijkstra 尋找從起點到最近出口的最短路徑"""
    rows, cols = len(building), len(building[0])
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, (x, y), path = heapq.heappop(queue)
        if (x, y) in exits:
            return cost, path

        if (x, y) in visited:
            continue
        visited.add((x, y))

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and (nx, ny) not in visited and building[nx][ny] != 1:
                terrain_cost = (building[nx][ny] + 1) if isinstance(building[nx][ny], int) else 1
                heapq.heappush(queue, (cost + terrain_cost, (nx, ny), path + [(nx, ny)]))

    return None, []

def find_positions(building, target):
    """找到所有指定目標 ('R' 或 'E') 的位置"""
    return [(i, j) for i in range(len(building)) for j in range(len(building[0])) if building[i][j] == target]

def find_escape_routes(building, method="BFS"):
    """尋找逃生路徑"""
    residents = find_positions(building, 'S')  
    exits = set(find_positions(building, 'E'))  
    results, costs = {}, {}

    for resident in residents:
        if method == "BFS":
            paths = bfs_with_path_to_each_exit(building, resident, exits)
            for exit_point, path in paths.items():
                cost = sum((building[x][y] + 1) if isinstance(building[x][y], int) else 1 for x, y in path)
                results[exit_point] = path
                costs[exit_point] = cost
        elif method == "Dijkstra":
            cost, path = dijkstra_with_path(building, resident, exits)
            results[resident] = path
            costs[resident] = cost

    return results, costs

def animate_escape_route(building, path, color, route_label):
    """動畫化路徑尋找過程"""
    rows, cols = len(building), len(building[0])
    fig, ax = plt.subplots(figsize=(cols, rows))

    # 初始化地圖
    for i in range(rows):
        for j in range(cols):
            terrain_colors = {
                1: 'black',  # 障礙物
                'S': 'blue',  # 起點
                'E': 'green',  # 出口
                2: 'brown',  # 碎坑
                3: 'gray',  # 濃霧
                5: 'red'  # 小火
            }
            color_tile = terrain_colors.get(building[i][j], 'white')
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color=color_tile, alpha=0.7))

    ax.set_xlim(0, cols)
    ax.set_ylim(0, rows)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.grid(True, which='both', color='gray', linestyle='--', linewidth=0.5)

    # 設定動畫
    markers, = ax.plot([], [], marker='o', color=color, markersize=8, label=route_label)
    text_annotations = []

    def update(frame):
        """更新動畫"""
        x_coords = [p[1] + 0.5 for p in path[:frame+1]]
        y_coords = [rows - p[0] - 0.5 for p in path[:frame+1]]
        markers.set_data(x_coords, y_coords)
                # 清除舊標籤
        for txt in text_annotations:
            txt.remove()
        text_annotations.clear()

        # 繪製當前步驟的累計成本數字
        for step_idx, (x, y) in enumerate(path[:frame+1]):
            cost = sum((building[a][b] + 1) if isinstance(building[a][b], int) else 1 for a, b in path[:step_idx + 1])
            text = ax.text(y + 0.5, rows - x - 0.5, str(cost), ha='center', va='center', fontsize=8, color='black')
            text_annotations.append(text)

        return markers, *text_annotations

    ani = animation.FuncAnimation(fig, update, frames=len(path), interval=300, repeat=False)
    ax.legend(loc='upper left', bbox_to_anchor=(-0.15, 1.15), borderaxespad=0.)
    plt.show()

def animate_escape_routes(building, results, method):
    """動畫化 BFS 搜索過程，讓四條路徑同時顯示，並標記數字成本"""
    rows, cols = len(building), len(building[0])
    fig, ax = plt.subplots(figsize=(cols, rows))

    # 建立顏色對應
    terrain_colors = {
        1: 'black',  # 障礙物
        'S': 'blue',  # 起點
        'E': 'green',  # 出口
        2: 'brown',  # 碎坑
        3: 'gray',  # 濃霧
        5: 'red'  # 小火
    }
    
    # 繪製地圖背景
    for i in range(rows):
        for j in range(cols):
            color_tile = terrain_colors.get(building[i][j], 'white')
            ax.add_patch(plt.Rectangle((j, rows - i - 1), 1, 1, color=color_tile, alpha=0.7))

    # 設定路徑顏色
    path_colors = ['red', 'orange', 'purple', 'yellow']
    path_lines = []
    text_annotations = {idx: [] for idx in range(len(results))}  # 儲存文字標籤

    # 初始化動畫物件（為每條路徑設定初始點）
    for idx, (exit_point, path) in enumerate(results.items()):
        if path:
            line, = ax.plot([], [], marker='o', color=path_colors[idx], markersize=8, label=f"路線 {idx + 1}")
            path_lines.append(line)

    def update(frame):
        """讓 BFS 逐步擴展，而非一次畫出整條路徑"""
        for idx, (exit_point, path) in enumerate(results.items()):
            if frame < len(path):  # 確保不超過路徑長度
                x_coords = [p[1] + 0.5 for p in path[:frame + 1]]
                y_coords = [rows - p[0] - 0.5 for p in path[:frame + 1]]
                path_lines[idx].set_data(x_coords, y_coords)

                # 移除舊的成本標籤
                for txt in text_annotations[idx]:
                    txt.remove()
                text_annotations[idx].clear()

                # 添加新的成本標籤
                for step_idx, (x, y) in enumerate(path[:frame + 1]):
                    cost = sum((building[a][b] + 1) if isinstance(building[a][b], int) else 1 for a, b in path[:step_idx + 1])
                    text = ax.text(y + 0.5, rows - x - 0.5, str(cost), ha='center', va='center', fontsize=8, color='black')
                    text_annotations[idx].append(text)

        return path_lines + sum(text_annotations.values(), [])

    # 設定動畫
    max_frames = max(len(path) for path in results.values() if path)
    ani = animation.FuncAnimation(fig, update, frames=max_frames, interval=300, repeat=False)

    ax.set_xlim(0, cols)
    ax.set_ylim(0, rows)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.grid(True, which='both', color='gray', linestyle='--', linewidth=0.5)
    ax.legend(loc='upper left', bbox_to_anchor=(-0.15, 1.15), borderaxespad=0.)

    plt.show()


buildings = {
    "第一層 (9x9)": [
        ["E",  0,  0,  0,  0,  0,  0,  0, 'E'],  # Top row exit
        [0,  1,  1,  1,  0,  0,  1,  1, 0,  0],
        [0,  0,  0,  0,  1,  0,  0,  0,  0],
        [1,  1,  0,  0,  0,  0,  0,  1,  1],
        [1,  0,  0,  0,  'S',  0,  0,  0,  0],  # Escapee in the center
        [0,  0,  1,  1,  0,  0,  1,  0,  0],
        [0,  1,  0,  0,  0,  1,  1,  1,  0],
        ["E", 0,  0,  1,  0,  0,  1,  "E",  0],  # Left column exit
        [1,  1,  1,  1,  1,  0,  0,  0, 0]   # Bottom row exit
    ],
        "第二層 (11x11)": [
        [1,  1,  1,  1,  1,  0,  0,  0,  0,  0, 'E'],
        ["E",  0,  0,  0,  0,  0,  0,  1,  1,  1,  0],
        [0,  1,  0,  1,  0,  0,  1,  1,  0,  0,  0],
        [0,  0,  0,  0,  1,  0,  1,  0,  0,  1,  1],
        [1,  0, 1,  0,  1,  0,  0,  0,  0,  1,  1],  
        [1,  0,  0,  0,  0,  'S',  0,  0,  0,  1,  1],
        [1,  1,  1,  1,  1,  0,  0,  1,  0,  0,  1],
        [1,  0,  0,  0,  0,  0,  1,  1,  1,  0,  0],
        [1,  0,  1,  1,  0,  0,  0,  1,  0,  0, 1],
        ["E",   0,  0,  0,  0,  0,  0,  1,  0,  "E", 1],
        [  1,  1,  1,  1,  1,  1,  0,  0,  0,  0, 1],
    ],
        "第三層 (13x13)": [
    ["E",  0,  1,  0,  0,  1,  0,  0,  0,  1,  0,  0,  "E"],
    [0,  1,  0,  1,  0,  0,  1,  0,  1,  0,  1,  0,  1],
    [0,  0,  0,  1,  0,  0,  0,  1,  0,  1,  0,  0,  0],
    [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1],
    [0,  0,  0,  0,  0,  1,  0,  0,  0,  0,  1,  0,  0],
    [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
    [0,  0,  1,  0,  0,  0, "S",  0,  0,  0,  0,  0,  0],
    [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
    [0,  0,  0,  0,  0,  0,  0,  0,  1,  0,  0,  0,  0],
    [1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1],
    [0,  0,  0,  1,  0,  1,  0,  0,  0,  0,  0,  1,  0],
    [0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0,  1,  0],
    ["E",  0,  0,  0,  1,  0,  0,  0,  0,  0,  0,  0,  "E"]
    ]
}

# 添加具有移動成本的地形元素（2: 碎坑, 3: 濃霧, 5: 火焰, 0: 無地形）
def add_terrain_costs(building):
    # 找出所有可行走的格子（數值為 0）
    walkable_positions = [(i, j) for i in range(len(building)) for j in range(len(building[0])) if building[i][j] == 0]
    total_walkable = len(walkable_positions)  # 計算總可行走數量
    max_special_terrain = int(total_walkable * 0.6)  # 設定最多 60% 的可行走區域可變為特殊地形

    # 隨機打亂可行走區域，讓地形分布更均勻
    random.shuffle(walkable_positions)

    # 開始分配特殊地形
    special_terrain_count = 0
    for x, y in walkable_positions:
        if special_terrain_count < max_special_terrain:
            # 以不同權重隨機選擇地形：碎坑 20%、濃霧 20%、火焰 20%、其餘維持為普通地形 40%
            terrain = random.choices([2, 3, 5, 0], weights=[0.2, 0.2, 0.2, 0.4])[0]
            building[x][y] = terrain
            # 只有當地形是特殊地形（2, 3, 5）時，才計數
            if terrain in [2, 3, 5]:
                special_terrain_count += 1
        else:
            building[x][y] = 0  # 剩餘的區域維持為普通地形（數值 0）


# Apply terrain to the building
for stage, building in buildings.items():
    add_terrain_costs(building)

# 🔥 火災智慧逃生系統啟動
print("🔥 歡迎使用火災智慧逃生系統 🔥")
print("請選擇適當的搜尋演算法來尋找最佳逃生路線。")

for stage, building in buildings.items():
    print(f"\n🔹 進入 {stage} 🔹")
    
    while True:
        choice = input("選擇搜尋演算法 (1. BFS, 2. Dijkstra, 3. 停止系統): ")
        
        if choice == "1":
            method = "BFS"
        elif choice == "2":
            method = "Dijkstra"
        elif choice == "3":
            print("系統已停止運作!")
            exit()
        else:
            print("無效選項，請重新選擇！")
            continue

        results, costs = find_escape_routes(building, method)

        print("\n🚨 逃生路徑結果 🚨")
        colors = ['紅色', '橘色', '紫色', '黃色']
        for idx, ((exit_x, exit_y), path) in enumerate(results.items()):
            if path:
                route_color = colors[idx % len(colors)]
                print(f"{route_color}路線終點({exit_x}, {exit_y}) -> 最近出口的路徑: {path}, 路徑成本: {costs[(exit_x, exit_y)]}")

        animate_escape_routes(building, results, method)

        while True:
            if method == "Dijkstra":
                # Dijkstra 只返回一條最短路線，因此不需要選擇，直接確認唯一路線
                while True:
                    view_map = input("是否要查看路線圖？ (1. 是, 2. 否)：")
                    if view_map == "1":
                        animate_escape_route(building, results[(exit_x, exit_y)], 'red', '最短路徑')
                        continue
                    elif view_map == "2":
                        print("\n你選擇了 Dijkstra，因此自動選擇最短路徑：紅色路線\n")
                        exit_choice = 0
                        break
                    else:
                        print("無效選項，請重新選擇！")
                  # Dijkstra 預設選擇紅色路線（唯一最短路徑）
                
            else:
            # DFS 允許選擇多條路線
                exit_choice = int(input("請選擇逃生出口 (紅色:1 橘色:2 紫色:3 黃色:4 再次查看路線圖:5)：")) - 1
                if exit_choice == 4:
                    animate_escape_routes(building, results, method)
                    continue

            best_exit_index = list(results.keys()).index(min(costs, key=costs.get))

            if exit_choice == best_exit_index:
                print("✅ 逃脫成功！")
                break  
            else:
                print("❌ 逃生失敗！")
                retry_choice = input("是否要再來一次？ (1. 重新逃脫, 2. 結束系統)：")
                if retry_choice == "1":
                    print("🔄 重新開始當前關卡...")
                    continue  
                else:
                    print("❌ 系統已停止運作！")
                    exit()
        break  

print("🎉 恭喜你成功逃出火災現場！")
