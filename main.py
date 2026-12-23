import os
from PIL import Image, ImageDraw

CANVAS_SIZE = (1024, 1024)
BG_COLOR = (255, 243, 224)
WALL_COLOR = (255, 238, 215)
TABLE_COLOR = (210, 140, 80)
TABLE_TOP_COLOR = (235, 165, 95)
OUTLINE_COLOR = (50, 30, 20)

CAT_BODY_COLOR = (245, 150, 60)
CAT_BELLY_COLOR = (255, 220, 180)
CAT_STRIPE_COLOR = (200, 110, 30)
CAT_EAR_INNER = (255, 180, 180)
LEAF_COLOR = (90, 180, 90)
NOSE_COLOR = (255, 140, 160)

POT_COLOR = (210, 95, 50)
POT_RIM_COLOR = (230, 115, 65)
POT_DARK = (140, 60, 30)
SOIL_COLOR = (70, 45, 30)
SOIL_CLUMP = (90, 60, 40)
PLANT_GREEN = (60, 140, 60)

def draw_line_thick(draw, xy, fill, width):
    draw.line(xy, fill=fill, width=width)

def draw_polygon_outline(draw, points, fill, outline, width):
    draw.polygon(points, fill=fill)
    if len(points) > 2:
        closed = points + [points[0]]
        for i in range(len(points)):
            draw_line_thick(draw, (closed[i], closed[i+1]), fill=outline, width=width)

def draw_ellipse_outline(draw, bbox, fill, outline, width):
    draw.ellipse(bbox, fill=fill, outline=outline, width=width)

def draw_arc_outline(draw, bbox, start, end, fill, width):
    draw.arc(bbox, start=start, end=end, fill=fill, width=width)

def create_scene():
    img = Image.new("RGB", CANVAS_SIZE, BG_COLOR)
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([0, 0, 1024, 720], fill=WALL_COLOR)
    draw.rectangle([0, 720, 1024, 1024], fill=TABLE_COLOR)
    draw.rectangle([0, 720, 1024, 750], fill=TABLE_TOP_COLOR)
    draw_line_thick(draw, [(0, 720), (1024, 720)], OUTLINE_COLOR, 8)
    
    draw.rectangle([100, 80, 320, 380], fill=(255, 250, 235))
    draw.rectangle([100, 80, 320, 380], outline=OUTLINE_COLOR, width=6)
    draw_line_thick(draw, [(210, 80), (210, 380)], OUTLINE_COLOR, 6)
    draw_line_thick(draw, [(100, 230), (320, 230)], OUTLINE_COLOR, 6)
    
    draw_ellipse_outline(draw, [250, 780, 450, 840], (180, 110, 60), None, 0)
    draw_ellipse_outline(draw, [620, 850, 920, 920], (160, 95, 45), None, 0)
    
    tail_pts = [(230, 820), (180, 800), (150, 740), (140, 670), (170, 620), (200, 650), (190, 720), (210, 780), (230, 800)]
    draw_polygon_outline(draw, tail_pts, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    draw_line_thick(draw, [(150, 670), (200, 670)], OUTLINE_COLOR, 8)
    draw_line_thick(draw, [(145, 705), (195, 705)], OUTLINE_COLOR, 8)
    
    body_bbox = [240, 520, 520, 820]
    draw_ellipse_outline(draw, body_bbox, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    belly_bbox = [280, 580, 480, 790]
    draw_ellipse_outline(draw, belly_bbox, CAT_BELLY_COLOR, None, 0)
    
    draw_polygon_outline(draw, [(320, 600), (290, 630), (320, 650)], CAT_STRIPE_COLOR, OUTLINE_COLOR, 6)
    draw_polygon_outline(draw, [(440, 600), (470, 630), (440, 650)], CAT_STRIPE_COLOR, OUTLINE_COLOR, 6)
    draw_polygon_outline(draw, [(300, 680), (270, 710), (300, 730)], CAT_STRIPE_COLOR, OUTLINE_COLOR, 6)
    draw_polygon_outline(draw, [(460, 680), (490, 710), (460, 730)], CAT_STRIPE_COLOR, OUTLINE_COLOR, 6)
    
    paw1_bbox = [290, 760, 360, 830]
    paw2_bbox = [390, 760, 460, 830]
    draw_ellipse_outline(draw, paw1_bbox, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    draw_ellipse_outline(draw, paw2_bbox, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    draw_ellipse_outline(draw, [310, 805, 330, 820], OUTLINE_COLOR, None, 0)
    draw_ellipse_outline(draw, [335, 805, 355, 820], OUTLINE_COLOR, None, 0)
    
    draw_ellipse_outline(draw, [410, 805, 430, 820], OUTLINE_COLOR, None, 0)
    draw_ellipse_outline(draw, [435, 805, 455, 820], OUTLINE_COLOR, None, 0)
    
    raise_paw = [(430, 670), (480, 600), (530, 630), (490, 700)]
    draw_polygon_outline(draw, raise_paw, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    draw.ellipse([500, 605, 525, 630], fill=SOIL_COLOR)
    draw.ellipse([485, 615, 510, 640], fill=SOIL_COLOR)
    draw.ellipse([505, 625, 520, 645], fill=SOIL_CLUMP)
    
    ear_left = [(265, 360), (210, 190), (330, 270)]
    ear_right = [(
        515, 360), (570, 190), (450, 270)]
    draw_polygon_outline(draw, ear_left, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    draw_polygon_outline(draw, ear_right, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    ear_left_inner = [(275, 335), (235, 225), (315, 275)]
    ear_right_inner = [(505, 335), (545, 225), (465, 275)]
    draw_polygon_outline(draw, ear_left_inner, CAT_EAR_INNER, None, 0)
    draw_polygon_outline(draw, ear_right_inner, CAT_EAR_INNER, None, 0)
    
    head_bbox = [215, 275, 565, 625]
    draw_ellipse_outline(draw, head_bbox, CAT_BODY_COLOR, OUTLINE_COLOR, 8)
    
    draw_polygon_outline(draw, [(360, 270), (420, 270), (390, 230)], LEAF_COLOR, OUTLINE_COLOR, 6)
    draw_line_thick(draw, [(390, 270), (390, 245)], OUTLINE_COLOR, 4)
    
    draw_ellipse_outline(draw, [368, 420, 412, 450], NOSE_COLOR, OUTLINE_COLOR, 6)
    
    draw_line_thick(draw, [(390, 450), (390, 475)], OUTLINE_COLOR, 5)
    draw_arc_outline(draw, [365, 460, 390, 485], 0, 180, OUTLINE_COLOR, 5)
    draw_arc_outline(draw, [390, 460, 415, 485], 0, 180, OUTLINE_COLOR, 5)
    
    eye_y = 370
    draw.arc([270, eye_y, 360, eye_y + 50], 0, 180, fill=OUTLINE_COLOR, width=7)
    draw.arc([420, eye_y, 510, eye_y + 50], 0, 180, fill=OUTLINE_COLOR, width=7)
    
    draw.ellipse([290, eye_y + 15, 340, eye_y + 40], fill=(50, 30, 20))
    draw.ellipse([440, eye_y + 15, 490, eye_y + 40], fill=(50, 30, 20))
    
    draw.ellipse([325, eye_y + 20, 335, eye_y + 30], fill=(255, 255, 255))
    draw.ellipse([475, eye_y + 20, 485, eye_y + 30], fill=(255, 255, 255))
    
    draw_line_thick(draw, [(260, eye_y - 15), (350, eye_y - 5)], OUTLINE_COLOR, 7)
    draw_line_thick(draw, [(430, eye_y - 5), (520, eye_y - 15)], OUTLINE_COLOR, 7)
    
    draw_line_thick(draw, [(250, 435), (320, 425)], OUTLINE_COLOR, 4)
    draw_line_thick(draw, [(245, 455), (315, 455)], OUTLINE_COLOR, 4)
    draw_line_thick(draw, [(250, 475), (320, 485)], OUTLINE_COLOR, 4)
    
    draw_line_thick(draw, [(460, 425), (530, 435)], OUTLINE_COLOR, 4)
    draw_line_thick(draw, [(465, 455), (535, 455)], OUTLINE_COLOR, 4)
    draw_line_thick(draw, [(460, 485), (530, 475)], OUTLINE_COLOR, 4)
    
    soil_mound = [560, 820, 970, 935]
    draw_ellipse_outline(draw, soil_mound, SOIL_COLOR, OUTLINE_COLOR, 8)
    for coord, sz in [((620, 870), 20), ((700, 850), 30), ((780, 890), 25), ((850, 860), 35), ((910, 880), 22)]:
        draw.ellipse([coord[0]-sz//2, coord[1]-sz//2, coord[0]+sz//2, coord[1]+sz//2], fill=SOIL_CLUMP, outline=OUTLINE_COLOR, width=4)
    
    pot_poly = [(660, 640), (940, 640), (900, 820), (700, 820)]
    draw_polygon_outline(draw, pot_poly, POT_COLOR, OUTLINE_COLOR, 8)
    
    draw_ellipse_outline(draw, [620, 630, 710, 830], POT_RIM_COLOR, OUTLINE_COLOR, 8)
    
    draw.ellipse([640, 660, 690, 800], fill=POT_DARK)
    
    for pt in [(500, 780), (530, 820), (560, 790)]:
        draw.ellipse([pt[0]-10, pt[1]-10, pt[0]+10, pt[1]+10], fill=SOIL_COLOR, outline=OUTLINE_COLOR, width=3)
        
    stems = [
        [(670, 730), (580, 740), (520, 790)],
        [(675, 730), (600, 690), (540, 680)],
        [(670, 730), (620, 790), (570, 840)],
        [(675, 730), (630, 640), (580, 610)]
    ]
    for st in stems:
        draw.line(st, fill=PLANT_GREEN, width=8)
        draw.line(st, fill=OUTLINE_COLOR, width=2)
        
    leaves = [
        ([520, 790, 480, 760, 510, 730], PLANT_GREEN),
        ([540, 680, 490, 660, 520, 630], PLANT_GREEN),
        ([570, 840, 530, 860, 550, 810], PLANT_GREEN),
        ([580, 610, 530, 590, 560, 550], PLANT_GREEN),
        ([620, 730, 580, 700, 600, 670], PLANT_GREEN)
    ]
    for pts, col in leaves:
        draw_polygon_outline(draw, pts, col, OUTLINE_COLOR, 6)
        
    return img

def main():
    img = create_scene()
    if img.size != CANVAS_SIZE:
        raise ValueError(f"Invalid canvas size: {img.size}")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    out_path = f"{output_dir}/entry.png"
    img.save(out_path, "PNG")
    
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            img.save("/output/entry.png", "PNG")
        except Exception:
            pass
            
    file_size = os.path.getsize(out_path)
    print(f"{out_path} ({file_size} bytes)")

if __name__ == "__main__":
    main()
