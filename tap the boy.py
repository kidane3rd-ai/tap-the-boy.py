import pgzrun
import random
WIDTH=500
HEIGHT=500
images=Actor("boy")
images.pos=200,200
message=""
def draw():
    screen.fill("LightGoldenrod")
    images.draw()
    screen.draw.text(message,center=(400,10),fontsize=30)

def on_mouse_down (pos):
   global message
   if images.collidepoint(pos):
       message="good shoot"
       images.x=random.randint(0,500) 
       images.y=random.randint(0,500)
   else:
       message="bad shoot"   



pgzrun.go()
