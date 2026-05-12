tired = True
have_exam = False
alarm_rings = True

if alarm_rings == True:
    print("Alarm rings")
    if tired == True:
        print("Snooze alarm")
        tired = False
    else:
        print("Get up")

if tired == False:
    print("Out of bed")

if have_exam == True:
    print("Rush to prepare")
else:
    print("Relaxed morning")

print("Leave house")
