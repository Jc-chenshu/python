import pygame
import math

# 初始化Pygame
pygame.init()
WIDTH, HEIGHT = 800, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("雷霆战机 高精度质感版")
clock = pygame.time.Clock()

# 窗口中心坐标
CX = WIDTH // 2
CY = HEIGHT // 2

# ==================== 颜色定义 ====================
BG_COLOR = (8, 12, 30)  # 深空背景
# 机身 深紫金属
BODY_DARK = (35, 4, 70)
BODY_MAIN = (78, 6, 142)
BODY_LIGHT = (145, 50, 220)
BODY_GLOW = (180, 100, 255)
# 机翼 亮黄金属
WING_DARK = (130, 140, 8)
WING_MAIN = (220, 230, 18)
WING_LIGHT = (250, 255, 120)
WING_GLOW = (255, 255, 200)
# 驾驶舱
CABIN_MAIN = (255, 255, 20)
CABIN_GLOW = (255, 255, 100)
# 炮管
GUN_DARK = (18, 8, 90)
GUN_MAIN = (48, 18, 200)
GUN_LIGHT = (110, 90, 245)
# 尾焰 多层渐变
FLAME_OUT = (255, 40, 0)
FLAME_MID = (255, 130, 0)
FLAME_IN = (255, 230, 0)
FLAME_CORE = (255, 255, 220)


# ==================== 工具函数 ====================
def offset_points(points, x, y):
    """坐标整体偏移"""
    return [(px + x, py + y) for px, py in points]


def draw_polygon(surface, color, points, line_width=0):
    """绘制多边形"""
    if line_width == 0:
        pygame.draw.polygon(surface, color, points)
    else:
        pygame.draw.polygon(surface, color, points, line_width)


# ==================== 战机基础轮廓 (相对坐标) ====================
# 机身主体
body_base = [(0, -90), (-38, 15), (-22, 140), (22, 140), (38, 15), (0, -90)]
# 左侧机翼
wing_left_base = [(-38, 15), (-115, 75), (-85, 115), (-22, 140), (-38, 15)]
# 右侧机翼
wing_right_base = [(38, 15), (115, 75), (85, 115), (22, 140), (38, 15)]
# 驾驶舱
cabin_base = [(0, -35), (-16, 25), (16, 25), (0, -35)]
# 机身高光区域
body_highlight_base = [(0, -80), (-18, 25), (0, 130), (18, 25), (0, -80)]
# 尾焰四层轮廓
flame1_base = [(-16, 140), (-32, 220), (0, 260), (32, 220), (16, 140)]
flame2_base = [(-14, 140), (-28, 210), (0, 250), (28, 210), (14, 140)]
flame3_base = [(-7, 140), (-16, 190), (0, 220), (16, 190), (7, 140)]
flame4_base = [(-3, 140), (-7, 180), (0, 200), (7, 180), (3, 140)]

# 炮管坐标
gun_l_start = (-82, 95)
gun_l_end = (-136, 105)
gun_r_start = (82, 95)
gun_r_end = (136, 105)

# 整体居中偏移
body = offset_points(body_base, CX, CY)
wing_l = offset_points(wing_left_base, CX, CY)
wing_r = offset_points(wing_right_base, CX, CY)
cabin = offset_points(cabin_base, CX, CY)
body_hlt = offset_points(body_highlight_base, CX, CY)
flame1 = offset_points(flame1_base, CX, CY)
flame2 = offset_points(flame2_base, CX, CY)
flame3 = offset_points(flame3_base, CX, CY)
flame4 = offset_points(flame4_base, CX, CY)

# 炮管居中
gls = (gun_l_start[0] + CX, gun_l_start[1] + CY)
gle = (gun_l_end[0] + CX, gun_l_end[1] + CY)
grs = (gun_r_start[0] + CX, gun_r_start[1] + CY)
gre = (gun_r_end[0] + CX, gun_r_end[1] + CY)

# ==================== 主循环 ====================
running = True
while running:
    # 事件监听
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 填充背景
    screen.fill(BG_COLOR)

    # 1. 绘制尾焰 (由外到内)
    draw_polygon(screen, FLAME_OUT, flame1)
    draw_polygon(screen, FLAME_MID, flame2)
    draw_polygon(screen, FLAME_IN, flame3)
    draw_polygon(screen, FLAME_CORE, flame4)

    # 2. 机身：暗部 → 主体 → 高光 → 发光描边
    draw_polygon(screen, BODY_DARK, body)
    draw_polygon(screen, BODY_MAIN, body)
    draw_polygon(screen, BODY_LIGHT, body_hlt)
    draw_polygon(screen, BODY_GLOW, body, 2)

    # 3. 左侧机翼
    draw_polygon(screen, WING_DARK, wing_l)
    draw_polygon(screen, WING_MAIN, wing_l)
    draw_polygon(
        screen,
        WING_LIGHT,
        offset_points(
            [(-48, 25), (-95, 65), (-65, 105), (-28, 130), (-48, 25)], CX, CY
        ),
    )
    draw_polygon(screen, WING_GLOW, wing_l, 2)

    # 4. 右侧机翼
    draw_polygon(screen, WING_DARK, wing_r)
    draw_polygon(screen, WING_MAIN, wing_r)
    draw_polygon(
        screen,
        WING_LIGHT,
        offset_points([(48, 25), (95, 65), (65, 105), (28, 130), (48, 25)], CX, CY),
    )
    draw_polygon(screen, WING_GLOW, wing_r, 2)

    # 5. 驾驶舱
    draw_polygon(screen, CABIN_GLOW, cabin)
    draw_polygon(screen, CABIN_MAIN, cabin)
    draw_polygon(
        screen,
        (255, 255, 255),
        offset_points([(0, -25), (-7, 15), (7, 15), (0, -25)], CX, CY),
    )

    # 6. 炮管 阴影→主体→高光
    pygame.draw.line(screen, GUN_DARK, gls, gle, 6)
    pygame.draw.line(screen, GUN_MAIN, gls, gle, 4)
    pygame.draw.line(screen, GUN_LIGHT, (gls[0], gls[1] - 2), (gle[0], gle[1] - 2), 2)

    pygame.draw.line(screen, GUN_DARK, grs, gre, 6)
    pygame.draw.line(screen, GUN_MAIN, grs, gre, 4)
    pygame.draw.line(screen, GUN_LIGHT, (grs[0], grs[1] - 2), (gre[0], gre[1] - 2), 2)

    # 刷新画面
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
