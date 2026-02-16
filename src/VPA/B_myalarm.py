import time, datetime, re

import B_mysay


# Define the Alarm() function
def alarm(v_inp):
    # Find the finish time
    alarmRegex = re.compile(r'(\D*alarm for )(\d+)(:(\d+))?(\D+)')
    #(\D*alarm for )(\d+)(:(\d+))?(\D+)
    #(1)(2)((4)3)(5)    
    moA = alarmRegex.search(v_inp)
    hour, minute, time_AM_PM = (moA.group(2), moA.group(4), moA.group(5))
    
    if len(hour) == 1:
        hour = '0' + hour
    
    if 'a.m.' in time_AM_PM:
        time_AM_PM = 'AM'
    elif 'p.m.' in time_AM_PM:
        time_AM_PM = 'PM'
    
    endTime = f'{hour}:{minute} {time_AM_PM}'
    if minute is None:
        endTime = f'{hour}:00 {time_AM_PM}'
    
    # Tell you when the alarm will go off
    B_mysay.print_say(f"\nOK, your alarm will go off at {endTime}!")
    
    while True:
        # Obtain time and change it to "7:25 AM" format
        doCurrentTime = datetime.datetime.now()
        currentTime = doCurrentTime.strftime('%I:%M %p')
        
        time.sleep(5)
        
        # If the clock reaches the preset time, the alarm clock goes off
        if endTime == currentTime:
            B_mysay.print_say("Your alarm has gone off!\n")
            break

