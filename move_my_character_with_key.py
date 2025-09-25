from pico2d import*

TUK_WIDTH,TUK_HEIGHT=1280,1023
open_canvas(TUK_WIDTH,TUK_HEIGHT)
tuk_ground=load_image('TUK_GROUND.png')

character = load_image('animation_sheet.png')

act0=[(0,0,100,100),(100,0,100,100),(200,0,100,100),(300,0,100,100),
      (400,0,100,100),(500,0,100,100),(600,0,100,100),(700,0,100,100)]
act1=[(0,100,100,100),(100,100,100,100),(200,100,100,100),(300,100,100,100),
      (400,100,100,100),(500,100,100,100),(600,100,100,100),(700,100,100,100)]
act2=[(0,200,100,100),(100,200,100,100),(200,200,100,100),(300,200,100,100),
        (400,200,100,100),(500,200,100,100),(600,200,100,100),(700,200,100,100)]
act3=[(0,300,100,100),(100,300,100,100),(200,300,100,100),(300,300,100,100),
        (400,300,100,100),(500,300,100,100),(600,300,100,100),(700,300,100,100)]

running=True
x=TUK_WIDTH/4
y=TUK_HEIGHT/4
dir_x=0
dir_y=0
frame=0
face='right'
hide_cursor()

def handle_events():
    global running, dir_x,dir_y
    events=get_events()
    for event in events:
        if event.type==SDL_QUIT:
            running=False
        elif event.type==SDL_KEYDOWN:
            if event.key==SDLK_d:
                dir_x+=1
            elif event.key==SDLK_a:
                dir_x -=1
            elif event.key==SDLK_w:
                dir_y +=1
            elif event.key==SDLK_s:
                dir_y -=1
            elif event.key==SDLK_ESCAPE:
                running=False
        elif event.type==SDL_KEYUP:
            if event.key==SDLK_d:
                dir_x -=1
            elif event.key==SDLK_a:
                dir_x +=1
            elif event.key==SDLK_w:
                dir_y -=1
            elif event.key==SDLK_s:
                dir_y +=1



    pass


while running:
    clear_canvas()
    handle_events()
    x += dir_x *10
    y += dir_y *10
    if x<15:
        x=15
    elif x>1260:
        x=1260

    if y<160:
        y=160
    elif y>900:
        y=900




    tuk_ground.draw(TUK_WIDTH//2,TUK_HEIGHT//2)

    if dir_x>0:
        character.clip_draw(*act1[frame], x, y)
        face='right'

    elif dir_x<0:
        character.clip_draw(*act0[frame],x,y)
        face='left'
    elif dir_y>0 and face=='right':
        character.clip_draw(*act1[frame],x,y)
    elif dir_y>0 and face=='left':
        character.clip_draw(*act0[frame],x,y)
    elif dir_y<0 and face=='left':
        character.clip_draw(*act0[frame],x,y)
    elif dir_y<0 and face=='right':
        character.clip_draw(*act1[frame],x,y)
    else:
        if face=='right':
            character.clip_draw(*act3[frame],x,y)
        else:
            character.clip_draw(*act2[frame],x,y)


    update_canvas()
    frame=(frame+1)%8
    delay(0.1)

close_canvas()










