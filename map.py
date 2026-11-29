from random import randint, randrange, shuffle

from config import (
    CANVAS_HEIGHT,
    PLATFORM_EDGE_PADDING,
    PLATFORM_CONTACT_OFFSET_Y,
    PLATFORM_RENDER_OFFSET_Y,
    SHELTER_HEIGHT,
    TOTAL_FLOORS,
)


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
                platform_width = 220
            elif room <= 5:
                platform_width = randrange(150, 211, 5)
            elif room <= 12:
                platform_width = randrange(115, 171, 5)
            elif room <= 20:
                platform_width = randrange(85, 141, 5)
            else:
                platform_width = randrange(65, 111, 5)

            platforms.append((room, platform_x, room_height, platform_width))

            if room > 0 and step in (3, 7):
                jetpack_height = room_height + randint(120, 145)
                if jetpack_height < 650:
                    jetpack_branch_x = max(
                        70,
                        min(1210, platform_x + randint(-120, 120)),
                    )
                    platforms.append(
                        (
                            room,
                            jetpack_branch_x,
                            jetpack_height,
                            randrange(65, 105, 5),
                        )
                    )

            if step in (2, 5, 8) and room_height < 600:
                platforms.append(
                    (
                        room,
                        randrange(90, 1191),
                        max(20, min(650, room_height + randint(-35, 35))),
                        randrange(70, 150, 5),
                    )
                )

            previous_x = platform_x
            previous_height = room_height

        route_platforms = [platform for platform in platforms if platform[0] == room]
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
            if shelter_candidates:
                shelter_platform = shelter_candidates[randrange(len(shelter_candidates))]
                shelter_x = shelter_platform[1]
                shelter_height = shelter_platform[2]
                if shelter_platform[3] < 180:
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
            and 110 <= platform[2] <= 620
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
