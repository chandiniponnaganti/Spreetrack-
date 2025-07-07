print("Welcome to My computer quiz!! ")
game = input("Would you like to Play..? (yes/no) : ")
score = 0
if game != "yes":
  exit()
print("Okay! Let's Play :) ")
HDMI = input("What does HDMI stands for..? : ")
if HDMI != 'high definition multimedia interface':
  print("Incorrect")
  print("HDMI stands for high definition multimedia interface")
else:
  print("Correct")
  score += 1
if input("What does IPS(in the sence of computer screen) stands fro..? : ") != 'in-plane switching':
  print("Incorrect")
  print("IPS stands fro in-plane switching")
else:
  print("Correct")
  score += 1
if input("What does USB stands for..? : ") != 'universal serial bus':
  print("Incorrect")
  print("USB stands for universal serial bus")
else:
  print("Correct")
  score += 1
print(f"{score}")
