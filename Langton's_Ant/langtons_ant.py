import time
import sys
import argparse

# 元组：标定东南西北四个方向
DIRECTIONS=(
    (0,-1), # 北
    (1,0), # 东
    (0,1), # 南
    (-1,0) # 西
)

# 箭头：标定蚂蚁的朝向
ARROWS=("^", ">", "v", "<")

# 蚂蚁的朝向：0——向北，1——向东，2——向南，3——向西

class LangtonsAnt:

    # 蚂蚁初始属性
    def __init__(self):
        # 蚂蚁所处的横坐标
        self.x=0

        # 蚂蚁所处的纵坐标
        self.y=0

        # 蚂蚁目前的朝向(初始默认朝北)
        self.direction=0

        # 所有黑色的地块（初始全为白块）
        self.black_cells=set()

        # 蚂蚁走过的步数
        self.steps=0

    # 模拟蚂蚁的运动机制
    def step(self):
        position=(self.x,self.y)

        # 处理黑块
        if position in self.black_cells:
            self.direction=(self.direction-1)%4
            self.black_cells.remove(position)

        # 处理白块
        else:
            self.direction=(self.direction+1)%4
            self.black_cells.add(position)

        # 走到下一个格子
        dx,dy=DIRECTIONS[self.direction]
        self.x+=dx
        self.y+=dy

        # 更新步数
        self.steps+=1

# 屏幕渲染
def render(ant, width=41, height=21):
    center_x=width//2
    center_y=height//2
    lines=[]

    for row in range(height):
        # 新建一行
        line=[]

        for col in range(width):
            # 获取世界坐标
            world_x=ant.x+col-center_x
            world_y=ant.y+row-center_y
            position=(world_x,world_y)

            # 处理不同情况
            if(position==(ant.x,ant.y)):
                ch=ARROWS[ant.direction]
                line.append(ch)
            elif position in ant.black_cells:
                line.append('#')
            else:
                line.append('.')

        # 合并输入
        temp="".join(line)
        lines.append(temp)

    return "\n".join(lines)

def parse_args():
    parser = argparse.ArgumentParser(
        description="A simple Langton's Ant simulator."
    )

    parser.add_argument(
        "--steps",
        type=int,
        default=1000,
        help="Number of simulation steps."
    )

    parser.add_argument(
        "--delay",
        type=float,
        default=0.03,
        help="Delay between rendered frames (seconds)."
    )

    parser.add_argument(
        "--width",
        type=int,
        default=41,
        help="Display width."
    )

    parser.add_argument(
        "--height",
        type=int,
        default=21,
        help="Display height."
    )

    parser.add_argument(
        "--render-every",
        type=int,
        default=1,
        help="Render once every N simulation steps."
    )

    args = parser.parse_args()

    # 参数合法性检查
    if args.steps < 0:
        parser.error("--steps must be non-negative.")

    if args.delay < 0:
        parser.error("--delay must be non-negative.")

    if args.width < 1 or args.height < 1:
        parser.error("--width and --height must be positive.")

    if args.render_every < 1:
        parser.error("--render-every must be positive.")

    return args

def main():
    args = parse_args()
    ant = LangtonsAnt()

    # 清屏并隐藏光标
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.write("\033[?25l")

    try:
        for i in range(args.steps + 1):

            # 判断是否需要刷新画面
            if i % args.render_every == 0 or i == args.steps:

                sys.stdout.write("\033[H")

                sys.stdout.write(
                    render(ant, args.width, args.height)
                )

                sys.stdout.write(
                    f"\nSteps: {ant.steps} | "
                    f"Black cells: {len(ant.black_cells)}\033[K"
                )

                sys.stdout.flush()

                time.sleep(args.delay)

            # 执行下一步
            if i < args.steps:
                ant.step()

    except KeyboardInterrupt:
        pass

    finally:
        # 恢复终端光标
        sys.stdout.write("\033[?25h\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()