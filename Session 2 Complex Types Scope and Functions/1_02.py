tired = False
alarm_rings = True

if alarm_rings:
    print("Alarm rings")
    if tired:
        print("Snooze")
        energy = True

if energy:
    print("Now energetic")

if not tired:
    print("Fully awake")

print("Leave house")