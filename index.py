import cv2
import mediapipe as mp
import numpy as np
import random
import time

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(min_detection_confidence = 0.7,
                       min_tracking_confidence = 0.7,
                       max_num_hands = 1)

cap = cv2.VideoCapture(0)
cap.set(3, 1280)   # Width
cap.set(4, 720)   

gesture = ""
computer_move = ""
result = ""
last_time = time.time()

moves = ["Rock","Paper","Scissors"]

your_score = 0
computer_score = 0
rounds = 0
total_rounds=10
game_over = False

def get_hand_sign(lm):
    fingers = []
    if (lm[4].x < lm[3].x):
        fingers.append(1)
    else:
        fingers.append(0)    

    for tip in [8,12,16,20]:
        if lm[tip].y < lm[tip-2].y :
            fingers.append(1)
        else :
            fingers.append(0) 

    total = fingers.count(1)

    if total == 0:
        return "Rock"
    elif total == 5:
        return "Paper"
    elif total == 2 :
        return "Scissors"
    else:
        return "Unknown"

def get_winner(player,computer):
    if player == computer :
        return "Draw"
    if (player == "Rock" and computer == "Scissors") or \
       (player == "Scissors" and computer == "Paper") or \
       (player == "Paper" and computer == "Rock"):
        return "You Win"
    else:
        return "Computer Win"

while True:
    success,img =cap.read()
    rgb = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    hands_output = hands.process(rgb)

    h,w,c =img.shape

    if hands_output.multi_hand_landmarks:
        for handLms in hands_output.multi_hand_landmarks:

            mp_drawing.draw_landmarks(img,handLms,mp_hands.HAND_CONNECTIONS)
            lmList = handLms.landmark   # 👈 this line replaces the loop
            gesture = get_hand_sign(lmList)
    else:
        gesture = ""

    if not game_over and  time.time() - last_time > 2:
        computer_move = random.choice(moves)    
        if gesture in moves :
            result = get_winner(gesture,computer_move)

            if result == "You Win":
                your_score += 1
            elif result == "Computer Win":
                computer_score += 1
            rounds += 1        
        last_time = time.time()
        
        if rounds >= total_rounds:
            game_over = True

    cv2.putText(img,f"Round: {rounds}",(10,40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),2)
    cv2.putText(img,f"your move : {gesture}",(10,90),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
    cv2.putText(img,f"Computer move : {computer_move}",(10,140),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),2)        
    cv2.putText(img,f"Result : {result}",(10,190),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2) 
    cv2.putText(img,f"your score: {your_score}",(10,260),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,255,0),3)
    cv2.putText(img,f"computer score : {computer_score}",(10,320),cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,165,255),3)

    if game_over:
        if your_score < computer_score:
            winner_text = " computer win "
            color = (0,255,0)
        elif your_score > computer_score:
            winner_text = "you win"
            color = (0,0,255)
        else:
            winner_text = "it's draw "
            color = (255,255,0)
        cv2.putText(img,winner_text,(500,500),cv2.FONT_HERSHEY_SIMPLEX,2.2,color,6)
        cv2.putText(img,"game over",(500,550),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,255,255),3)            

 


    cv2.imshow("Rock paper scissor game",img)

    if cv2.waitKey(1) & 0xFF == 27:
        break
cap.release()
cv2.destroyAllWindows()    
          






