from pico2d import*

TUK_WIDTH,TUK_HEIGHT=1280,1023
open_canvas(TUK_WIDTH,TUK_HEIGHT)
tuk_ground=load_image('TUK_GROUND.png')

character = load_image('animation_sheet.png')

running=True


def handle_events():
    pass


while running:
    clear_canvas()
    tuk_ground.draw(TUK_WIDTH//2,TUK_HEIGHT//2)
    


    update_canvas()
    handle_events()
    


    delay(0.05)