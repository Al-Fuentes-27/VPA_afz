import time, re, datetime

import B_mysay


# Define the timer() function
def timer(v_inp):
    # Find the amount of time "Hours" and "Minutes"
    timerVoiceCommandRegex = re.compile(r'(\D*timer for )((\d+)( hour(s)?))?(\D)*((\d+)( minute(s)?))?')
    #(\D*timer for )((\d+)( hour(s)?))?(\D)*((\d+)( minute(s)?))?
    #(1)((3)((5)4)2)(6)*((8)((10)9)7)    
    moTVC = timerVoiceCommandRegex.search(v_inp)    
    addHour, addMinute = (moTVC.group(3), moTVC.group(8))
    
    if addHour is None:
        addHour = 0
    elif addMinute is None:
        addMinute = 0
        
    tdTime = datetime.timedelta(hours = int(addHour), minutes = int(addMinute))
    startTime = datetime.datetime.now()
    doEndTime = startTime + tdTime
    endTime = doEndTime.strftime('%H:%M:%S')
    B_mysay.print_say(f"\nYour timer will go off at {endTime}")    
    
    while True:
        doCurrentTime = datetime.datetime.now()
        currentTime = doCurrentTime.strftime('%H:%M:%S')
        
        if currentTime == endTime:
           B_mysay.print_say("Your timer has gone off!\n")
           break
       
        time.sleep(0.5)
