# Catchuccino

Catchuccino is a coffee-themed arcade game. Slide the grinder to catch falling Arabica, Robusta, and Liberica beans. Match the recipe exactly to brew a coffee and earn a point. Catch one bean too many and the run ends.

## Run locally

Run these commands with Python 3 from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 main.py
```

Press **Space** to start or restart. Move the **mouse** left and right to position the grinder.

## Source layout

- `main.py` runs the menus, bean-catching loop, recipes, and brewing sequence.
- `particles.py` handles brewing effects, `sprite.py` slices animation frames, and `text.py` renders text.
- `assets/` contains sprites, music, sound effects, and the game font.

## Font credit

Whacky Joe by VEXED is included unmodified under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Original font page](https://v3x3d.itch.io/whacky-joe)
