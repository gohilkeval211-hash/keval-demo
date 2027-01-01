import pygame
import numpy as np
import math
import random

# Pygame શરૂ કરો
pygame.init()
WIDTH, HEIGHT = 1320, 820
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("3D Universe Explorer - Multiple Galaxies & Planets")
clock = pygame.time.Clock()

# ફોન્ટ સેટઅપ
font_title = pygame.font.SysFont("Arial", 26, bold=True)
font_sub = pygame.font.SysFont("Arial", 17, bold=True)
font_text = pygame.font.SysFont("Arial", 15)
font_small = pygame.font.SysFont("Arial", 13)

# બ્રહ્માંડની 5 Galaxies અને દરેકની અંદરના ગ્રહો (Speciality & Best Feature સાથે)
GALAXIES_DATA = [
    {
        "name": "1. Milky Way Galaxy (Our Home)",
        "pos": (0.0, 0.0, 0.0),
        "color_theme": [(130, 170, 255), (180, 140, 255), (220, 235, 255)],
        "bodies": [
            {
                "name": "Sun", "dist": 0, "radius": 36, "speed": 0, "color": (255, 200, 50), "is_star": True,
                "speciality": "Contains 99.86% of our Solar System's total mass.",
                "best": "Provides continuous heat & light energy that makes life possible on Earth."
            },
            {
                "name": "Mercury", "dist": 70, "radius": 6, "speed": 0.04, "color": (170, 170, 170),
                "speciality": "Fastest orbiting planet (completes 1 orbit in 88 Earth days).",
                "best": "Extreme sunrise views where the Sun appears 3 times larger than from Earth."
            },
            {
                "name": "Venus", "dist": 108, "radius": 10, "speed": 0.028, "color": (230, 190, 120),
                "speciality": "Hottest planet (465°C) & spins backwards compared to other planets.",
                "best": "Brightest natural object in Earth's night sky after the Moon (Morning Star)."
            },
            {
                "name": "Earth", "dist": 160, "radius": 11, "speed": 0.02, "color": (50, 135, 245),
                "speciality": "Only known planet in the universe with liquid oceans and living beings.",
                "best": "Perfect breathable atmosphere, blue oceans, nature, and diverse ecosystems."
            },
            {
                # Moon હવે Earth ની આસપાસ ફરશે ("parent": "Earth")
                "name": "Moon", "parent": "Earth", "dist": 24, "radius": 4, "speed": 0.09, "color": (205, 210, 220),
                "speciality": "Earth's only natural satellite; stabilizes Earth's axial tilt and climate.",
                "best": "Creates ocean tides and lights up Earth's night sky."
            },
            {
                "name": "Mars", "dist": 215, "radius": 8, "speed": 0.016, "color": (215, 75, 45),
                "speciality": "Home to Olympus Mons, the tallest volcano in the Solar System.",
                "best": "Most Earth-like seasons and best candidate for future human colonies."
            },
            {
                "name": "Jupiter", "dist": 295, "radius": 23, "speed": 0.009, "color": (205, 155, 110),
                "speciality": "Largest planet; massive enough to fit 1,300 Earths inside it.",
                "best": "Acts as a cosmic shield protecting Earth from asteroids & has 95 fascinating moons."
            },
            {
                "name": "Saturn", "dist": 385, "radius": 19, "speed": 0.0065, "color": (225, 200, 145), "has_ring": True,
                "speciality": "Lowest density of all planets (light enough to float on water).",
                "best": "Spectacular, massive icy ring system visible even through small telescopes."
            },
            {
                "name": "Uranus", "dist": 465, "radius": 14, "speed": 0.0045, "color": (130, 215, 230),
                "speciality": "Rotates completely on its side at a 98-degree axial tilt.",
                "best": "Stunning cyan-blue methane atmosphere and extreme 21-year-long seasons."
            },
            {
                "name": "Neptune", "dist": 535, "radius": 13, "speed": 0.0035, "color": (55, 95, 220),
                "speciality": "Windiest planet with supersonic storms blowing at 2,100 km/h.",
                "best": "Deep royal-blue diamond-rain atmosphere at the edge of the Solar System."
            }
        ]
    },
    {
        "name": "2. Andromeda Galaxy (M31)",
        "pos": (4200.0, -800.0, 3500.0),
        "color_theme": [(255, 150, 210), (190, 120, 255), (255, 210, 240)],
        "bodies": [
            {
                "name": "Alpheratz-Core", "dist": 0, "radius": 38, "speed": 0, "color": (255, 170, 230), "is_star": True,
                "speciality": "Super-luminous blue-white binary star system in Andromeda.",
                "best": "Radiates intense ultraviolet glow lighting up surrounding star clusters."
            },
            {
                "name": "PA-99-N2 b", "dist": 120, "radius": 14, "speed": 0.025, "color": (180, 110, 255),
                "speciality": "First potential exoplanet ever detected outside the Milky Way.",
                "best": "Massive gas giant 6 times heavier than Jupiter with glowing violet clouds."
            },
            {
                "name": "Andromeda-Prime", "dist": 210, "radius": 12, "speed": 0.017, "color": (80, 220, 200),
                "speciality": "Ocean-covered super-Earth orbiting inside the habitable zone.",
                "best": "Crystal-clear emerald seas and twin moons creating glowing night tides."
            },
            {
                "name": "M31-Aurelia", "dist": 310, "radius": 18, "speed": 0.011, "color": (255, 140, 100), "has_ring": True,
                "speciality": "Ringed super-giant surrounded by golden dust rings.",
                "best": "Double-layered glowing rings visible across the entire star system."
            }
        ]
    },
    {
        "name": "3. Triangulum Galaxy (M33)",
        "pos": (-4000.0, 900.0, 3200.0),
        "color_theme": [(100, 240, 210), (90, 180, 255), (190, 255, 240)],
        "bodies": [
            {
                "name": "NGC-604 Star", "dist": 0, "radius": 40, "speed": 0, "color": (120, 245, 255), "is_star": True,
                "speciality": "Located inside one of the largest stellar nurseries in the universe.",
                "best": "Surrounded by glowing turquoise nebulae where new stars are born."
            },
            {
                "name": "M33-Aqua", "dist": 135, "radius": 13, "speed": 0.022, "color": (60, 190, 255),
                "speciality": "100% deep water world with zero dry land.",
                "best": "Bioluminescent underwater oceans that glow brightly in the dark."
            },
            {
                "name": "Triangulum-V", "dist": 240, "radius": 16, "speed": 0.014, "color": (130, 255, 160),
                "speciality": "Rich in rare crystalline minerals and emerald-green skies.",
                "best": "Constant colorful auroras dancing across the entire planet."
            }
        ]
    },
    {
        "name": "4. Sombrero Galaxy (M104)",
        "pos": (3600.0, 1100.0, -3800.0),
        "color_theme": [(255, 200, 110), (255, 140, 80), (255, 240, 190)],
        "bodies": [
            {
                "name": "Sombrero-Sol", "dist": 0, "radius": 38, "speed": 0, "color": (255, 210, 110), "is_star": True,
                "speciality": "Bright golden star near the galaxy's famous dark dust lane.",
                "best": "Offers breathtaking panoramic views of the Sombrero Galaxy's bright halo."
            },
            {
                "name": "M104-Topaz", "dist": 130, "radius": 12, "speed": 0.024, "color": (245, 175, 65),
                "speciality": "Desert jewel planet with golden sand dunes and warm climate.",
                "best": "Spectacular golden sunsets caused by fine cosmic dust in the sky."
            },
            {
                "name": "Sombrero-Titan", "dist": 250, "radius": 21, "speed": 0.012, "color": (210, 120, 85), "has_ring": True,
                "speciality": "Colossal ringed planet with 120+ icy moons.",
                "best": "Unmatched sky view featuring dozens of bright moons and wide bronze rings."
            }
        ]
    },
    {
        "name": "5. Whirlpool Galaxy (M51)",
        "pos": (-3800.0, -1000.0, -3600.0),
        "color_theme": [(255, 110, 130), (160, 130, 255), (255, 190, 200)],
        "bodies": [
            {
                "name": "M51-Crimson", "dist": 0, "radius": 37, "speed": 0, "color": (255, 110, 110), "is_star": True,
                "speciality": "Massive red-orange giant star in a spiral arm.",
                "best": "Provides steady, gentle warmth for billions of years."
            },
            {
                "name": "Whirlpool-b", "dist": 125, "radius": 11, "speed": 0.026, "color": (255, 130, 170),
                "speciality": "First planet candidate discovered in the Whirlpool Galaxy via X-rays.",
                "best": "Orbits inside a dramatic, swirling cosmic spiral arm."
            },
            {
                "name": "M51-Celestia", "dist": 230, "radius": 15, "speed": 0.015, "color": (165, 140, 255),
                "speciality": "Gravity-balanced super-Earth with violet plant-like forests.",
                "best": "Stunning lavender landscapes and peaceful low-gravity atmosphere."
            }
        ]
    }
]

# દરેક ગેલેક્સી માટે Spiral Particles અને ગ્રહોના Angles તૈયાર કરો
for g_idx, galaxy in enumerate(GALAXIES_DATA):
    particles = []
    num_arms = 4
    for i in range(950):
        dist = random.uniform(620, 1750)
        arm_offset = (i % num_arms) * (2 * math.pi / num_arms)
        spiral_twist = dist * 0.0024
        spread = random.gauss(0, 0.28)
        angle = arm_offset + spiral_twist + spread
        px = dist * math.cos(angle)
        pz = dist * math.sin(angle)
        py = random.gauss(0, 35 * (1 - dist / 2000) + 12)
        color = random.choice(galaxy["color_theme"])
        particles.append([px, py, pz, color])
    galaxy["particles"] = particles
    galaxy["angles"] = [random.uniform(0, 2 * math.pi) for _ in galaxy["bodies"]]
    galaxy["spin"] = 0.0

# બ્રહ્માંડના બેકગ્રાઉન્ડ તારાઓ (Deep Universe Stars)
universe_stars = []
for _ in range(700):
    theta = random.uniform(0, 2 * math.pi)
    phi = random.uniform(0, math.pi)
    r = 12000
    sx = r * math.sin(phi) * math.cos(theta)
    sy = r * math.cos(phi)
    sz = r * math.sin(phi) * math.sin(theta)
    bright = random.randint(100, 245)
    universe_stars.append((sx, sy, sz, bright))

# કેમેરા અને નેવિગેશન સ્ટેટ
current_galaxy_idx = 0
cam_target = np.array(GALAXIES_DATA[0]["pos"], dtype=float)
cam_current = np.array(GALAXIES_DATA[0]["pos"], dtype=float)

rot_x = 0.45
rot_y = 0.0
rot_z = 0.0
zoom = 0.90

dragging_left = False
dragging_right = False
last_mouse_pos = (0, 0)
click_start_pos = (0, 0)
paused = False
selected_body = None

def rotate_360(x, y, z, rx, ry, rz):
    """X, Y, Z ત્રણેય દિશામાં સંપૂર્ણ 360-Degree રોટેશન"""
    cx, sx = math.cos(rx), math.sin(rx)
    y, z = y * cx - z * sx, y * sx + z * cx
    cy, sy = math.cos(ry), math.sin(ry)
    x, z = x * cy + z * sy, -x * sy + z * cy
    cz, sz = math.cos(rz), math.sin(rz)
    x, y = x * cz - y * sz, x * sz + y * cz
    return x, y, z

def project_3d(world_x, world_y, world_z, cam_pos, rx, ry, rz, zoom_val):
    """3D બ્રહ્માંડના પોઈન્ટને 2D સ્ક્રીન પર પ્રોજેક્ટ કરો"""
    rel_x = world_x - cam_pos[0]
    rel_y = world_y - cam_pos[1]
    rel_z = world_z - cam_pos[2]
    x, y, z = rotate_360(rel_x, rel_y, rel_z, rx, ry, rz)
    fov = 850
    z_depth = z + 950
    if z_depth <= 20:
        return None
    scale = (fov / z_depth) * zoom_val
    screen_x = int(WIDTH / 2 + x * scale)
    screen_y = int(HEIGHT / 2 + y * scale)
    return screen_x, screen_y, scale, z_depth

def draw_shaded_sphere(surface, x, y, radius, color, is_star=False):
    if radius < 1:
        return
    if is_star:
        for i in range(4, 0, -1):
            glow_rad = int(radius * (1 + i * 0.25))
            glow_surf = pygame.Surface((glow_rad * 2, glow_rad * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*color, 38), (glow_rad, glow_rad), glow_rad)
            surface.blit(glow_surf, (x - glow_rad, y - glow_rad))
        pygame.draw.circle(surface, color, (x, y), radius)
        pygame.draw.circle(surface, (255, 255, 230), (x, y), int(radius * 0.72))
    else:
        pygame.draw.circle(surface, (max(10, color[0]//4), max(10, color[1]//4), max(10, color[2]//4)), (x, y), radius)
        for i in range(radius, 0, -1):
            ratio = 1 - (i / radius)
            r = min(255, int(color[0] * (0.3 + 0.7 * ratio)))
            g = min(255, int(color[1] * (0.3 + 0.7 * ratio)))
            b = min(255, int(color[2] * (0.3 + 0.7 * ratio)))
            offset = int((radius - i) * 0.25)
            pygame.draw.circle(surface, (r, g, b), (x - offset, y - offset), i)

def wrap_text(text, font, max_width):
    """લાંબા વાક્યને બોક્સની અંદર ફિટ કરવા માટે લાઈન બ્રેક ફંક્શન"""
    words = text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    if current_line:
        lines.append(current_line.strip())
    return lines

def draw_speciality_panel(surface, body, galaxy_name):
    """ક્લિક કરેલા ગ્રહની Speciality અને Best Feature દર્શાવતું કાર્ડ"""
    panel_w, panel_h = 410, 265
    panel_x, panel_y = 22, 22
    panel_surf = pygame.Surface((panel_w, panel_h), pygame.SRCALPHA)
    pygame.draw.rect(panel_surf, (10, 16, 30, 228), (0, 0, panel_w, panel_h), border_radius=14)
    pygame.draw.rect(panel_surf, (95, 190, 255, 200), (0, 0, panel_w, panel_h), 2, border_radius=14)
    surface.blit(panel_surf, (panel_x, panel_y))

    # ગ્રહનું નામ અને કલર
    pygame.draw.circle(surface, body["color"], (panel_x + 28, panel_y + 30), 12)
    title_txt = font_title.render(body["name"], True, (255, 255, 255))
    surface.blit(title_txt, (panel_x + 50, panel_y + 15))
    gal_txt = font_small.render(f"Galaxy: {galaxy_name}", True, (140, 180, 230))
    surface.blit(gal_txt, (panel_x + 50, panel_y + 45))

    # Speciality Section
    y_curr = panel_y + 75
    spec_head = font_sub.render("★ Speciality (ખાસિયત):", True, (255, 215, 80))
    surface.blit(spec_head, (panel_x + 20, y_curr))
    y_curr += 24
    for line in wrap_text(body["speciality"], font_text, panel_w - 40):
        txt = font_text.render(line, True, (225, 235, 245))
        surface.blit(txt, (panel_x + 20, y_curr))
        y_curr += 20

    # Best Feature Section
    y_curr += 12
    best_head = font_sub.render("✦ Best Feature (સૌથી વધુ સારું શું છે):", True, (80, 255, 175))
    surface.blit(best_head, (panel_x + 20, y_curr))
    y_curr += 24
    for line in wrap_text(body["best"], font_text, panel_w - 40):
        txt = font_text.render(line, True, (225, 235, 245))
        surface.blit(txt, (panel_x + 20, y_curr))
        y_curr += 20

def draw_galaxy_menu(surface):
    """જમણી બાજુ ઉપર બધી Galaxies માં જવા માટેનું મેનુ"""
    menu_w, menu_h = 275, 195
    menu_x = WIDTH - menu_w - 20
    menu_y = 20
    menu_surf = pygame.Surface((menu_w, menu_h), pygame.SRCALPHA)
    pygame.draw.rect(menu_surf, (10, 16, 30, 210), (0, 0, menu_w, menu_h), border_radius=12)
    pygame.draw.rect(menu_surf, (130, 160, 220, 150), (0, 0, menu_w, menu_h), 1, border_radius=12)
    surface.blit(menu_surf, (menu_x, menu_y))

    head = font_sub.render("Universe Galaxies (Press 1-5):", True, (255, 255, 255))
    surface.blit(head, (menu_x + 15, menu_y + 12))

    buttons = []
    y_off = 42
    for idx, gal in enumerate(GALAXIES_DATA):
        is_active = (idx == current_galaxy_idx)
        bg_col = (45, 95, 175, 200) if is_active else (25, 35, 55, 160)
        btn_rect = pygame.Rect(menu_x + 12, menu_y + y_off, menu_w - 24, 25)
        btn_surf = pygame.Surface((btn_rect.width, btn_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(btn_surf, bg_col, (0, 0, btn_rect.width, btn_rect.height), border_radius=6)
        surface.blit(btn_surf, btn_rect.topleft)

        txt_col = (255, 255, 255) if is_active else (185, 200, 225)
        label = font_small.render(gal["name"], True, txt_col)
        surface.blit(label, (btn_rect.x + 8, btn_rect.y + 5))
        buttons.append((btn_rect, idx))
        y_off += 29
    return buttons

def switch_galaxy(idx):
    global current_galaxy_idx, cam_target, selected_body, zoom
    current_galaxy_idx = idx
    cam_target = np.array(GALAXIES_DATA[idx]["pos"], dtype=float)
    selected_body = None
    if zoom < 0.45:
        zoom = 0.85

# મેઈન લૂપ
running = True
while running:
    screen.fill((3, 5, 12))
    clickable_bodies = []
    clickable_galaxies = []

    # સ્મૂધ કેમેરા ટ્રાવેલ
    cam_current += (cam_target - cam_current) * 0.08

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:
                rot_x, rot_y, rot_z, zoom = 0.45, 0.0, 0.0, 0.90
            elif event.key == pygame.K_u:
                zoom = 0.14
                selected_body = None
            elif event.key == pygame.K_ESCAPE:
                selected_body = None
            elif pygame.K_1 <= event.key <= pygame.K_5:
                switch_galaxy(event.key - pygame.K_1)

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                dragging_left = True
                last_mouse_pos = event.pos
                click_start_pos = event.pos
            elif event.button == 3:
                dragging_right = True
                last_mouse_pos = event.pos
            elif event.button == 4:
                zoom = min(3.5, zoom * 1.14)
            elif event.button == 5:
                zoom = max(0.08, zoom / 1.14)

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                dragging_left = False
                dist_moved = math.hypot(event.pos[0] - click_start_pos[0], event.pos[1] - click_start_pos[1])
                if dist_moved < 5:
                    menu_clicked = False
                    for rect, g_idx in galaxy_menu_buttons:
                        if rect.collidepoint(event.pos):
                            switch_galaxy(g_idx)
                            menu_clicked = True
                            break

                    if not menu_clicked:
                        body_clicked = False
                        for b_data, g_name, g_idx, bx, by, brad in reversed(clickable_bodies):
                            if math.hypot(event.pos[0] - bx, event.pos[1] - by) <= max(brad + 10, 16):
                                if g_idx != current_galaxy_idx:
                                    switch_galaxy(g_idx)
                                selected_body = (b_data, g_name)
                                body_clicked = True
                                break

                        if not body_clicked:
                            gal_clicked = False
                            for g_idx, gx, gy in clickable_galaxies:
                                if math.hypot(event.pos[0] - gx, event.pos[1] - gy) <= 65:
                                    switch_galaxy(g_idx)
                                    gal_clicked = True
                                    break
                            if not gal_clicked:
                                selected_body = None
            elif event.button == 3:
                dragging_right = False

        elif event.type == pygame.MOUSEMOTION:
            dx = event.pos[0] - last_mouse_pos[0]
            dy = event.pos[1] - last_mouse_pos[1]
            if dragging_left:
                rot_y += dx * 0.006
                rot_x += dy * 0.006
            elif dragging_right:
                rot_z += dx * 0.006
            last_mouse_pos = event.pos

    # 1. બ્રહ્માંડના બેકગ્રાઉન્ડ તારાઓ દોરો
    for sx_3d, sy_3d, sz_3d, bright in universe_stars:
        proj = project_3d(sx_3d, sy_3d, sz_3d, cam_current * 0.1, rot_x, rot_y, rot_z, 0.4)
        if proj:
            sx, sy, _, _ = proj
            if 0 <= sx < WIDTH and 0 <= sy < HEIGHT:
                screen.set_at((sx, sy), (bright, bright, bright))

    # 2. બ્રહ્માંડની બધી 5 Galaxies અને તેમના ગ્રહો દોરો
    all_render_bodies = []
    for g_idx, galaxy in enumerate(GALAXIES_DATA):
        gx_base, gy_base, gz_base = galaxy["pos"]
        if not paused:
            galaxy["spin"] += 0.0015
        cos_g, sin_g = math.cos(galaxy["spin"]), math.sin(galaxy["spin"])

        # ગેલેક્સીના Spiral Arms ના તારાઓ દોરો
        for px, py, pz, p_col in galaxy["particles"]:
            rx_p = px * cos_g - pz * sin_g
            rz_p = px * sin_g + pz * cos_g
            proj = project_3d(gx_base + rx_p, gy_base + py, gz_base + rz_p, cam_current, rot_x, rot_y, rot_z, zoom)
            if proj:
                sx, sy, scale, _ = proj
                if 0 <= sx < WIDTH and 0 <= sy < HEIGHT:
                    rad = max(1, int(1.6 * scale))
                    if rad <= 1:
                        screen.set_at((sx, sy), p_col)
                    else:
                        pygame.draw.circle(screen, p_col, (sx, sy), min(rad, 3))

        # ગેલેક્સીનું સેન્ટર પ્રોજેક્ટ કરો
        g_center_proj = project_3d(gx_base, gy_base, gz_base, cam_current, rot_x, rot_y, rot_z, zoom)
        if g_center_proj:
            gcx, gcy, gscale, _ = g_center_proj
            clickable_galaxies.append((g_idx, gcx, gcy))
            if zoom < 0.35 and 0 <= gcx < WIDTH and 0 <= gcy < HEIGHT:
                g_lbl = font_sub.render(galaxy["name"], True, (255, 230, 150))
                screen.blit(g_lbl, (gcx - g_lbl.get_width() // 2, gcy - 35))

        # દરેક ગ્રહની 3D પોઝિશન સ્ટોર કરવા માટે (જેથી Moon તેનો ઉપયોગ કરી શકે)
        body_positions_3d = {}

        # ગેલેક્સીની અંદરના ગ્રહોની ભ્રમણકક્ષા (Orbits) અને પોઝિશન ગણો
        for b_idx, body in enumerate(galaxy["bodies"]):
            if not paused:
                galaxy["angles"][b_idx] += body["speed"]

            # જો કોઈ ગ્રહ/ચંદ્રનો parent હોય (જેમ કે Moon નો parent Earth છે), તો તેનું સેન્ટર parent ની પોઝિશન રાખો
            parent_name = body.get("parent")
            if parent_name and parent_name in body_positions_3d:
                center_x, center_y, center_z = body_positions_3d[parent_name]
            else:
                center_x, center_y, center_z = gx_base, gy_base, gz_base

            # ભ્રમણકક્ષા (Orbit Ring) દોરો
            if body["dist"] > 0 and zoom > 0.22:
                orbit_pts = []
                for step in range(0, 360, 12):
                    rad_a = math.radians(step)
                    ox = center_x + body["dist"] * math.cos(rad_a)
                    oz = center_z + body["dist"] * math.sin(rad_a)
                    oproj = project_3d(ox, center_y, oz, cam_current, rot_x, rot_y, rot_z, zoom)
                    if oproj:
                        orbit_pts.append((oproj[0], oproj[1]))
                if len(orbit_pts) > 2:
                    orbit_color = (70, 90, 125) if parent_name else (40, 55, 85)
                    pygame.draw.lines(screen, orbit_color, True, orbit_pts, 1)

            # ગ્રહ/ચંદ્રની 3D પોઝિશન ગણો અને સેવ કરો
            bx_3d = center_x + body["dist"] * math.cos(galaxy["angles"][b_idx])
            bz_3d = center_z + body["dist"] * math.sin(galaxy["angles"][b_idx])
            body_positions_3d[body["name"]] = (bx_3d, center_y, bz_3d)

            bproj = project_3d(bx_3d, center_y, bz_3d, cam_current, rot_x, rot_y, rot_z, zoom)
            if bproj:
                sx, sy, scale, z_depth = bproj
                s_rad = max(2, int(body["radius"] * scale))
                all_render_bodies.append((z_depth, body, galaxy["name"], g_idx, sx, sy, s_rad, scale))

    # 3. બધા ગ્રહોને 3D Depth (Z-order) પ્રમાણે ગોઠવો અને દોરો
    all_render_bodies.sort(key=lambda item: item[0], reverse=True)
    for z_depth, body, g_name, g_idx, sx, sy, s_rad, scale in all_render_bodies:
        if -50 <= sx <= WIDTH + 50 and -50 <= sy <= HEIGHT + 50:
            clickable_bodies.append((body, g_name, g_idx, sx, sy, s_rad))
            if body.get("has_ring"):
                rw = int(s_rad * 2.4)
                rh = max(3, int(s_rad * 0.8 * abs(math.sin(rot_x)) + 2))
                r_rect = pygame.Rect(sx - rw, sy - rh, rw * 2, rh * 2)
                pygame.draw.ellipse(screen, (205, 180, 140), r_rect, max(1, int(3 * scale)))

            draw_shaded_sphere(screen, sx, sy, s_rad, body["color"], is_star=body.get("is_star", False))

            if selected_body and selected_body[0]["name"] == body["name"]:
                pygame.draw.circle(screen, (0, 255, 180), (sx, sy), s_rad + 6, 2)

            if zoom > 0.25:
                lbl = font_text.render(body["name"], True, (205, 220, 245))
                screen.blit(lbl, (sx - lbl.get_width() // 2, sy + s_rad + 4))

    # 4. UI Panels દોરો
    if selected_body:
        draw_speciality_panel(screen, selected_body[0], selected_body[1])
    galaxy_menu_buttons = draw_galaxy_menu(screen)

    # નીચે કંટ્રોલ ગાઇડ
    guide_txt = font_text.render(
        "Click Planet: Speciality & Best Feature | Keys 1-5 / Click Galaxy: Travel | U: Full Universe View | Drag: 360° Rotate | Scroll: Zoom",
        True, (145, 165, 195)
    )
    screen.blit(guide_txt, (WIDTH // 2 - guide_txt.get_width() // 2, HEIGHT - 28))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
