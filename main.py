import pygame
from pygame.locals import *
from sys import exit
import time
import random
import particles
import sprite
import text

pygame.init()
pygame.mixer.pre_init(44100, 16, 2, 4096)
pygame.mixer.set_num_channels(32)
pygame.mixer.init()

pygame.display.set_caption("Catchuccino")
pygame.display.set_icon(pygame.image.load('assets/images/icon.png'))
window = pygame.display.set_mode((768, 768))
display = pygame.Surface((256, 256))
dsp_w, dsp_h = display.get_size()
clock = pygame.time.Clock()

# VARIABLES
mouse_off = pygame.Vector2(dsp_w / window.get_width(),
                           dsp_h / window.get_height())

# CLASSES
class Bean:
    def __init__(self, pos, name):
        self.x, self.y = pos
        self.angle = random.randint(0, 360)
        self.name = name
        self.fall = 0.5
        self.fall_speed = 0.033

    def tick(self):
        self.fall += self.fall_speed
        self.y += self.fall
        self.angle += self.fall

# FUNCTIONS
def load_image(path):
    image = pygame.image.load(f'assets/images/{path}').convert_alpha()
    return image

def scale_image(image, scale):
    return pygame.transform.scale(image, (image.get_width() * scale, image.get_height() * scale))

def render_image(image, pos, angle=None, centered=(False, False)):
    x, y = pos
    if angle is not None:
        image = pygame.transform.rotate(image, angle)
        x -= image.get_width() / 2
        y -= image.get_height() / 2
    if centered[0]:
        x -= image.get_width() / 2
    if centered[1]:
        y -= image.get_height() / 2
    display.blit(image, (x, y))

def load_sound(path, volume=1.0):
    sound = pygame.mixer.Sound(f'assets/audio/{path}')
    sound.set_volume(volume)
    return sound

def get_events():
    keys_down = mb_down = []
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        elif event.type == KEYDOWN:
            keys_down.append(event.key)
        elif event.type == MOUSEBUTTONDOWN:
            mb_down.append(event.button)

    return keys_down, mb_down

def render_ol_text(surface, fill_color, outline_color, string, font, size, pos, centered=(False, False), alpha=255, thickness=1):
    x, y = pos
    text.render(surface, outline_color, string, font, size, (x + thickness, y), centered=centered, alpha=alpha)
    text.render(surface, outline_color, string, font, size, (x, y + thickness), centered=centered, alpha=alpha)
    text.render(surface, outline_color, string, font, size, (x - thickness, y), centered=centered, alpha=alpha)
    text.render(surface, outline_color, string, font, size, (x, y - thickness), centered=centered, alpha=alpha)
    text.render(surface, fill_color, string, font, size, pos, centered=centered, alpha=alpha)

# LOOPS
def menu():
    # SOUNDS
    main_music = load_sound('music/main.mp3', 0.2)

    # IMAGES
    bg_img = load_image('bg.png')

    # VARIABLES
    # ...

    main_music.play(-1)

    in_menu = True
    while in_menu:
        keys_down, mb_down = get_events()
        mouse = pygame.Vector2(pygame.mouse.get_pos())
        mouse.x *= mouse_off.x
        mouse.y *= mouse_off.y

        if K_SPACE in keys_down:
            in_menu = False

        # display.fill((0, 0, 0))
        render_image(bg_img, (0, 0))
        render_ol_text(display, (204, 158, 122), (77, 48, 46), "Catchuccino", 'whacky_joe.ttf',
                       32, (dsp_w / 2, dsp_h * 0.25), centered=(True, True), thickness=2)
        render_ol_text(display, (204, 158, 122), (77, 48, 46), "Press SPACE to play!", 'whacky_joe.ttf',
                       16, (dsp_w / 2, dsp_h / 2), centered=(True, True), thickness=1)

        window.blit(pygame.transform.scale(display, window.get_size()), (0, 0))
        pygame.display.flip()

        clock.tick(60)

    # RUN AFTER LOOP
    game()

def game():
    # IMAGES
    bg_img = load_image('bg.png')
    paper_img = load_image('paper.png')
    bean_imgs = [load_image('arabica.png'), load_image('robusta.png'), load_image('liberica.png')]
    # grinder_anim = load_image('grinder.png')
    grinder_anim = sprite.Anim(load_image('grinder.png'), (62, 75), 8)
    grinder_frame = 0
    grinder_timer = time.time()
    machine_img = load_image('machine.png')

    # SOUNDS
    catch_sfx = load_sound('sfx/catch_2.wav', 0.5)
    grinder_sfx = load_sound('sfx/grinder.wav')
    machine_sfx = load_sound('sfx/machine.wav', 0.2)

    # VARIABLES
    start_time = time.time()

    bean_amounts = [0, 0, 0]
    recipe = [random.randint(1, 5) for i in range(3)]

    beans = []
    beans.append(Bean((random.randint(0, dsp_w), -16), random.randint(0, 2)))

    grinder = pygame.Rect(0, dsp_h - 100, 32, 16)
    old_grinder_x = 0
    grinder_y = dsp_h - 119
    grinder_particles = particles.ParticleSystem(0, 0, (-24, 24), (0, 0), -0.1, 4, -0.1)
    grind_sfx_played = False
    grind_time = 0
    machine_time = 0
    machine_sfx_played = False

    machine_particles = particles.ParticleSystem(dsp_w / 2, dsp_h - 72 + 25, (-24, 24), (0, 0), -0.1, 4, -0.15)

    cutscene = False

    score = 0

    game_over = False

    in_game = True
    while in_game:
        keys_down, mb_down = get_events()
        mouse = pygame.Vector2(pygame.mouse.get_pos())
        mouse.x *= mouse_off.x
        mouse.y *= mouse_off.y

        if not game_over:
            grinder.x = mouse.x - grinder.w/2
            if cutscene and round(old_grinder_x) == dsp_w/2 and round(grinder_y) == dsp_h - 119 - 48:
                if grind_time == 0:
                    grind_time = time.time()
                if time.time() - grind_time <= 2.6:
                    if time.time() - grinder_timer > 0.1:
                        grinder_frame += 1
                        if grinder_frame == 8:
                            grinder_frame = 0
                        grinder_timer = time.time()
                    if not grind_sfx_played:
                        grinder_sfx.play()
                        grind_sfx_played = True
                    grinder_particles.append_particles(2)
                else:
                    if not machine_sfx_played:
                        grinder_frame = 0
                        machine_sfx.play()
                        machine_sfx_played = True
                        machine_time = time.time()
                    if time.time() - machine_time <= 3:
                        machine_particles.append_particles(1)
                    else:
                        grind_time = 0
                        grind_sfx_played = False
                        grinder_y = dsp_h - 119
                        grinder_particles.particles = []
                        machine_time = 0
                        machine_sfx_played = False
                        machine_particles.particles = []

                        score += 1
                        bean_amounts = [0, 0, 0]
                        recipe = [random.randint(1, 5) for i in range(3)]
                        cutscene = False

            render_image(bg_img, (0, 0))
            if not cutscene:
                render_image(paper_img, (0, 0))
                render_image(bean_imgs[0], (16, 16), centered=(True, True))
                render_ol_text(display, (204, 158, 122), (77, 48, 46), f'{bean_amounts[0]}/{recipe[0]}',
                               'whacky_joe.ttf', 16, (32, 16), centered=(False, True), thickness=1)
                render_image(bean_imgs[1], (16, 40), centered=(True, True))
                render_ol_text(display, (204, 158, 122), (77, 48, 46), f'{bean_amounts[1]}/{recipe[1]}',
                               'whacky_joe.ttf', 16, (32, 40), centered=(False, True), thickness=1)
                render_image(bean_imgs[2], (16, 64), centered=(True, True))
                render_ol_text(display, (204, 158, 122), (77, 48, 46), f'{bean_amounts[2]}/{recipe[2]}',
                               'whacky_joe.ttf', 16, (32, 64), centered=(False, True), thickness=1)
                render_ol_text(display, (204, 158, 122), (77, 48, 46), f"Score: {score}",
                               'whacky_joe.ttf', 16, (4, dsp_h - 24), thickness=1)
                for bean in beans:
                    bean.tick()
                    if grinder.collidepoint((bean.x, bean.y)) or bean.y >= dsp_h:
                        if bean.y <= dsp_h:
                            bean_amounts[bean.name] += 1
                            catch_sfx.play()
                            if bean_amounts[bean.name] > recipe[bean.name]:
                                game_over = True
                            if bean_amounts == recipe:
                                cutscene = True
                        beans.remove(bean)
                        beans.append(Bean((random.randint(0, dsp_w), -16), random.randint(0, 2)))
                    shadow_img = scale_image(bean_imgs[bean.name], 1)
                    shadow_img.fill((0, 0, 0), special_flags=BLEND_RGB_MULT)
                    shadow_img.fill((115, 77, 69), special_flags=BLEND_RGB_ADD)
                    render_image(shadow_img, (bean.x - 4, bean.y * 0.95 + dsp_h * 0.05), angle=bean.angle)
                    render_image(bean_imgs[bean.name], (bean.x, bean.y), angle=bean.angle)
                '''shadow_img = scale_image(grinder_anim.frames[grinder_frame], 1)
                shadow_img.fill((0, 0, 0), special_flags=BLEND_RGB_MULT)
                shadow_img.fill((115, 77, 69), special_flags=BLEND_RGB_ADD)
                render_image(shadow_img, (mouse.x + 2, dsp_h - 119 + 2), centered=(True, False))'''
                render_image(grinder_anim.frames[grinder_frame], (mouse.x, dsp_h - 119), centered=(True, False))
                old_grinder_x = mouse.x
            else:
                old_grinder_x += (dsp_w / 2 - old_grinder_x) / 16
                grinder_y += ((dsp_h - 119 - 48) - grinder_y) / 16
                render_image(machine_img, (dsp_w / 2, dsp_h - 72), centered=(True, False))
                machine_particles.tick()
                for i, particle in enumerate(machine_particles.particles):
                    if particle.y >= 218:
                        machine_particles.particles.pop(i)
                machine_particles.render(display, (77, 48, 46))
                grinder_particles.x, grinder_particles.y = old_grinder_x, grinder_y + 74
                grinder_particles.tick()
                for i, particle in enumerate(grinder_particles.particles):
                    if particle.y >= 193:
                        grinder_particles.particles.pop(i)
                grinder_particles.render(display, (77, 48, 46))
                render_image(grinder_anim.frames[grinder_frame], (old_grinder_x, grinder_y), centered=(True, False))
        else:
            if K_SPACE in keys_down:
                in_game = False
            render_image(bg_img, (0, 0))
            render_ol_text(display, (204, 158, 122), (77, 48, 46), "Game Over!", 'whacky_joe.ttf',
                           32, (dsp_w / 2, dsp_h / 3), centered=(True, True), thickness=2)
            render_ol_text(display, (204, 158, 122), (77, 48, 46), f"Score: {score}", 'whacky_joe.ttf',
                           16, (dsp_w / 2, dsp_h / 2), centered=(True, True), thickness=1)
            render_ol_text(display, (204, 158, 122), (77, 48, 46), "Press SPACE to restart!", 'whacky_joe.ttf',
                           16, (dsp_w / 2, dsp_h / 1.5), centered=(True, True), thickness=1)

        window.blit(pygame.transform.scale(display, window.get_size()), (0, 0))
        pygame.display.flip()

        clock.tick(60)

    # RUN AFTER LOOP
    game()

if __name__ == "__main__":
    menu()
