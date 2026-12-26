from machine import Pin, I2C,ADC
from ssd1306 import SSD1306_I2C
import framebuf
from time import sleep
import time
import random
import _thread

i2c = I2C(0, scl = Pin(17), sda = Pin(16), freq=400000)

display = SSD1306_I2C(128, 64, i2c)

pass_ = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP) #pass = +
liar_ = machine.Pin(14, machine.Pin.IN, machine.Pin.PULL_UP) #liar = -
trig_ = machine.Pin(13, machine.Pin.IN, machine.Pin.PULL_UP) #trig = enter

shot_ = machine.Pin(18, machine.Pin.OUT)
shot_.off()

A_baterry = ADC(Pin(28)) # battery(+) - - - - (2000Ω) - - (ADC0) - - (5000Ω) - - - - baterry(-)
#--------------------------------- setup ^


with open('config.txt', 'r') as file:
    data = file.read()
    print('shoot time: ',data)
    common_time = data

#--------------------------------- variables ^
def irq_virtual(tipo='bool',val=0):
    dic = {1:True,0:False}
    if tipo == 'bool':
        INPUT = input('input: ')
        return dic[int(INPUT)]
    elif tipo == 'str':
        INPUT = input('input: ')
        return INPUT
    elif tipo == 'direct':
        return val
    else:
        print('valor del tipo inaceptable')
#--------------------------------- irq_virtual ^
def irq_():
    while True:
        if pass_.value() == 0:
            while pass_.value() == 0:
                time.sleep(0.1)
            return 'pass_'
        elif liar_.value() == 0:
            while liar_.value() == 0:
                time.sleep(0.1)
            return 'liar_'
        elif trig_.value() == 0:
            while trig_.value() == 0:
                time.sleep(0.1)
            return 'trig_'
        time.sleep(0.01)
#--------------------------------- irq_ ^
def shot(time):
    try:
        shot_.on()
        sleep(time*0.01)
        shot_.off()
    except:
        shot_.off()
        print('shot bug')
        exit()
#--------------------------------- shot ^
#--------------------------------- functions ^
    
def p_analog_battery():
    count = 0
    data_cont = []
    while True:
        
        while pass_.value() == 0 and liar_.value() == 0:
            count += 1
            time.sleep(0.1)
            
            if count >= 15:
                for i in range(15):
                    data = A_baterry.read_u16()
                    data_cont.append(data)
                    time.sleep(0.01)
                    
                result = round(((sum(data_cont)/len(data_cont))*2.28)/45083,3) 
                
                print(f'{result}v')
                display.text(f'{result}v',70,55)
                display.show()
                
                while pass_.value() == 0 and liar_.value() == 0:
                    time.sleep(0.1)
                break
            
        count = 0
        data_cont = []
        time.sleep(0.2)    
    
    
#--------------------------------- test_battery ^  
#--------------------------------- pararel_functions ^    
_thread.start_new_thread(p_analog_battery, ())

if liar_.value() == 0 and pass_.value() == 0:
    while True:
        display.fill(0)
        display.text('time for the',0,0)
        display.text('shoot(ms):',0,10)
        display.text(str(common_time),55,40)
        display.show()
        
        in_irq_ = irq_()
        if in_irq_ == 'pass_':
            with open('config.txt', 'r') as file:
                data = file.read()
                common_time = int(data) + 1
                
        elif in_irq_ == 'liar_':
            with open('config.txt', 'r') as file:
                data = file.read()
                common_time = int(data) - 1
                
        elif in_irq_ == 'trig_':
            shot(common_time)
            
        with open('config.txt', 'w') as file:
            file.write(str(common_time))
   
        
        
        
    
    
#--------------------------------- test_taser ^
while True:
    with open('skull.pbm', 'rb') as f:    
        f.readline() # number
        f.readline() # Creator
        f.readline() # Dimensions    
        sdata = bytearray(f.read())
    sfbuf = framebuf.FrameBuffer(sdata, 128, 64, framebuf.MONO_HLSB)
    #--------------------------------- skull ^
    #--------------------------------- images ^
    display.fill(0)
    with open('fox2.pbm', 'rb') as f:
        f.readline() # number
        f.readline() # Creator
        f.readline() # Dimensions
        data = bytearray(f.read())
        
    fbuf = framebuf.FrameBuffer(data, 128, 64, framebuf.MONO_HLSB)

    display.invert(1)
    display.blit(fbuf, -47,5)
    display.text('Taser bars',20,45)
    display.show()        
    time.sleep(1)#<- change this for 1      
          
            
    #--------------------------------- intro ^
    p_count = [1,2]
    p_dic = {1:'P1',2:'P2',3:'P3',4:'P4',5:'P5',6:'P6',7:'P7',8:'P8'}

    display.fill(0) 
    display.text('how many',0,0)
    display.text('players?: ',0,10)
    display.text(' P1 P2',10,30)
    display.show()
    display.invert(0) 
    while True:
      
        p_str = ''
        display.fill(0)
       
        display.text('how many',0,0)
        display.text('players?: ',0,10)
        
        in_irq_ = irq_()
        if in_irq_ == 'pass_':
            p_count.append(p_count[-1]+1)

        elif in_irq_ == 'liar_':
            p_count.pop(-1)
        
        elif in_irq_ == 'trig_':
            break

        if len(p_count) < 2:
            p_count = [1,2]
        elif len(p_count) > 8:
            p_count = [1,2,3,4,5,6,7,8]    

        for p in p_count:
            p_str = p_str + ' ' + p_dic[p]
            
        display.text(p_str[0:12],10,30)
        display.text(p_str[12:],10,50)
        
        
        display.show()
    print(p_str)
    #-----------------------------menu 'how many players?' ^
    display.fill(0)
    display.text('players on game:',0,0)
    display.text(str(len(p_count)),63,30)
    display.show()
    time.sleep(2)#<-- chance this for 2
    #----------------------------- menu 'how many players?' ^
    display.fill(0)    
    display.show()
    #---------------------------------
    random_shot = []
    remain_shots = []
    for i in range(len(p_count)):
        random_shot.append(random.choice([1,2,3,4,5,6]))
        remain_shots.append(6)
        
    #random_shot = [1,1] #<<------------------------------- delete this
    #remain_shots = [3,3]#<<------------------------------- delete this


    print('random shots: ',random_shot)
    print('remaining shots: ',remain_shots)

    #--------------------------------- prepare for game ^
    players = []
    for i in range(1,len(p_count)+1):
        players.append(p_dic[i])
    print('players:',players)
    #--------------------------------- players asignament ^    

    while True:
        
        with open('fox2.pbm', 'rb') as f:
            f.readline() # number
            f.readline() # Creator
            f.readline() # Dimensions
            data = bytearray(f.read())
            
        fbuf = framebuf.FrameBuffer(data, 128, 64, framebuf.MONO_HLSB)
        
        display.fill(0)
        display.blit(fbuf, 0,0)
        display.text('shot for:',0,0)
        shot_count = 0
        display.text(players[shot_count],25,25)
        display.show()    

        
        while True:
            in_irq_ = irq_()
            if in_irq_ == 'pass_':
                shot_count += 1

            elif in_irq_ == 'liar_':
                shot_count -= 1
            
            elif in_irq_ == 'trig_':
                break
            
            if shot_count < 0:
                shot_count = 0
            elif shot_count > len(players)-1:
                shot_count = len(players)-1
            
            display.fill(0)
            display.blit(fbuf, 0,0)
            display.text('shot for:',0,0)
            display.text(players[shot_count],25,25)
            display.show()
            
        print('shot for:',players[shot_count])
        
    #--------------------------------- shot for: ^
        display.fill(0)
        
        respective_shot = remain_shots[shot_count]
        respective_shot = 6 + 1 - remain_shots[shot_count]
        
        with open(f'shots{respective_shot}.pbm', 'rb') as f:
            f.readline() # number
            f.readline() # Creator
            f.readline() # Dimensions
            data1 = bytearray(f.read())
            
        fbuf = framebuf.FrameBuffer(data1, 128, 64, framebuf.MONO_HLSB)

        display.blit(fbuf,0,0)
        display.text(f'shot for: {players[shot_count]}',0,40)
        display.show()
        
        undo = False
        
        while True:
            in_irq_ = irq_()
            if in_irq_ == 'trig_':
                break
            if in_irq_ == 'pass_':
                undo = True
                break
            else:
                print('pull the trigger!')
                
        if undo == False:        
            print(random_shot[shot_count])
            print(remain_shots[shot_count])
            
            if random_shot[shot_count] == remain_shots[shot_count]:
                shot(int(common_time))
                display.fill(0)
                display.blit(sfbuf,0,0)
                display.text('dead',10,20)
                display.text(players[shot_count],15,30)
                display.show()
                random_shot.pop(shot_count)
                remain_shots.pop(shot_count)
                players.pop(shot_count)
                time.sleep(5)
            
            else:
                remain_shots[shot_count] = remain_shots[shot_count] - 1
                
                
                display.fill(0)
                
                respective_shot = remain_shots[shot_count]
                respective_shot = 6 + 1 - remain_shots[shot_count]
                
                with open(f'shots{respective_shot}.pbm', 'rb') as f:
                    f.readline() # number
                    f.readline() # Creator
                    f.readline() # Dimensions
                    data1 = bytearray(f.read())
                    
                fbuf = framebuf.FrameBuffer(data1, 128, 64, framebuf.MONO_HLSB)

                display.blit(fbuf,0,0)
                display.text(f'shot for: {players[shot_count]}',0,40)
                display.show()
                time.sleep(5)
                
            if len(players) == 1:
                
                while True:
                    display.fill(0)
                    for i in range(2):
                        with open('crown.pbm', 'rb') as f:
                            f.readline() # number
                            f.readline() # Creator
                            f.readline() # Dimensions
                            cdata = bytearray(f.read())
                            
                        cfbuf = framebuf.FrameBuffer(cdata, 128, 64, framebuf.MONO_HLSB)

                        display.invert(1)
                        if i % 2 ==0:
                            display.blit(cfbuf, 0,-5)
                        else:
                            display.blit(cfbuf, 0,-8)
                        display.text(f'winner: {players[-1]}',28,50)
                        display.show()
                        
                        time.sleep(0.4)
                        
                    if pass_.value() == 0:
                        break
                        
                break

    
    



    

    

  
    

