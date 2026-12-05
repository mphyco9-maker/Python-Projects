import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Ellipse
from matplotlib.collections import LineCollection

np.random.seed(42)

fig, ax = plt.subplots(figsize=(14, 8), dpi=100)

fig.patch.set_facecolor("#080c14")
ax.set_facecolor("#111925")

ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.axis("off")

ax.fill_between(
    [0, 16], 0, 1.05,
    color="#202a24"
)

ax.fill_between(
    [0, 16], 1.05, 1.15,
    color="#344039",
    alpha=0.8
)

clouds = []

for i in range(45):

    x = np.random.uniform(-1, 17)
    y = np.random.uniform(6.5, 8.8)

    w = np.random.uniform(1.2, 3.5)
    h = np.random.uniform(0.4, 1.2)

    cloud = Ellipse(
        (x, y),
        w, h,
        color=np.random.choice([
            "#202a36",
            "#293441",
            "#18212c",
            "#35404a"
        ]),
        alpha=0.85,
        zorder=1
    )

    ax.add_patch(cloud)
    clouds.append(cloud)

cloud_base = Ellipse(
    (8, 7.0),
    9, 1.5,
    color="#171f2a",
    alpha=0.75,
    zorder=2
)

ax.add_patch(cloud_base)

rain_count = 1800

rain_x = np.random.uniform(0, 16, rain_count)
rain_y = np.random.uniform(0, 9, rain_count)

rain = ax.scatter(
    rain_x,
    rain_y,
    s=2,
    color="#a8c5df",
    alpha=0.42,
    zorder=8
)

rain_streaks = LineCollection(
    [],
    colors="#9dbbd7",
    linewidths=0.65,
    alpha=0.45,
    zorder=8
)

ax.add_collection(rain_streaks)

outer_funnel = ax.fill(
    [], [],
    color="#65717b",
    alpha=0.48,
    zorder=4
)[0]

middle_funnel = ax.fill(
    [], [],
    color="#303a45",
    alpha=0.80,
    zorder=5
)[0]

inner_funnel = ax.fill(
    [], [],
    color="#151e29",
    alpha=0.75,
    zorder=6
)[0]

wind_lines = []

for i in range(15):

    line, = ax.plot(
        [], [],
        color=np.random.choice([
            "#8d9aa4",
            "#aab6c0",
            "#5d7181",
            "#c0cbd1"
        ]),
        linewidth=np.random.uniform(0.7, 2),
        alpha=np.random.uniform(0.15, 0.4),
        zorder=7
    )

    wind_lines.append(line)

debris_count = 350

debris_angle = np.random.uniform(
    0, 2*np.pi, debris_count
)

debris_radius = np.random.uniform(
    0.15, 1.3, debris_count
)

debris_height = np.random.uniform(
    0.05, 0.9, debris_count
)

debris_sizes = np.random.uniform(
    2, 18, debris_count
)

debris = ax.scatter(
    np.random.uniform(3, 5, debris_count),
    np.random.uniform(1, 2, debris_count),
    s=debris_sizes,
    c=np.random.choice(
        ["#514b40", "#756b58", "#a0957c"],
        debris_count
    ),
    alpha=0.5,
    zorder=9
)

particle_count = 100

particle_angle = np.random.uniform(
    0, 2*np.pi, particle_count
)

particles = ax.scatter(
    np.random.uniform(3, 5, particle_count),
    np.random.uniform(1, 4, particle_count),
    s=np.random.uniform(3, 12, particle_count),
    color="#c4b49a",
    alpha=0.65,
    zorder=10
)

mist = ax.scatter(
    np.random.uniform(3, 5, 150),
    np.random.uniform(1.05, 1.5, 150),
    s=np.random.uniform(10, 50, 150),
    color="#a49d8c",
    alpha=0.12,
    zorder=3
)

lightning, = ax.plot(
    [], [],
    color="#e4f5ff",
    linewidth=2.5,
    alpha=0,
    zorder=12
)

def animate(frame):

    t = frame * 0.035

    center_x = 3.0 + 0.018 * frame

    ground_y = 1.15
    height = 5.2

    z = np.linspace(0, 1, 220)

    y = ground_y + height * z

    width = (
        0.16
        + 1.45 * np.sin(z * np.pi / 2)**1.3
        * (1 - 0.18*z)
    )

    turbulence = (
        0.07 * np.sin(9*z + t*4)
        + 0.045 * np.sin(19*z - t*3)
        + 0.025 * np.sin(33*z + t*5)
    )

    left = center_x - width/2 + turbulence

    right = center_x + width/2 - turbulence

    outer_funnel.set_xy(
        np.column_stack((
            np.concatenate([left - 0.12, right[::-1] + 0.12]),
            np.concatenate([y, y[::-1]])
        ))
    )

    middle_funnel.set_xy(
        np.column_stack((
            np.concatenate([left, right[::-1]]),
            np.concatenate([y, y[::-1]])
        ))
    )

    inner_width = width * 0.55

    inner_funnel.set_xy(
        np.column_stack((
            np.concatenate([
                center_x-inner_width/2,
                (center_x+inner_width/2)[::-1]
            ]),
            np.concatenate([y, y[::-1]])
        ))
    )


    for i, line in enumerate(wind_lines):

        zz = np.linspace(0.08, 0.98, 140)

        radius = (
            0.16 + 1.4 *
            np.sin(zz*np.pi/2)**1.3
        )

        angle = (
            zz*8*np.pi
            + t*7
            + i*0.55
        )

        x = (
            center_x
            + radius*np.sin(angle)
            + 0.08*np.sin(zz*22+t*5+i)
        )

        yy = ground_y + height*zz

        if i % 3 == 0:
            mask = (zz > 0.15) & (zz < 0.85)
            x = x[mask]
            yy = yy[mask]

        line.set_data(x, yy)

    angle = debris_angle + t*10

    radius = debris_radius * (
        0.8 + 0.25*np.sin(t*4+debris_angle)
    )

    debris_x = (
        center_x
        + radius*np.cos(angle)
    )

    debris_y = (
        ground_y
        + debris_height
        + 0.15*np.sin(angle*2)
    )

    debris.set_offsets(
        np.column_stack((debris_x, debris_y))
    )

    p_angle = particle_angle + t*9

    p_radius = np.random.uniform(
        0.3, 1.5, particle_count
    )

    px = center_x + p_radius*np.cos(p_angle)

    py = (
        ground_y
        + np.random.uniform(0.3, 3.5, particle_count)
    )

    particles.set_offsets(
        np.column_stack((px, py))
    )

    mx = center_x + np.random.normal(
        0, 0.9, 150
    )

    my = ground_y + np.random.uniform(
        0, 0.45, 150
    )

    mist.set_offsets(
        np.column_stack((mx, my))
    )

    rain_y[:] -= np.random.uniform(
        0.22, 0.48, rain_count
    )

    reset = rain_y < 0

    rain_y[reset] = np.random.uniform(
        8.5, 9.5, np.sum(reset)
    )

    rain_x[reset] = np.random.uniform(
        0, 16, np.sum(reset)
    )

    rain.set_offsets(
        np.column_stack((rain_x, rain_y))
    )

    segments = [
        [(x, yy), (x, yy+0.30)]
        for x, yy in zip(rain_x, rain_y)
    ]

    rain_streaks.set_segments(segments)

    if frame % 110 in (0, 1, 2):

        lx = [
            11.0, 10.8, 11.15,
            10.95, 11.25, 11.0
        ]

        ly = [
            8.6, 8.1, 7.7,
            7.2, 6.8, 6.3
        ]

        lightning.set_data(lx, ly)
        lightning.set_alpha(0.95)

    else:
        lightning.set_alpha(0)

    for i, cloud in enumerate(clouds):

        old_x, old_y = cloud.center

        cloud.center = (
            old_x + 0.003,
            old_y + 0.001*np.sin(t+i)
        )

        if old_x > 17:
            cloud.center = (-1, old_y)

    return (
        outer_funnel,
        middle_funnel,
        inner_funnel,
        debris,
        particles,
        mist,
        rain,
        rain_streaks,
        lightning,
        *wind_lines
    )

ani = FuncAnimation(
    fig,
    animate,
    frames=400,
    interval=40,
    blit=False
)

print("Rendering realistic tornado...")

ani.save(
    "realistic_tornado_storm.gif",
    writer="pillow",
    fps=25,
    dpi=100
)

print("Animation saved successfully!")

plt.show()