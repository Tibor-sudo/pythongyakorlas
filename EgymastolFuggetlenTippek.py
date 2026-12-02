import random

nagyRobotTipp = random.randint(1,10)
kisRobot1Tipp = random.randint(1,10)
kisRobot2Tipp = random.randint(1,10)
kisRobot3Tipp = random.randint(1,10)

""" TESZTELÉSHEZ """
nagyRobotTipp = 1
kisRobot1Tipp = 10
kisRobot2Tipp = 1
kisRobot3Tipp = 1
""" TESZTELÉS vége """

uzenet = ""
talalt = 0
nemTalalt = 0
if nagyRobotTipp == kisRobot1Tipp:
    uzenet += "Az 1. kisrobot eltalálta!\n"
    talalt += 1
else:
    uzenet += "Az 1. kisrobot nem találta el!\n"
    nemTalalt += 1

if nagyRobotTipp == kisRobot2Tipp:
    uzenet += "A 2. kisrobot eltalálta!\n"
    talalt += 1
else:
    uzenet += "A 2. kisrobot nem találta el!\n"
    nemTalalt += 1

if nagyRobotTipp == kisRobot3Tipp:
    uzenet += "A 3. kisrobot eltalálta!\n"
    talalt += 1
else:
    uzenet += "A 3. kisrobot nem találta el!\n"
    nemTalalt += 1

if talalt == 3:
    uzenet = "Mind a 3 robot eltalálta!"
elif nemTalalt == 3:
    uzenet = "Egyik robot sem találta el!"

print(uzenet)