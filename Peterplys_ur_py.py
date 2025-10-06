import pygame
import math
from datetime import datetime

pygame.init() 

screen_size = (1000, 1000) #Definere skærmstørrelse som tuple
screen = pygame.display.set_mode((1000, 1000)) #1000x1000 pixels vindue

font = pygame.font.Font(None, 44) #Definere font og skrift størrelse til tallene i uret.
pygame.display.set_caption("Peter Plys ur") # Sætter vinduets titel

#Definere farver med RGB værdier til tegning
Gul = (255, 215, 0)
M_Gul = (218, 165, 32)
Rød = (220, 20, 60)
Sort = (0, 0, 0)
Hvid = (255, 255, 255)
Pink = (255, 182, 193)
Brun = (139, 69, 19)
Grøn = (124, 252, 0)
Blå = (135, 206, 235)
M_Blå = (108, 164, 188)



# Funktion til at tegne peter plys
def draw_plys(screen, center_x, center_y, scale=2): #Anvender scale= for lettere at kunne ændre størrelsen på alle delene.
    # Anvender center_x og center_y som midtpunkt som defineres ved kald af funktionen.
    # Anvender center_x og center_y i kombination med int(x*scale) i center/placeringsdelen, for at sikre at de flytter sig korrekt i forhold til hinanden, når størrelsen justeres.
    s = scale
    
    #Hoved
    hoved_radius = int(90 * s)
    pygame.draw.circle(screen, Gul, (center_x, center_y - int(5 * s)), hoved_radius)
    pygame.draw.circle(screen, M_Gul, (center_x, center_y - int(5 * s)), hoved_radius, 3)
    
    #Øre
    øre_radius = int(28 * s)
    v_øre = (center_x - int(60 * s), center_y - int(60 * s))
    h_øre = (center_x + int(60 * s), center_y - int(60 * s))
    pygame.draw.circle(screen, Gul, v_øre, øre_radius)
    pygame.draw.circle(screen, Gul, h_øre, øre_radius)
    pygame.draw.circle(screen, M_Gul, v_øre, øre_radius, 2)
    pygame.draw.circle(screen, M_Gul, h_øre, øre_radius, 2)
    
    #Indre øre
    pygame.draw.circle(screen, Pink, v_øre, int(14 * s))
    pygame.draw.circle(screen, Pink, h_øre, int(14 * s))
    
    #Øjne
    øje_radius = int(8 * s)
    V_øje = (center_x - int(28 * s), center_y - int(20 * s))
    R_øje = (center_x + int(28 * s), center_y - int(20 * s))
    pygame.draw.circle(screen, Sort, V_øje, øje_radius)
    pygame.draw.circle(screen, Sort, R_øje, øje_radius)
    
    #Øje highlight
    pygame.draw.circle(screen, Hvid, (V_øje[0] + int(3 * s), V_øje[1] - int(3 * s)), int(3 * s))
    pygame.draw.circle(screen, Hvid, (R_øje[0] + int(3 * s), R_øje[1] - int(3 * s)), int(3 * s))
    
    #Næse
    næse = (center_x, center_y)
    pygame.draw.circle(screen, Sort, næse, int(5 * s))
    
    #Mund 
    mund_center_y = center_y + int(15 * s)
    mund_punkter = [] # Laver en tom liste med punkter til munden.
    for i in range(-25, 26, 2):
        x = center_x + int(i * s) # x koordinatet går fra -25 til 25.
        y = mund_center_y - int(0.015 * i * i * s) # y koordinatet laves som en parabel for at give peter plys en smilende mund.
        mund_punkter.append((x, y)) # Tilføjer punktet til listen
    
    if len(mund_punkter) > 1: #Sikrer at der er mere end 1 punkt i listen før den begynder at tegne.
        pygame.draw.lines(screen, Sort, False, mund_punkter, int(4 * s))
    
    # Kroppen
    Krop_width = int(140 * s)
    Krop_height = int(120 * s)
    Krop_rect = pygame.Rect(center_x - Krop_width//2, center_y + int(25 * s), Krop_width, Krop_height)
    pygame.draw.ellipse(screen, Rød, Krop_rect)
    pygame.draw.ellipse(screen, Brun, Krop_rect, 3)
    
    #Arme
    arm_width = int(35 * s)
    arm_height = int(65 * s)
    
    #V arm
    V_arm_rect = pygame.Rect(center_x - int(100 * s), center_y + int(45 * s), arm_width, arm_height)
    pygame.draw.ellipse(screen, Gul, V_arm_rect)
    pygame.draw.ellipse(screen, M_Gul, V_arm_rect, 2)
    #H arm
    H_arm_rect = pygame.Rect(center_x + int(65 * s), center_y + int(45 * s), arm_width, arm_height)
    pygame.draw.ellipse(screen, Gul, H_arm_rect)
    pygame.draw.ellipse(screen, M_Gul, H_arm_rect, 2)
    
    #Ben
    ben_width = int(40 * s)
    ben_height = int(60 * s)
    #V
    V_ben_rect = pygame.Rect(center_x - int(40 * s), center_y + int(125 * s), ben_width, ben_height)
    pygame.draw.ellipse(screen, Gul, V_ben_rect)
    pygame.draw.ellipse(screen, M_Gul, V_ben_rect, 2)
    #H
    H_ben_rect = pygame.Rect(center_x + int(0 * s), center_y + int(125 * s), ben_width, ben_height)
    pygame.draw.ellipse(screen, Gul, H_ben_rect)
    pygame.draw.ellipse(screen, M_Gul, H_ben_rect, 2)


start_position = (screen_size[0]/2, screen_size[1]/2)   #Midt på skærmen
radius = 450 # Radius af uret




# Animations loop
run_flag = True
while run_flag is True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run_flag = False

    screen.fill(Blå) # Wipe tegningen hver frame

    #Henter det aktuelle tidspunkt
    tid_nu = datetime.now()
    time = tid_nu.hour % 12  # Konverter til 12-timers format 
    min = tid_nu.minute # Henter minutter 
    sek = tid_nu.second # Henter sekunder

    pygame.draw.circle(screen, Grøn, start_position, radius, 0) # Tegner baggrunden af uret

    #Tegner Peter plys bag uret
    draw_plys(screen, int(start_position[0]), int(start_position[1]))

    #Tegner uret
    pygame.draw.circle(screen, Sort, start_position, radius, 5) # Tegner omkredsen af uret

        #Tegner minut interval linjer
    for vinkel in range(0, 360, 6):   # Loop fra vinkel 0 til 360, med spring på 360/60 = 6 grader
        # Beregner hvor linjerne skal starte - indersiden
        indre_radius = radius * 0.97
        start_offset = [indre_radius*math.cos(math.radians(vinkel)), -indre_radius*math.sin(math.radians(vinkel))] # Beregn x og y offset fra midten
        start_position_indre = (start_position[0]+start_offset[0], start_position[1]+start_offset[1]) # Beregn startpositionen

        # Beregner hvor linjerne skal slutte - ydersiden
        ydre_radius = radius * 1.008
        slut_offset = [ydre_radius*math.cos(math.radians(vinkel)), -ydre_radius*math.sin(math.radians(vinkel))] # Beregn x og y offset fra midten
        slut_position = (start_position[0]+slut_offset[0], start_position[1]+slut_offset[1]) # Beregn slutpositionen
        pygame.draw.line(screen, Sort, start_position_indre, slut_position, 2) # Tegn linjerne


    #Tegner time interval linjer
    for vinkel in range(0, 360, 30):   # Loop fra vinkel 0 til 360, med spring på 30 grader
        # Beregner hvor linjerne skal starte - indersiden
        indre_radius = radius * 0.9
        start_offset = [indre_radius*math.cos(math.radians(vinkel)), -indre_radius*math.sin(math.radians(vinkel))] # Beregn x og y offset fra midten
        start_position_indre = (start_position[0]+start_offset[0], start_position[1]+start_offset[1]) # Beregn startpositionen

        # Beregner hvor linjerne skal slutte - ydersiden
        ydre_radius = radius * 1.02
        slut_offset = [ydre_radius*math.cos(math.radians(vinkel)), -ydre_radius*math.sin(math.radians(vinkel))] # Beregn og x og y offset fra midten
        slut_position = (start_position[0]+slut_offset[0], start_position[1]+slut_offset[1]) # Beregn slutpositionen
        pygame.draw.line(screen, Sort, start_position_indre, slut_position, 7) # Tegn outline af linjerne
        pygame.draw.line(screen, Pink, start_position_indre, slut_position, 5) # Tegn linjerne

        # Skrive timetal
        ur_tal = int((90 - vinkel) % 360/30) # Remainder - konverterer vinkel til time tal 
        if ur_tal == 0: ur_tal = 12  # Assignment - Hvis 0, så er det 12 istedet.
        ur_text = font.render(str(ur_tal), True, Sort) # Render teksten
        ur_text_radius = radius * 1.07
        ur_text_offset = [ur_text_radius* math.cos(math.radians(vinkel)), -ur_text_radius * math.sin(math.radians(vinkel))]
        ur_text_pos = (start_position[0] + ur_text_offset[0], start_position[1] + ur_text_offset[1])
        ur_text_rect = ur_text.get_rect(center=(ur_text_pos))
        screen.blit(ur_text, ur_text_rect)

        

    
    #Sekunder viser
    sek_vinkel=90-(sek*6) # Beregn vinklen for sekundviseren. Trækker 90 grader fra, for at starte ved toppen.
    sek_længde=radius*0.95 # Længden af sekundviseren
    slut_offset=[sek_længde*math.cos(math.radians(sek_vinkel)), -sek_længde*math.sin(math.radians(sek_vinkel))] # Beregn x og y offset fra midten
    slut_position=(start_position[0]+slut_offset[0], start_position[1]+slut_offset[1]) # Beregn slutpositionen
    pygame.draw.line(screen, Sort, start_position, slut_position, 6) # Tegn sekundviseren
    pygame.draw.line(screen, M_Gul, start_position, slut_position, 4) # Tegn sekundviseren
    
        

    #Time viser
    time_vinkel=90-(time*30) # Beregn vinklen for timeviseren. Trækker 90 grader fra, for at starte ved toppen.
    time_længde=radius*0.65 # Længden af timeviseren
    slut_offset=[time_længde*math.cos(math.radians(time_vinkel)), -time_længde*math.sin(math.radians(time_vinkel))] # Beregn x og y offset fra midten
    slut_position=(start_position[0]+slut_offset[0], start_position[1]+slut_offset[1]) # Beregn slutpositionen
    pygame.draw.line(screen, Sort, start_position, slut_position, 16) # Outline af timeviser
    pygame.draw.line(screen, Gul, start_position, slut_position, 14) # Tegner timeviseren

    #Minut viser
    min_vinkel=90-(min*6) # Beregn vinklen for minutviseren. Trækker 90 grader fra, for at starte ved toppen.
    min_længde=radius*0.90 # Længden af minutviseren
    slut_offset=[min_længde*math.cos(math.radians(min_vinkel)), -min_længde*math.sin(math.radians(min_vinkel))] # Beregn x og y offset fra midten
    slut_position=(start_position[0]+slut_offset[0], start_position[1]+slut_offset[1]) # Beregn slutpositionen
    pygame.draw.line(screen, Sort, start_position, slut_position, 9) # Outline af minutviseren
    pygame.draw.line(screen, Rød, start_position, slut_position, 7) # Tegner minutviseren


    pygame.time.wait(1000) # Vent 1 sekund før næste frame
    pygame.display.flip() # Refresh skærmen så tegningen viser sig.
    

pygame.quit()  # Close the Pygame window and quit the program