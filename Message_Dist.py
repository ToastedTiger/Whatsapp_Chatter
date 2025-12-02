# -*- coding: utf-8 -*-
"""
Created on Wed Sep  3 17:47:49 2025

@author: Bjorn
"""
from collections import Counter
import matplotlib.pyplot as plt

texts = "WhatsApp Chat with Toasted Cooking0903.txt"

clowns = ["+27 82 766 2842",
          "Christian Booyens", 
          "Rohin Dick", 
          "Cameron Wrigley", 
          "Cameron Goss",
          "Stuart Carmichael", 
          "Liam Dodds", 
          "+27 82 494 7255",
          "Björn Dierks", 
          "+27 76 780 4864",
          "+1 (315) 679-1495"]

clownsName = ["Thomas",
          "Christian Booyens", 
          "Rohin Dick", 
          "Cameron Wrigley", 
          "Cameron Goss",
          "Stuart Carmichael", 
          "Liam Dodds", 
          "Sebastian",
          "Björn Dierks", 
          "Pranav",
          "Stuart"]


RAW_Txt = open(texts, encoding="utf8")
Full_Txt =RAW_Txt.read().split("\n")

Senders = [msg[20:].split(":")[0] for msg in Full_Txt]

Sender_Count = Counter(Senders)
ActNum = []
for i in clowns:
    print (f'{i}: {Sender_Count[i]}')
    ActNum.append(Sender_Count[i])   

plt.bar(clownsName, ActNum)
plt.title('Who chats shit on Toasted Cooking')
plt.xlabel('Shit Chatter')
plt.ylabel('Number of messages sent')  
plt.grid(True)
plt.show()

print ("Done!!!")