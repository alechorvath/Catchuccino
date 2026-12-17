# Catchuccino

![Catchuccino cover art with a pixel-art grinder, falling bean, and cup of coffee](docs/images/catchuccino-cover.png)

Catchuccino is a coffee-themed arcade game created by BigAl25 for [Jame Gam #29](https://itch.io/jam/jame-gam-29/rate/2135719). Slide the grinder to catch falling Arabica, Robusta, and Liberica beans. Match the recipe exactly to brew a coffee and earn a point. Catch one bean too many and the run ends.

Jame Gam #29: **#2 in Graphics** and **#11 overall**. The jam had 121 entries; this result is based on 8 ratings. [Results](https://itch.io/jam/jame-gam-29/rate/2135719)

[Catchuccino on itch.io](https://bigal25.itch.io/catchuccino)

## Run from source

Run these commands with Python 3 from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 main.py
```

## Controls

Press **Space** to start or restart. Move the **mouse** left and right to position the grinder.

![Catchuccino gameplay showing the grinder catching beans beneath the recipe counters](docs/images/catchuccino-gameplay.gif)

## Source layout

- `main.py` runs the menus, bean-catching loop, recipes, and brewing sequence.
- `particles.py` handles brewing effects, `sprite.py` slices animation frames, and `text.py` renders text.
- `assets/` contains sprites, music, sound effects, and the game font.

## Font credit

Whacky Joe by VEXED is included unmodified under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Original font page](https://v3x3d.itch.io/whacky-joe)
