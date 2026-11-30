from pathlib import Path
from random import randint, randrange, shuffle
from time import perf_counter

import pico2d

from pico2d import (
    SDL_KEYDOWN,
    SDL_KEYUP,
    SDL_QUIT,
    SDLK_ESCAPE,
    SDLK_LEFT,
    SDLK_r,
    SDLK_RIGHT,
    SDLK_SPACE,
    SDLK_x,
    SDLK_z,
    clear_canvas,
    close_canvas,
    delay,
    draw_rectangle,
    get_events,
    load_image,
    load_font,
    open_canvas,
    update_canvas,
)

CANVAS_WIDTH = 1280
CANVAS_HEIGHT = 720
FRAME_SIZE = 160
IDLE_FRAME_BOTTOM = 480
IDLE_FRAME_LEFTS = (0, 160, 320, 480)
IDLE_FRAME_ANCHOR_XS = (100.5, 97.5, 96.8, 94.9)
IDLE_FRAME_ANCHOR_YS = (134, 134, 135, 135)
IDLE_FRAME_DURATION = 0.18
RUN_FRAME_BOTTOM = 320
RUN_FRAME_LEFTS = (0, 160, 320, 480, 640, 800, 960)
RUN_FRAME_ANCHOR_XS = (96.1, 97.7, 104.2, 97.5, 105.4, 97.6, 103.4)
RUN_FRAME_ANCHOR_YS = (131, 132, 128, 132, 131, 129, 132)
RUN_FRAME_DURATION = 0.1
JUMP_FRAME_BOTTOM = 160
JUMP_FRAME_LEFTS = (0, 160, 320, 480, 640)
JUMP_FRAME_ANCHOR_XS = (92.1, 94.4, 98.5, 98.3, 95.3)
JUMP_FRAME_ANCHOR_YS = (148, 143, 142, 148, 149)
JUMP_FRAME_DURATION = 0.075
FALL_FRAME_BOTTOM = 0
FALL_FRAME_LEFTS = (0, 160, 320)
FALL_FRAME_ANCHOR_XS = (104.9, 94.9, 89.9)
FALL_FRAME_ANCHOR_YS = (153, 158, 158)
FALL_FRAME_DURATION = 0.12
BOOST_FRAME_HEIGHT = 210
BOOST_FRAME_LEFTS = (0, 160, 320, 480, 640, 800, 960, 1120, 1280)
BOOST_FRAME_ANCHOR_XS = (91, 96, 100, 95.5, 92, 94, 101, 101.5, 97)
BOOST_FRAME_ANCHOR_YS = (144, 150, 143, 139, 135, 141, 143, 152, 163)
BOOST_STARTUP_DURATION = 0.06
BOOST_IGNITION_DURATION = 0.06
BOOST_FRAME_DURATION = 0.09
BOOST_HOVER_FRAME_SEQUENCE = (2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3)
ATTACK_FRAME_WIDTH = 224
ATTACK_FRAME_HEIGHT = 160
ATTACK_FRAME_LEFTS = (0, 224, 448, 672, 896, 1120, 1344, 1568, 1792)
ATTACK_FRAME_ANCHOR_XS = (89.5, 84, 97, 88.5, 85.5, 80.5, 74.5, 69.5, 91.5)
ATTACK_FRAME_ANCHOR_YS = (152, 152, 151, 151, 149, 151, 151, 155, 155)
ATTACK_FRAME_SEQUENCE = (3, 4, 5, 6, 7, 8)
ATTACK_FRAME_DURATIONS = (0.035, 0.035, 0.035, 0.06, 0.035, 0.035)
ATTACK_TOTAL_DURATION = sum(ATTACK_FRAME_DURATIONS)
ATTACK_ACTIVE_START = sum(ATTACK_FRAME_DURATIONS[:2])
ATTACK_ACTIVE_END = sum(ATTACK_FRAME_DURATIONS[:5])
ATTACK_RANGE = 105
JUMP_INITIAL_VELOCITY = 464.5
GRAVITY = 1400
JUMP_APEX_TIME = JUMP_INITIAL_VELOCITY / GRAVITY
JETPACK_THRUST = 3200
JETPACK_MAX_RISE_SPEED = 240
MAX_FALL_SPEED = 700
LANDING_DURATION = 0.1
PLAYER_SIZE = 64
PLAYER_SPEED = 207
PLAYER_MARGIN = PLAYER_SIZE * 0.6
FLOOR_TILE_WIDTH = 320
FLOOR_TILE_HEIGHT = 221
FLOOR_TILE_OFFSET_Y = -FLOOR_TILE_HEIGHT / 2
FLOOR_GROUND_Y = 90
FIELD_OBJECT_GROUND_Y = FLOOR_GROUND_Y - 20
SHELTER_X = 260
SHELTER_WIDTH = 65
SHELTER_HEIGHT = 82
SHELTER_LAYOUT = (
    (0, 170, 60),
    (1, 830, 480),
    (2, 610, 620),
    (3, 220, 270),
    (4, 610, 620),
    (5, 830, 480),
)
BATTERY_X = 980
BATTERY_SIZE = 52
HUD_MARGIN = 24
HUD_WIDTH = 238
HUD_HEIGHT = 18
HUD_IMAGE_CENTER_X = HUD_MARGIN + HUD_WIDTH / 2
HUD_IMAGE_CENTER_Y = HUD_MARGIN + HUD_HEIGHT / 2
HP_MAX = 6
HP_ICON_SIZE = 28.8
HP_ICON_SPACING = 2.4
HP_Y = HUD_MARGIN + HUD_HEIGHT + HP_ICON_SIZE / 2
JETPACK_FUEL_MAX = 100.0
JETPACK_FUEL_DRAIN_PER_SECOND = 46.8
DAY_DURATION = 120.0
TOTAL_FLOORS = 30
PLATFORM_WIDTH = 110
PLATFORM_HEIGHT = 14
PLATFORM_RENDER_OFFSET_Y = 0
PLATFORM_CONTACT_OFFSET_Y = 26
PLATFORM_EDGE_PADDING = 10
MONSTER_SIZE = 72
MONSTER_HITBOX_WIDTH = 36
MONSTER_HITBOX_HEIGHT = 48
MONSTER_SPEED = 85
MONSTER_PLATFORM_OFFSET_Y = -12
PLAYER_KNOCKBACK_SPEED = 300
PLAYER_KNOCKBACK_DURATION = 0.24
PLAYER_HIT_BOUNCE_SPEED = 300
PLAYER_HIT_STUN_DURATION = 0.55
PLAYER_HIT_BLINK_DURATION = 0.9
PLAYER_HIT_BLINK_INTERVAL = 0.08
PLATFORM_LAYOUT = (
    (0, 170, 60, 150),
    (0, 390, 130, 90),
    (0, 610, 200, 180),
    (0, 830, 270, 110),
    (0, 610, 340, 70),
    (0, 390, 410, 140),
    (0, 170, 480, 95),
    (0, 390, 550, 170),
    (0, 610, 620, 80),
    (1, 830, 60, 80),
    (1, 610, 130, 160),
    (1, 390, 200, 105),
    (1, 170, 270, 190),
    (1, 390, 340, 75),
    (1, 610, 410, 145),
    (1, 830, 480, 100),
    (1, 610, 550, 175),
    (1, 390, 620, 85),
    (2, 170, 60, 170),
    (2, 390, 130, 85),
    (2, 610, 200, 130),
    (2, 830, 270, 70),
    (2, 610, 340, 190),
    (2, 390, 410, 100),
    (2, 170, 480, 150),
    (2, 390, 550, 75),
    (2, 610, 620, 160),
    (3, 830, 60, 145),
    (3, 610, 130, 95),
    (3, 390, 200, 180),
    (3, 170, 270, 65),
    (3, 390, 340, 155),
    (3, 610, 410, 90),
    (3, 830, 480, 170),
    (3, 610, 550, 80),
    (3, 390, 620, 140),
    (4, 170, 60, 70),
    (4, 390, 130, 175),
    (4, 610, 200, 100),
    (4, 830, 270, 150),
    (4, 610, 340, 85),
    (4, 390, 410, 190),
    (4, 170, 480, 110),
    (4, 390, 550, 160),
    (4, 610, 620, 75),
    (5, 830, 60, 180),
    (5, 610, 130, 90),
    (5, 390, 200, 140),
    (5, 170, 270, 100),
    (5, 390, 340, 165),
    (5, 610, 410, 70),
    (5, 830, 480, 150),
    (5, 610, 550, 95),
    (5, 390, 620, 185),
)
MAP_BATTERY_LAYOUT = (
    (0, 390, 130),
    (1, 390, 620),
    (2, 610, 620),
    (3, 390, 620),
    (4, 170, 480),
    (5, 390, 620),
)
IDLE_REFERENCE_ANCHOR_Y = sum(IDLE_FRAME_ANCHOR_YS) / len(IDLE_FRAME_ANCHOR_YS)


def generate_random_map():
    platforms = []
    shelters = []
    batteries = []
    shelter_rooms = tuple(range(3, TOTAL_FLOORS, 3))
    previous_route_x = randrange(180, 1101)
    previous_route_height = 35

    for room in range(TOTAL_FLOORS):
        if room == 0:
            previous_x = 640
        else:
            previous_x = previous_route_x + randint(-50, 50)
        previous_x = max(100, min(1180, previous_x))
        previous_height = previous_route_height
        horizontal_direction = 1 if randint(0, 1) else -1

        for step in range(12):
            if step == 0:
                if room == 0:
                    room_height = 45
                else:
                    room_height = randint(45, 65)
            elif step % 5 == 0:
                room_height = previous_height + randint(95, 125)
            else:
                room_height = previous_height + randint(45, 78)

            if room_height > 660:
                break

            if step > 0:
                if randint(0, 4) == 0:
                    horizontal_direction *= -1
                horizontal_distance = (
                    randint(170, 250)
                    if step % 5 == 0
                    else randint(70, 155)
                )
                platform_x = previous_x + horizontal_direction * horizontal_distance
                if platform_x < 90:
                    platform_x = randrange(90, 280)
                    horizontal_direction = 1
                elif platform_x > 1190:
                    platform_x = randrange(1000, 1190)
                    horizontal_direction = -1
            else:
                platform_x = previous_x

            if room == 0 and step == 0:
                platform_x = 640
                platform_width = 220
            elif room <= 5:
                platform_width = randrange(150, 211, 5)
            elif room <= 12:
                platform_width = randrange(115, 171, 5)
            elif room <= 20:
                platform_width = randrange(85, 141, 5)
            else:
                platform_width = randrange(65, 111, 5)

            platforms.append(
                (room, platform_x, room_height, platform_width)
            )

            if room > 0 and step in (3, 7):
                jetpack_height = room_height + randint(120, 145)
                if jetpack_height < 650:
                    jetpack_branch_x = max(
                        70,
                        min(1210, platform_x + randint(-120, 120)),
                    )
                    jetpack_width = randrange(65, 105, 5)
                    platforms.append(
                        (
                            room,
                            jetpack_branch_x,
                            jetpack_height,
                            jetpack_width,
                        )
                    )

            if step in (2, 5, 8) and room_height < 600:
                branch_x = randrange(90, 1191)
                branch_height = room_height + randint(-35, 35)
                branch_height = max(20, min(650, branch_height))
                branch_width = randrange(70, 150, 5)
                platforms.append(
                    (room, branch_x, branch_height, branch_width)
                )

            previous_x = platform_x
            previous_height = room_height

        route_platforms = [
            platform
            for platform in platforms
            if platform[0] == room
        ]
        if route_platforms:
            previous_route_x = route_platforms[-1][1]
            previous_route_height = route_platforms[-1][2]

        if room in shelter_rooms:
            shelter_candidates = [
                platform
                for platform in platforms
                if platform[0] == room
                and SHELTER_HEIGHT + 40 <= platform[2] <= 720 - SHELTER_HEIGHT - 40
            ]
            shelter_platform = shelter_candidates[randrange(len(shelter_candidates))]
            shelter_x = shelter_platform[1]
            shelter_height = shelter_platform[2]
            shelter_platform_width = shelter_platform[3]
            if shelter_platform_width < 180:
                shelter_index = platforms.index(shelter_platform)
                platforms[shelter_index] = (
                    shelter_platform[0],
                    shelter_platform[1],
                    shelter_platform[2],
                    randrange(180, 241, 5),
                )
            shelters.append((room, shelter_x, shelter_height))

        battery_candidates = [
            platform
            for platform in platforms
            if platform[0] == room
            and platform[2] >= 110
            and platform[2] <= 620
        ]
        shelter_position = next(
            (
                (shelter_x, shelter_height)
                for shelter_room, shelter_x, shelter_height in shelters
                if shelter_room == room
            ),
            None,
        )
        if shelter_position:
            shelter_x, shelter_height = shelter_position
            battery_candidates = [
                platform
                for platform in battery_candidates
                if not (
                    abs(platform[1] - shelter_x) < 100
                    and abs(platform[2] - shelter_height) < 35
                )
            ]
        if room % 2 == 0 and battery_candidates:
            shuffle(battery_candidates)
            battery_platform = battery_candidates[0]
            batteries.append(
                (
                    room,
                    battery_platform[1],
                    battery_platform[2],
                )
            )

    if not batteries:
        batteries.append((0, 390, 130))

    return platforms, shelters, batteries


def get_support_height(player_x, player_height, platform_layout):
    supports = [0.0]
    for room, platform_x, room_height, platform_width in platform_layout:
        if abs(player_x - platform_x) <= platform_width / 2 + PLATFORM_EDGE_PADDING:
            supports.append(
                float(
                    room * CANVAS_HEIGHT
                    + room_height
                    + PLATFORM_RENDER_OFFSET_Y
                    + PLATFORM_CONTACT_OFFSET_Y
                )
            )
    reachable_supports = [
        support
        for support in supports
        if abs(player_height - support) <= 12.0
    ]
    if not reachable_supports:
        return None
    return max(reachable_supports)


def create_monsters(platform_layout, shelter_layout, battery_layout):
    protected_platforms = {
        tuple(location[:3]) for location in shelter_layout
    } | {
        tuple(location[:3]) for location in battery_layout
    }
    monsters = []
    for room in range(TOTAL_FLOORS):
        room_platforms = [
            platform for platform in platform_layout
            if platform[0] == room and tuple(platform[:3]) not in protected_platforms
        ]
        safe_platforms = [
            platform for platform in room_platforms
            if MONSTER_SIZE
            <= FLOOR_GROUND_Y + platform[2] + PLATFORM_RENDER_OFFSET_Y
            <= CANVAS_HEIGHT - MONSTER_SIZE
        ]
        if not safe_platforms:
            continue
        room_platforms = safe_platforms
        wide_platforms = [
            platform for platform in room_platforms
            if platform[3] >= MONSTER_SIZE + 40
        ]
        room_platforms = wide_platforms or room_platforms
        _, platform_x, room_height, platform_width = room_platforms[
            randrange(len(room_platforms))
        ]
        patrol_half_width = max(0, platform_width / 2 - MONSTER_SIZE / 2)
        monsters.append({
            "room": room,
            "x": float(platform_x),
            "y": FLOOR_GROUND_Y + room_height + PLATFORM_RENDER_OFFSET_Y + PLATFORM_HEIGHT / 2 + MONSTER_SIZE / 2 + MONSTER_PLATFORM_OFFSET_Y,
            "min_x": platform_x - patrol_half_width,
            "max_x": platform_x + patrol_half_width,
            "direction": 1 if randint(0, 1) else -1,
        })
    return monsters


def main():
    open_canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    pico2d_globals = pico2d.draw_rectangle.__globals__
    pico2d_globals["SDL_SetRenderDrawBlendMode"](
        pico2d_globals["renderer"],
        pico2d_globals["SDL_BLENDMODE_BLEND"],
    )
    try:
        timer_font = load_font(
            str(Path("C:/Windows/Fonts/malgun.ttf")),
            28,
        )
        warning_font = load_font(
            str(Path("C:/Windows/Fonts/malgun.ttf")),
            14,
        )
        background_image = load_image(
            str(Path(__file__).parent / "images" / "background" / "back.png")
        )
        floor_image = load_image(
            str(Path(__file__).parent / "images" / "world" / "sp1_floor_tile.png")
        )
        shelter_image = load_image(
            str(Path(__file__).parent / "images" / "world" / "shelter.png")
        )
        battery_image = load_image(
            str(Path(__file__).parent / "images" / "world" / "battery.png")
        )
        platform_image = load_image(
            str(Path(__file__).parent / "images" / "background" / "balpan_clean.PNG")
        )
        hud_frame_image = load_image(
            str(Path(__file__).parent / "images" / "hud" / "hud1_frame.PNG")
        )
        hud_fill_image = load_image(
            str(Path(__file__).parent / "images" / "hud" / "hud1_fill.PNG")
        )
        hp_empty_image = load_image(
            str(Path(__file__).parent / "images" / "hud" / "hud2_empty.PNG")
        )
        hp_full_image = load_image(
            str(Path(__file__).parent / "images" / "hud" / "hud2_full.PNG")
        )
        sprite_sheet = load_image(
            str(Path(__file__).parent / "images" / "robot" / "robot_animation_sheet.png")
        )
        jetpack_sheet = load_image(
            str(Path(__file__).parent / "images" / "robot" / "robot_jetpack_sheet.png")
        )
        attack_sheet = load_image(
            str(Path(__file__).parent / "images" / "robot" / "robot_attack_sheet.png")
        )
        monster_image = load_image(
            str(Path(__file__).parent / "images" / "monster.png.png")
        )
        player_x = CANVAS_WIDTH // 2
        platform_layout, shelter_layout, map_battery_layout = generate_random_map()
        monsters = create_monsters(platform_layout, shelter_layout, map_battery_layout)
        left_pressed = False
        right_pressed = False
        space_pressed = False
        jetpack_pressed = False
        attack_pressed = False
        is_attacking = False
        attack_hit = False
        attack_started_at = 0.0
        facing = 1
        was_moving = False
        was_falling = False
        is_airborne = False
        player_height = 0.0
        vertical_velocity = 0.0
        jump_started_at = 0.0
        boost_animation_start = 0.0
        fall_animation_start = 0.0
        landing_until = 0.0
        jetpack_fuel = JETPACK_FUEL_MAX
        jetpack_active = False
        hp = 3
        monster_contact_active = False
        player_knockback_direction = 0
        player_knockback_remaining = 0.0
        player_hit_started_at = -1.0
        collected_batteries = set()
        camera_room = 0
        day_elapsed = 0.0
        day_number = 1
        is_night = False
        game_over = False
        night_elapsed = 0.0
        shelter_rest_used = False
        shelter_warning_until = 0.0
        shelter_transition_until = 0.0
        fuel_was_full_or_above_zero = True
        previous_time = perf_counter()
        idle_animation_start = previous_time
        run_animation_start = previous_time
        game_running = True

        while game_running:
            current_time = perf_counter()
            delta_time = min(current_time - previous_time, 0.1)
            previous_time = current_time
            night_movement_allowed = (
                not game_over
                and (
                    shelter_transition_until <= 0
                    or perf_counter() >= shelter_transition_until
                )
            )

            for event in get_events():
                if event.type == SDL_QUIT:
                    game_running = False
                elif event.type == SDL_KEYDOWN:
                    if event.key == SDLK_ESCAPE:
                        game_running = False
                    elif event.key == SDLK_r:
                        player_x = CANVAS_WIDTH // 2
                        player_height = 0.0
                        vertical_velocity = 0.0
                        is_airborne = False
                        shelter_transition_until = 0.0
                        landing_until = 0.0
                        hp = 3
                        monster_contact_active = False
                        player_knockback_direction = 0
                        player_knockback_remaining = 0.0
                        player_hit_started_at = -1.0
                        jetpack_fuel = JETPACK_FUEL_MAX
                        fuel_was_full_or_above_zero = True
                        collected_batteries = set()
                        camera_room = 0
                        day_elapsed = 0.0
                        day_number = 1
                        is_night = False
                        game_over = False
                        night_elapsed = 0.0
                        shelter_rest_used = False
                        shelter_warning_until = 0.0
                        left_pressed = False
                        right_pressed = False
                        space_pressed = False
                        jetpack_pressed = False
                        attack_pressed = False
                        is_attacking = False
                        attack_hit = False
                        platform_layout, shelter_layout, map_battery_layout = generate_random_map()
                        monsters = create_monsters(platform_layout, shelter_layout, map_battery_layout)
                    elif event.key == SDLK_LEFT and night_movement_allowed:
                        left_pressed = True
                    elif event.key == SDLK_RIGHT and night_movement_allowed:
                        right_pressed = True
                    elif event.key == SDLK_SPACE and not space_pressed and night_movement_allowed:
                        space_pressed = True
                        if not is_airborne and current_time >= landing_until:
                            is_airborne = True
                            jump_started_at = current_time
                            vertical_velocity = JUMP_INITIAL_VELOCITY
                            landing_until = 0.0
                            was_falling = False
                    elif event.key == SDLK_x and not jetpack_pressed and night_movement_allowed:
                        jetpack_pressed = True
                        if jetpack_fuel > 0:
                            boost_animation_start = current_time
                            was_falling = False
                            if not is_airborne and current_time >= landing_until:
                                is_airborne = True
                                vertical_velocity = 0.0
                                landing_until = 0.0
                    elif event.key == SDLK_z and not attack_pressed and night_movement_allowed:
                        attack_pressed = True
                        if not is_attacking:
                            is_attacking = True
                            attack_hit = False
                            attack_started_at = current_time
                elif event.type == SDL_KEYUP:
                    if event.key == SDLK_LEFT:
                        left_pressed = False
                    elif event.key == SDLK_RIGHT:
                        right_pressed = False
                    elif event.key == SDLK_SPACE:
                        space_pressed = False
                    elif event.key == SDLK_x:
                        jetpack_pressed = False
                        if is_airborne and vertical_velocity > 0:
                            vertical_velocity = 0.0
                    elif event.key == SDLK_z:
                        attack_pressed = False

            if not game_running:
                break

            for monster in monsters:
                monster["x"] += monster["direction"] * MONSTER_SPEED * delta_time
                if monster["x"] >= monster["max_x"]:
                    monster["x"] = monster["max_x"]
                    monster["direction"] = -1
                elif monster["x"] <= monster["min_x"]:
                    monster["x"] = monster["min_x"]
                    monster["direction"] = 1

            if not game_over:
                if (
                    shelter_transition_until <= 0
                    or current_time >= shelter_transition_until
                ):
                    if shelter_transition_until > 0:
                        shelter_transition_until = 0.0
                        day_elapsed = 0.0
                        day_number += 1
                        is_night = False
                        night_elapsed = 0.0

                if (
                    not is_night
                    and shelter_transition_until <= 0
                ):
                    day_elapsed += delta_time
                    if day_elapsed >= DAY_DURATION:
                        day_elapsed = DAY_DURATION

                player_touching_shelter = False
                resting_shelter = None
                for shelter_room, shelter_x, shelter_height in shelter_layout:
                    if (
                        camera_room == shelter_room
                        and abs(player_x - shelter_x)
                        <= SHELTER_WIDTH / 2
                        and abs(
                            player_height
                            - (
                                shelter_room * CANVAS_HEIGHT
                                + shelter_height
                                + PLATFORM_RENDER_OFFSET_Y
                                + PLATFORM_CONTACT_OFFSET_Y
                            )
                        ) <= 18
                    ):
                        player_touching_shelter = True
                        resting_shelter = (
                            shelter_room,
                            shelter_x,
                            shelter_height,
                        )
                        break

                if (
                    player_touching_shelter
                    and not shelter_rest_used
                    and hp >= 2
                ):
                    shelter_rest_used = True
                    hp -= 2
                    if hp <= 0:
                        game_over = True
                    else:
                        shelter_transition_until = current_time + 2.0
                        if resting_shelter:
                            player_x = resting_shelter[1]
                            player_height = (
                                resting_shelter[0] * CANVAS_HEIGHT
                                + resting_shelter[2]
                                + PLATFORM_RENDER_OFFSET_Y
                                + PLATFORM_CONTACT_OFFSET_Y
                            )
                        else:
                            player_x = CANVAS_WIDTH // 2
                            player_height = 0.0
                        vertical_velocity = 0.0
                        is_airborne = False
                elif (
                    player_touching_shelter
                    and not shelter_rest_used
                    and hp < 2
                ):
                    shelter_warning_until = current_time + 2.0
                elif not player_touching_shelter:
                    shelter_rest_used = False

                if (
                    day_elapsed >= DAY_DURATION
                    and not player_touching_shelter
                ):
                    game_over = True

            if jetpack_pressed and jetpack_fuel > 0:
                jetpack_fuel = max(
                    0.0,
                    jetpack_fuel - JETPACK_FUEL_DRAIN_PER_SECOND * delta_time,
                )
                if jetpack_fuel <= 0 and fuel_was_full_or_above_zero:
                    hp = max(0, hp - 1)
                    fuel_was_full_or_above_zero = False
                    if hp > 0:
                        jetpack_fuel = JETPACK_FUEL_MAX
                        fuel_was_full_or_above_zero = True
                    else:
                        jetpack_fuel = 0.0
                        jetpack_pressed = False
                        game_over = True
            jetpack_active = (
                jetpack_pressed
                and jetpack_fuel > 0
                and hp > 0
                and night_movement_allowed
                and not game_over
            )

            direction = int(right_pressed) - int(left_pressed)
            remaining_day_seconds = max(
                0.0,
                DAY_DURATION - day_elapsed,
            )
            movement_speed_multiplier = (
                0.70
                if remaining_day_seconds <= 30.0
                else 1.0
            )
            knockback_active = player_knockback_remaining > 0.0
            hit_stun_active = (
                current_time - player_hit_started_at < PLAYER_HIT_STUN_DURATION
            )
            if (
                direction
                and night_movement_allowed
                and not knockback_active
                and not hit_stun_active
            ):
                facing = direction
                player_x = max(
                    PLAYER_MARGIN,
                    min(
                        CANVAS_WIDTH - PLAYER_MARGIN,
                        player_x
                        + direction
                        * PLAYER_SPEED
                        * movement_speed_multiplier
                        * delta_time,
                    ),
                )

            if knockback_active and night_movement_allowed:
                player_x = max(
                    PLAYER_MARGIN,
                    min(
                        CANVAS_WIDTH - PLAYER_MARGIN,
                        player_x
                        + player_knockback_direction
                        * PLAYER_KNOCKBACK_SPEED
                        * delta_time,
                    ),
                )
                player_knockback_remaining = max(
                    0.0,
                    player_knockback_remaining - delta_time,
                )

            if (
                not is_airborne
                and current_time >= landing_until
                and get_support_height(player_x, player_height, platform_layout) is None
            ):
                is_airborne = True
                vertical_velocity = 0.0

            if (
                not is_airborne
                and jetpack_active
                and current_time >= landing_until
            ):
                is_airborne = True
                vertical_velocity = 0.0
                landing_until = 0.0
                boost_animation_start = current_time

            if is_airborne and night_movement_allowed:
                previous_velocity = vertical_velocity
                if jetpack_active:
                    vertical_velocity = min(
                        vertical_velocity
                        + (JETPACK_THRUST - GRAVITY) * delta_time,
                        JETPACK_MAX_RISE_SPEED,
                    )
                else:
                    vertical_velocity = max(
                        vertical_velocity - GRAVITY * delta_time,
                        -MAX_FALL_SPEED,
                    )
                player_height += (
                    (previous_velocity + vertical_velocity) * 0.5 * delta_time
                )
                landed_platform_height = None
                if vertical_velocity < 0:
                    previous_height = player_height - (
                        (previous_velocity + vertical_velocity)
                        * 0.5
                        * delta_time
                    )
                    for room, platform_x, room_height, platform_width in platform_layout:
                        platform_height = (
                            room * CANVAS_HEIGHT
                            + room_height
                            + PLATFORM_RENDER_OFFSET_Y
                            + PLATFORM_CONTACT_OFFSET_Y
                        )
                        if (
                            abs(player_x - platform_x)
                            <= platform_width / 2 + PLATFORM_EDGE_PADDING
                            and previous_height >= platform_height
                            and player_height <= platform_height
                        ):
                            if (
                                landed_platform_height is None
                                or platform_height > landed_platform_height
                            ):
                                landed_platform_height = platform_height

                if landed_platform_height is not None:
                    player_height = landed_platform_height
                    vertical_velocity = 0.0
                    is_airborne = False
                    landing_until = current_time + LANDING_DURATION
                    idle_animation_start = current_time
                    was_moving = False
                    was_falling = False
                elif player_height <= 0 and vertical_velocity < 0:
                    player_height = 0.0
                    vertical_velocity = 0.0
                    is_airborne = False
                    landing_until = current_time + LANDING_DURATION
                    idle_animation_start = current_time
                    was_moving = False
                    was_falling = False

            if not is_airborne and landing_until and current_time >= landing_until:
                landing_until = 0.0

            if (
                is_attacking
                and current_time - attack_started_at >= ATTACK_TOTAL_DURATION
            ):
                is_attacking = False

            frame_width = FRAME_SIZE
            frame_height = FRAME_SIZE
            draw_width = PLAYER_SIZE
            draw_height = PLAYER_SIZE
            frame_image = sprite_sheet

            if is_attacking:
                attack_elapsed = current_time - attack_started_at
                frame_index = 0
                while (
                    frame_index < len(ATTACK_FRAME_DURATIONS) - 1
                    and attack_elapsed >= ATTACK_FRAME_DURATIONS[frame_index]
                ):
                    attack_elapsed -= ATTACK_FRAME_DURATIONS[frame_index]
                    frame_index += 1
                attack_frame_index = ATTACK_FRAME_SEQUENCE[frame_index]
                frame_left = ATTACK_FRAME_LEFTS[attack_frame_index]
                frame_bottom = 0
                frame_anchor_x = ATTACK_FRAME_ANCHOR_XS[attack_frame_index]
                frame_anchor_y = ATTACK_FRAME_ANCHOR_YS[attack_frame_index]
                frame_width = ATTACK_FRAME_WIDTH
                frame_height = ATTACK_FRAME_HEIGHT
                draw_width = round(
                    PLAYER_SIZE * ATTACK_FRAME_WIDTH / FRAME_SIZE
                )
                frame_image = attack_sheet
            elif is_airborne and jetpack_active:
                boost_elapsed = current_time - boost_animation_start
                if boost_elapsed < BOOST_STARTUP_DURATION:
                    boost_frame_index = 0
                elif boost_elapsed < (
                    BOOST_STARTUP_DURATION + BOOST_IGNITION_DURATION
                ):
                    boost_frame_index = 1
                else:
                    hover_elapsed = (
                        boost_elapsed
                        - BOOST_STARTUP_DURATION
                        - BOOST_IGNITION_DURATION
                    )
                    cycle_index = int(hover_elapsed / BOOST_FRAME_DURATION) % len(
                        BOOST_HOVER_FRAME_SEQUENCE
                    )
                    boost_frame_index = BOOST_HOVER_FRAME_SEQUENCE[cycle_index]
                frame_left = BOOST_FRAME_LEFTS[boost_frame_index]
                frame_bottom = 0
                frame_anchor_x = BOOST_FRAME_ANCHOR_XS[boost_frame_index]
                frame_anchor_y = BOOST_FRAME_ANCHOR_YS[boost_frame_index]
                frame_height = BOOST_FRAME_HEIGHT
                draw_height = round(
                    PLAYER_SIZE * BOOST_FRAME_HEIGHT / FRAME_SIZE
                )
                frame_image = jetpack_sheet
                was_falling = False
            elif is_airborne and vertical_velocity > 0:
                was_falling = False
                jump_elapsed = current_time - jump_started_at
                if jump_elapsed < JUMP_APEX_TIME:
                    frame_index = min(
                        int(jump_elapsed / JUMP_FRAME_DURATION),
                        len(JUMP_FRAME_LEFTS) - 1,
                    )
                    frame_left = JUMP_FRAME_LEFTS[frame_index]
                    frame_bottom = JUMP_FRAME_BOTTOM
                    frame_anchor_x = JUMP_FRAME_ANCHOR_XS[frame_index]
                    frame_anchor_y = JUMP_FRAME_ANCHOR_YS[frame_index]
                else:
                    frame_index = len(JUMP_FRAME_LEFTS) - 1
                    frame_left = JUMP_FRAME_LEFTS[frame_index]
                    frame_bottom = JUMP_FRAME_BOTTOM
                    frame_anchor_x = JUMP_FRAME_ANCHOR_XS[frame_index]
                    frame_anchor_y = JUMP_FRAME_ANCHOR_YS[frame_index]
            elif is_airborne:
                if not was_falling:
                    fall_animation_start = current_time
                was_falling = True
                fall_elapsed = current_time - fall_animation_start
                frame_index = min(
                    int(fall_elapsed / FALL_FRAME_DURATION),
                    len(FALL_FRAME_LEFTS) - 1,
                )
                frame_left = FALL_FRAME_LEFTS[frame_index]
                frame_bottom = FALL_FRAME_BOTTOM
                frame_anchor_x = FALL_FRAME_ANCHOR_XS[frame_index]
                frame_anchor_y = FALL_FRAME_ANCHOR_YS[frame_index]
            elif current_time < landing_until:
                frame_left = JUMP_FRAME_LEFTS[-1]
                frame_bottom = JUMP_FRAME_BOTTOM
                frame_anchor_x = JUMP_FRAME_ANCHOR_XS[-1]
                frame_anchor_y = JUMP_FRAME_ANCHOR_YS[-1]
            elif direction:
                if not was_moving:
                    run_animation_start = current_time
                frame_index = (
                    int((current_time - run_animation_start) / RUN_FRAME_DURATION)
                    % len(RUN_FRAME_LEFTS)
                )
                frame_left = RUN_FRAME_LEFTS[frame_index]
                frame_bottom = RUN_FRAME_BOTTOM
                frame_anchor_x = RUN_FRAME_ANCHOR_XS[frame_index]
                frame_anchor_y = RUN_FRAME_ANCHOR_YS[frame_index]
                was_moving = True
            else:
                if was_moving:
                    idle_animation_start = current_time
                frame_index = (
                    int((current_time - idle_animation_start) / IDLE_FRAME_DURATION)
                    % len(IDLE_FRAME_LEFTS)
                )
                frame_left = IDLE_FRAME_LEFTS[frame_index]
                frame_bottom = IDLE_FRAME_BOTTOM
                frame_anchor_x = IDLE_FRAME_ANCHOR_XS[frame_index]
                frame_anchor_y = IDLE_FRAME_ANCHOR_YS[frame_index]
                was_moving = False
            visual_anchor_x = (
                frame_width - frame_anchor_x if facing < 0 else frame_anchor_x
            )
            frame_x = round(
                player_x
                + (frame_width / 2 - visual_anchor_x)
                * PLAYER_SIZE
                / FRAME_SIZE
            )
            frame_y = round(
                FLOOR_GROUND_Y
                + (
                    frame_anchor_y
                    - IDLE_REFERENCE_ANCHOR_Y
                    + (FRAME_SIZE - frame_height) / 2
                )
                * PLAYER_SIZE
                / FRAME_SIZE
                + player_height
            )
            screen_character_top = frame_y + PLAYER_SIZE / 2
            camera_room = max(
                0,
                int(screen_character_top // CANVAS_HEIGHT),
            )
            camera_y = camera_room * CANVAS_HEIGHT
            for battery_index, (battery_room, battery_x, room_height) in enumerate(map_battery_layout):
                battery_screen_y = (
                    FLOOR_GROUND_Y
                    + room_height
                    + PLATFORM_HEIGHT / 2
                    + BATTERY_SIZE / 2
                )
                if (
                    battery_index not in collected_batteries
                    and (hp < HP_MAX or jetpack_fuel < JETPACK_FUEL_MAX)
                    and camera_room == battery_room
                    and abs(player_x - battery_x) < (PLAYER_SIZE + BATTERY_SIZE) / 2
                    and abs(frame_y - camera_y - battery_screen_y) < (PLAYER_SIZE + BATTERY_SIZE) / 2
                ):
                    if hp < HP_MAX:
                        hp += 1
                    jetpack_fuel = JETPACK_FUEL_MAX
                    fuel_was_full_or_above_zero = True
                    collected_batteries.add(battery_index)

            attack_elapsed = current_time - attack_started_at
            if (
                is_attacking
                and not attack_hit
                and ATTACK_ACTIVE_START <= attack_elapsed <= ATTACK_ACTIVE_END
                and not game_over
            ):
                for monster_index, monster in enumerate(monsters):
                    attack_distance = (monster["x"] - player_x) * facing
                    if (
                        monster["room"] == camera_room
                        and 0 <= attack_distance <= ATTACK_RANGE
                        and abs((frame_y - camera_y) - monster["y"])
                        <= (PLAYER_SIZE + MONSTER_HITBOX_HEIGHT) / 2
                    ):
                        del monsters[monster_index]
                        hp = min(HP_MAX, hp + 1)
                        attack_hit = True
                        break

            contacting_monster = next(
                (
                    monster for monster in monsters
                    if monster["room"] == camera_room
                    and abs(player_x - monster["x"])
                    <= (PLAYER_SIZE + MONSTER_HITBOX_WIDTH) / 2
                    and abs((frame_y - camera_y) - monster["y"])
                    <= (PLAYER_SIZE + MONSTER_HITBOX_HEIGHT) / 2
                ),
                None,
            )
            monster_touching = contacting_monster is not None
            if (
                monster_touching
                and not monster_contact_active
                and current_time - player_hit_started_at >= PLAYER_HIT_BLINK_DURATION
                and night_movement_allowed
                and not game_over
            ):
                hp = max(0, hp - 1)
                if player_x == contacting_monster["x"]:
                    player_knockback_direction = -contacting_monster["direction"]
                else:
                    player_knockback_direction = (
                        1 if player_x > contacting_monster["x"] else -1
                    )
                facing = player_knockback_direction
                player_knockback_remaining = PLAYER_KNOCKBACK_DURATION
                player_hit_started_at = current_time
                is_airborne = True
                vertical_velocity = max(
                    vertical_velocity,
                    PLAYER_HIT_BOUNCE_SPEED,
                )
                jump_started_at = current_time
                landing_until = 0.0
                was_falling = False
                if hp == 0:
                    game_over = True
                    jetpack_pressed = False
            monster_contact_active = monster_touching

            flip = "h" if facing < 0 else ""

            remaining_day_seconds = max(
                0.0,
                DAY_DURATION - day_elapsed,
            )
            screen_shake_x = 0
            screen_shake_y = 0
            if not game_over:
                if remaining_day_seconds <= 30.0:
                    shake_progress = (
                        30.0 - remaining_day_seconds
                    ) / 30.0
                    shake_amplitude = round(
                        2 + shake_progress * 2
                    )
                else:
                    shake_progress = 0.0
                    shake_amplitude = 0
                screen_shake_x = randint(-shake_amplitude, shake_amplitude)
                screen_shake_y = randint(-shake_amplitude, shake_amplitude)

            clear_canvas()
            background_image.draw(
                CANVAS_WIDTH / 2 + screen_shake_x,
                CANVAS_HEIGHT / 2 + screen_shake_y,
                CANVAS_WIDTH + 24,
                CANVAS_HEIGHT + 24,
            )
            if camera_room == 0:
                for floor_center_x in range(
                    0, CANVAS_WIDTH + FLOOR_TILE_WIDTH, FLOOR_TILE_WIDTH
                ):
                    floor_image.draw(
                        floor_center_x + screen_shake_x,
                        FLOOR_TILE_HEIGHT / 2
                        + FLOOR_TILE_OFFSET_Y
                        + screen_shake_y,
                        FLOOR_TILE_WIDTH,
                        FLOOR_TILE_HEIGHT,
                    )

            for platform_room, platform_x, room_height, platform_width in platform_layout:
                if camera_room != platform_room:
                    continue
                platform_y = (
                    FLOOR_GROUND_Y
                    + room_height
                    + PLATFORM_RENDER_OFFSET_Y
                )
                platform_image.draw(
                    platform_x + screen_shake_x,
                    platform_y + screen_shake_y,
                    platform_width + PLATFORM_EDGE_PADDING * 2,
                    12,
                )

            for monster in monsters:
                if monster["room"] != camera_room:
                    continue
                monster_image.composite_draw(
                    0,
                    "h" if monster["direction"] < 0 else "",
                    monster["x"] + screen_shake_x,
                    monster["y"] + screen_shake_y,
                    MONSTER_SIZE,
                    MONSTER_SIZE,
                )

            if remaining_day_seconds <= 60.0:
                elapsed_warning_seconds = 60.0 - remaining_day_seconds
                darkness_alpha = round(
                    min(255, elapsed_warning_seconds / 60.0 * 255)
                )
            else:
                darkness_alpha = 0

            if darkness_alpha > 0:
                draw_rectangle(
                    0,
                    0,
                    CANVAS_WIDTH,
                    CANVAS_HEIGHT,
                    8,
                    12,
                    28,
                    darkness_alpha,
                    True,
                )

            for shelter_room, shelter_x, shelter_height in shelter_layout:
                if camera_room != shelter_room:
                    continue
                shelter_platform_y = FLOOR_GROUND_Y + shelter_height
                shelter_image.draw(
                    shelter_x + screen_shake_x,
                    shelter_platform_y
                    - PLATFORM_HEIGHT / 2
                    + SHELTER_HEIGHT / 2
                    + screen_shake_y,
                    SHELTER_WIDTH,
                    SHELTER_HEIGHT,
                )
            for battery_index, (battery_room, battery_x, room_height) in enumerate(map_battery_layout):
                if (
                    camera_room == battery_room
                    and battery_index not in collected_batteries
                ):
                    battery_screen_y = (
                        FLOOR_GROUND_Y
                        + room_height
                        + PLATFORM_HEIGHT / 2
                        + BATTERY_SIZE / 2
                    )
                    battery_image.draw(
                        battery_x + screen_shake_x,
                        battery_screen_y + screen_shake_y,
                        BATTERY_SIZE,
                        BATTERY_SIZE,
                    )
            hit_elapsed = current_time - player_hit_started_at
            player_visible = not (
                0 <= hit_elapsed < PLAYER_HIT_BLINK_DURATION
                and int(hit_elapsed / PLAYER_HIT_BLINK_INTERVAL) % 2 == 1
            )
            if player_visible:
                frame_image.clip_composite_draw(
                    frame_left,
                    frame_bottom,
                    frame_width,
                    frame_height,
                    0,
                    flip,
                    frame_x + screen_shake_x,
                    frame_y - camera_y + screen_shake_y,
                    draw_width,
                    draw_height,
                )
            fuel_ratio = jetpack_fuel / JETPACK_FUEL_MAX
            fuel_fill_width = (HUD_WIDTH - 4) * fuel_ratio
            draw_rectangle(
                HUD_MARGIN,
                HUD_IMAGE_CENTER_Y - HUD_HEIGHT / 2,
                HUD_MARGIN + HUD_WIDTH,
                HUD_IMAGE_CENTER_Y + HUD_HEIGHT / 2,
                20,
                20,
                30,
                160,
                True,
            )
            hud_frame_image.draw(
                HUD_IMAGE_CENTER_X,
                HUD_IMAGE_CENTER_Y,
                HUD_WIDTH,
                HUD_HEIGHT,
            )
            if fuel_fill_width > 0:
                hud_fill_image.clip_draw(
                    0,
                    0,
                    round(371 * fuel_ratio),
                    27,
                    HUD_MARGIN + 2 + fuel_fill_width / 2,
                    HUD_IMAGE_CENTER_Y,
                    fuel_fill_width,
                    HUD_HEIGHT,
                )
            for hp_index in range(HP_MAX):
                hp_image = hp_full_image if hp_index < hp else hp_empty_image
                hp_center_x = (
                    HUD_MARGIN
                    + HP_ICON_SIZE / 2
                    + hp_index * (HP_ICON_SIZE + HP_ICON_SPACING)
                )
                hp_image.draw(
                    hp_center_x,
                    HP_Y,
                    HP_ICON_SIZE,
                    HP_ICON_SIZE,
                )
            remaining_seconds = max(
                0,
                int(DAY_DURATION - day_elapsed + 0.999),
            )
            remaining_minutes = remaining_seconds // 60
            remaining_remainder = remaining_seconds % 60
            timer_text = (
                f"[{day_number}일차] 폭풍까지 남은 시간 "
                f"{remaining_minutes:02d}:{remaining_remainder:02d}"
            )
            timer_text_width = sum(
                28 if "가" <= character <= "힣" else 14
                for character in timer_text
            )
            timer_font.draw(
                CANVAS_WIDTH - timer_text_width - 24,
                24,
                timer_text,
                (255, 255, 255),
            )
            if (
                shelter_warning_until > 0
                and current_time < shelter_warning_until
            ):
                warning_text = "[전지가 부족합니다. 최소 2칸 필요]"
                warning_width = sum(
                    14 if "가" <= character <= "힣" else 7
                    for character in warning_text
                )
                warning_font.draw(
                    CANVAS_WIDTH / 2 - warning_width / 2,
                    42,
                    warning_text,
                    (255, 80, 80),
                )
            if (
                shelter_transition_until > 0
                and current_time < shelter_transition_until
            ):
                transition_elapsed = 2.0 - (
                    shelter_transition_until - current_time
                )
                if transition_elapsed < 0.5:
                    transition_alpha = round(
                        transition_elapsed / 0.5 * 255
                    )
                elif transition_elapsed > 1.5:
                    transition_alpha = round(
                        (2.0 - transition_elapsed) / 0.5 * 255
                    )
                else:
                    transition_alpha = 255
                draw_rectangle(
                    0,
                    0,
                    CANVAS_WIDTH,
                    CANVAS_HEIGHT,
                    0,
                    0,
                    0,
                    transition_alpha,
                    True,
                )
                transition_text = "[폭풍을 피하는 중]"
                transition_width = sum(
                    28 if "가" <= character <= "힣" else 14
                    for character in transition_text
                )
                timer_font.draw(
                    CANVAS_WIDTH / 2 - transition_width / 2,
                    CANVAS_HEIGHT / 2,
                    transition_text,
                    (255, 255, 255),
                )
            if game_over:
                draw_rectangle(
                    0,
                    0,
                    CANVAS_WIDTH,
                    CANVAS_HEIGHT,
                    10,
                    10,
                    10,
                    180,
                    True,
                )
                game_over_lines = (
                    "[게임 오버]",
                    f"[당신의 기록 : {day_number}일차]",
                    "[R키 누르면 재시작]",
                )
                line_y = CANVAS_HEIGHT / 2 + 55
                for line in game_over_lines:
                    line_width = sum(
                        28 if "가" <= character <= "힣" else 14
                        for character in line
                    )
                    timer_font.draw(
                        CANVAS_WIDTH / 2 - line_width / 2,
                        line_y,
                        line,
                        (255, 255, 255),
                    )
                    line_y -= 42
            update_canvas()

            delay(1 / 60)
    finally:
        close_canvas()


if __name__ == "__main__":
    main()
