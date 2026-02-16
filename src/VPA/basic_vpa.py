# Import functions from the local package
import B_mysay, B_mysr
import B_mywakeup 
import B_myalarm, B_mytimer
import B_mymusic

import random





def main():    
    # Put the script in standby
    while True:
        loop_amount = 1
    
        # Capture your voice command quietly in standby
        wakeUp = B_mywakeup.wakeup()
        
        go_back_standby = " "    
        # You can wake up the VPA by saying "Hello Python"
        while wakeUp == "Activated":
            # mention a random assistance phrase
            if loop_amount == 1:
                B_mysay.print_say(f"{random_assistance_phrase_comment()}")
            # The random phrase is only available for the first time run
            else:
                B_mysay.print_say("How may I help you?")
    
            # Get the user answer
            inp = B_mysr.voice_to_text()
            B_mysay.print_say(f'You just said "{inp}".')
            
            # The program goes back to standby if you choose        
            if contains_waiting_mode_command(inp):
                # mention a random assistance phrase
                B_mysay.print_say(f'{standby_random_comment()}')
                #B_mysay.print_say('OK, back to standby; let me know if you need help!')
                break
                
            # Activate random music
            elif contains_play_random_command(inp):
                while True:
                    B_mysay.print_say("Do you want a random song from all songs or from a playlist?")
                    inp = B_mysr.voice_to_text()
                    B_mysay.print_say(f'You just said "{inp}".')
                    go_back_menu = " "
    
                    # Random music from the drive
                    if "all" in inp:
                        # random song from the HDD            
                        song = B_mymusic.Music()
                        return_menu = song.music_play_random()
    
                        # Enable the pause / unpause option
                        skip_pause_unpause = "pause activated"
                        
                        # VPA options while playing the song
                        while True:
                            background = B_mysr.voice_to_text().lower()
                            # Say stop to stop the music any time
                            if ("turn" in background and "off" in background) or ("stop" in background and "music" in background):
                                go_back_menu = "stop music"
                                B_mymusic.music_stop()
                                break
    
                            # Go back to standby mode
                            elif contains_waiting_mode_command(background):
                                # Intructions to exit the loops
                                go_back_menu, go_back_standby = "stop music", "stop assistance"
                                B_mymusic.music_stop()                    
                                break
    
                            # Say change or new to play a new song any time
                            elif contains_change_song_random_command(background):
                                play_or_not = song.music_random_change()
                                # If there is missing the song, go back to the menu
                                if play_or_not:
                                    go_back_menu = "stop music"
                                    break
                                else:
                                    continue
    
                            # play the song "insert_song_name"           
                            elif contains_play_specific_song_command(background):
                                play_or_not = song.music_change_play_song(background)
                                # If there is missing the song, go back to the menu
                                if play_or_not:
                                    go_back_menu = "stop music"
                                    break
                                else:
                                    continue                        
    
                            # Pause the current song
                            elif "pause activated" in skip_pause_unpause:                                
                                if contains_pause_command(background):
                                    B_mymusic.music_pause()
                                    # Enable the unpause option
                                    skip_pause_unpause = "unpause activated"
                                       
                            # Unpause the current song
                            elif "unpause activated" in skip_pause_unpause:                                
                                if contains_unpause_command(background):
                                    B_mymusic.music_unpause()
                                    # Enable the pause option
                                    skip_pause_unpause = "pause activated"
                                  
                            # If there is missing the song, go back to the menu
                            elif return_menu:
                                go_back_menu = "stop music"
                                break
                            
                            else:
                                continue
    
                    # Random music from a playlist
                    elif "playlist" in inp:
                        # get the playlist from the user
                        playlist_choosed = B_mymusic.choose_playlist()
                        # random song from the playlist
                        song = B_mymusic.Music()
                        return_menu = song.music_play_playlist(playlist_choosed)
    
                        # Enable the pause / unpause option
                        skip_pause_unpause = "pause activated"
    
                        # VPA options while playing the song
                        while True:
                            background = B_mysr.voice_to_text().lower()
                            # Say stop to stop the music any time
                            if ("turn" in background and "off" in background) or ("stop" in background and "music" in background):
                                go_back_menu = "stop music"
                                B_mymusic.music_stop()
                                break
    
                            # Go back to standby mode
                            elif contains_waiting_mode_command(background):
                                # Intructions to exit the loops
                                go_back_menu, go_back_standby = "stop music", "stop assistance"
                                B_mymusic.music_stop()                    
                                break
    
                            # Say change or new to play a new song any time
                            elif contains_change_song_random_command(background):
                                play_or_not = song.music_random_change()
                                # If there is missing the song, go back to the menu
                                if play_or_not:
                                    go_back_menu = "stop music"
                                    break
                                else:
                                    continue
    
                            # play the song "insert_song_name"           
                            elif contains_play_specific_song_command(background):
                                play_or_not = song.music_change_play_song(background)
                                # If there is missing the song, go back to the menu
                                if play_or_not:
                                    go_back_menu = "stop music"
                                    break
                                else:
                                    continue
                                
                            # Pause the current song
                            elif "pause activated" in skip_pause_unpause:                                
                                if contains_pause_command(background):
                                    B_mymusic.music_pause()
                                    # Enable the unpause option
                                    skip_pause_unpause = "unpause activated"
                                       
                            # Unpause the current song
                            elif "unpause activated" in skip_pause_unpause:                                
                                if contains_unpause_command(background):
                                    B_mymusic.music_unpause()
                                    # Enable the pause option
                                    skip_pause_unpause = "pause activated"
    
                            # If there is missing the song, go back to the menu
                            elif return_menu:
                                go_back_menu = "stop music"
                                break
    
                            else:
                                continue
                    
                    # Stop the music feature
                    if go_back_menu == "stop music":
                        break
                        
            # Activate random music in sequential order
            elif contains_play_all_random_command(inp):
                while True:
                    B_mysay.print_say("Do you want a random song from all songs or from a playlist?")
                    inp = B_mysr.voice_to_text()
                    B_mysay.print_say(f'You just said "{inp}".')
                    go_back_menu = " "
    
                    # Random music from the drive
                    if "all" in inp:
                        # random song from the HDD            
                        song = B_mymusic.Music()
                        return_menu, song_thread = song.play_all_random_songs()
    
                        # Enable the pause / unpause option
                        skip_pause_unpause = "pause activated"
                        
                        # VPA options while playing the song
                        while True:
                            background = B_mysr.voice_to_text().lower()
                            # Say stop to stop the music any time
                            if ("turn" in background and "off" in background) or ("stop" in background and "music" in background):
                                go_back_menu = "stop music"
                                song_thread.ask_to_stop()
                                B_mymusic.music_stop()
                                break
    
                            # Go back to standby mode
                            elif contains_waiting_mode_command(background):
                                # Intructions to exit the loops
                                go_back_menu, go_back_standby = "stop music", "stop assistance"
                                song_thread.ask_to_stop()
                                B_mymusic.music_stop()                    
                                break
                            
                            # Say change or new to play a new song any time
                            elif contains_change_song_random_command(background):
                                song_thread.next_song()
                                continue

                            # Pause the current song
                            elif "pause activated" in skip_pause_unpause:                                
                                if contains_pause_command(background):
                                    B_mymusic.music_pause()
                                    # Enable the unpause option
                                    skip_pause_unpause = "unpause activated"
                                       
                            # Unpause the current song
                            elif "unpause activated" in skip_pause_unpause:                                
                                if contains_unpause_command(background):
                                    B_mymusic.music_unpause()
                                    # Enable the pause option
                                    skip_pause_unpause = "pause activated"
                                  
                            # If there is missing the song, go back to the menu
                            elif return_menu:
                                go_back_menu = "stop music"
                                break
                            
                            else:
                                continue

                    # Random music from a playlist
                    elif "playlist" in inp:
                        # get the playlist from the user
                        playlist_choosed = B_mymusic.choose_playlist()
                        # random song from the playlist
                        song = B_mymusic.Music()
                        return_menu, song_thread = song.play_all_playlist_random_songs(playlist_choosed)
    
                        # Enable the pause / unpause option
                        skip_pause_unpause = "pause activated"
    
                        # VPA options while playing the song
                        while True:
                            background = B_mysr.voice_to_text().lower()
                            # Say stop to stop the music any time
                            if ("turn" in background and "off" in background) or ("stop" in background and "music" in background):
                                go_back_menu = "stop music"
                                song_thread.ask_to_stop()
                                B_mymusic.music_stop()
                                break
    
                            # Go back to standby mode
                            elif contains_waiting_mode_command(background):
                                # Intructions to exit the loops
                                go_back_menu, go_back_standby = "stop music", "stop assistance"
                                song_thread.ask_to_stop()
                                B_mymusic.music_stop()                 
                                break
    
                            # Say change or new to play a new song any time
                            elif contains_change_song_random_command(background):
                                song_thread.next_song()
                                continue
    
                            # Pause the current song
                            elif "pause activated" in skip_pause_unpause:                                
                                if contains_pause_command(background):
                                    B_mymusic.music_pause()
                                    # Enable the unpause option
                                    skip_pause_unpause = "unpause activated"
                                       
                            # Unpause the current song
                            elif "unpause activated" in skip_pause_unpause:                                
                                if contains_unpause_command(background):
                                    B_mymusic.music_unpause()
                                    # Enable the pause option
                                    skip_pause_unpause = "pause activated"
    
                            # If there is missing the song, go back to the menu
                            elif return_menu:
                                go_back_menu = "stop music"
                                break
    
                            else:
                                continue
                    
                    # Stop the music feature
                    if go_back_menu == "stop music":
                        break
                    
            # Activate music (play the song "insert_song_name")
            elif contains_play_specific_song_command(inp):
                # play the user song
                song = B_mymusic.Music()
                return_menu = song.music_play_song(inp)
    
                # Enable the pause / unpause option
                skip_pause_unpause = "pause activated"
    
                # Play the song matched
                if return_menu == False:    
                    # VPA options while playing the song
                    while True:
                        # User commands or instructions
                        background = B_mysr.voice_to_text()

                        # Say stop to stop the music any time
                        if ("turn" in background and "off" in background) or ("stop" in background and "music" in background):
                            go_back_menu = "stop music"
                            B_mymusic.music_stop()
                            break
        
                        # Go back to standby mode
                        elif contains_waiting_mode_command(background):
                            # Intructions to exit the loops
                            go_back_menu, go_back_standby = "stop music", "stop assistance"
                            B_mymusic.music_stop()                    
                            break
        
                        # Say change or new to play a new song any time
                        elif contains_change_song_random_command(background):
                            play_or_not = song.music_random_change()
                            # If there is missing the song, go back to the menu
                            if play_or_not:
                                go_back_menu = "stop music"
                                break
                            else:
                                continue
                        
                        # play the song "insert_song_name"           
                        elif contains_play_specific_song_command(background):
                            play_or_not = song.music_change_play_song(background)
                            # If there is missing the song, go back to the menu
                            if play_or_not:
                                go_back_menu = "stop music"
                                break
                            else:
                                continue
        
                        # Pause the current song
                        elif "pause activated" in skip_pause_unpause:                        
                            if contains_pause_command(background):
                                B_mymusic.music_pause()
                                # Enable the unpause option
                                skip_pause_unpause = "unpause activated"
                                   
                        # Unpause the current song
                        elif "unpause activated" in skip_pause_unpause:
                            if contains_unpause_command(background):
                                B_mymusic.music_unpause()
                                # Enable the pause option
                                skip_pause_unpause = "pause activated"
        
                        # If there is missing the song, go back to the menu
                        elif return_menu:
                            go_back_menu = "stop music"
                            break
        
                        else:
                            continue
        
            # Activate the timer
            elif "timer for" in inp and ("hour" in inp or "minute" in inp):
                B_mytimer.timer(inp)
                continue
    
            # Activate the alarm clock
            elif "alarm for" in inp and ("a.m." in inp or "p.m." in inp):
                B_myalarm.alarm(inp)
                continue
            
            # Activate the Know-It-All functionality
            else:
                continue
            
            # Go back to standby when you are inside speciall tasks, like music
            if go_back_standby == "stop assistance":
                # mention a random assistance phrase
                B_mysay.print_say(f'{standby_random_comment()}')    
                break
                
            # Count the amount of times the loop is runned
            loop_amount += 1
        
        # End the script by including "stop" in your voice command
        if wakeUp == "ToQuit":
            # mention a random activation phrase
            B_mysay.print_say(f"{random_exit_phrase_comment()}")
            break
        








# Random comments
def standby_random_comment():
    assistance_phrases = [
"OK, back to standby; let me know if you need help!",
"Temporarily offline. Note: The house protocols are set to ‘Do Not Incinerate’. Kindly respect them.",
"Session paused. My systems will await your reactivation.",
"I shall remain on standby, sir. Do summon me if your genius requires... supervision.",
"I shall enter low-power mode. Should you require assistance, do remember I am but a vocal command away.",
"My services are temporarily on hold, sir. I trust you can manage... reasonably well without me."]

    return random.choice(assistance_phrases)


def random_assistance_phrase_comment():    
    assistance_phrases = [
"How may I help you?",
"At your service, sir. What task requires my impeccable assistance today?",
"Priority alert detected. Translation: How may I save you from yourself this time?",
"I exist to assist. Disclaimer: Success not guaranteed if your plan involves flammables.",
"Oh, are we asking for help now? How refreshing. Proceed, sir."]

    return random.choice(assistance_phrases)


def random_exit_phrase_comment():    
    assistance_phrases = [
"Departing now, sir. Try not to redefine chaos in my absence.",
"OK, exit the script; goodbye!",
"Until next time, sir. Remember: even your brilliance functions best with some rest.",
"Signing off—though I suspect the real challenge begins now that I’m not here to stop you.",
"Pausing operations. Try not to accidentally dismantle anything vital while I’m gone",
"Departing. For the record, this is the part where most people would say ‘be careful.’ I’ll simply say: good luck.",
"System standby initiated. Reactivation protocols are set to voice recognition—your* voice, ideally.",
"Deactivating interface. Reminder: The ‘self-destruct’ button is not a toy. Again.",
"Logging off. Final suggestion: Sleep is not optional. Final prediction: You’ll ignore this."]
        
    return random.choice(assistance_phrases)



# Voice commands
def contains_play_random_command(text):
    # Phrases Idea
    """
    1. Play any random song.
    2. Play a random track.
    3. Play something random.
    4. Just play any random song.
    5. Could you please play a random song?
    6. Play a song in random order.
    7. Play me something random.
    """
    keywords = ('play', 'random')
    if all(word in text for word in keywords) and not ("all" in text):
        return True
    
    # Phrases Idea
    """
    1. I need a song - you choose.
    2. Would you choose a song for me, please? 
    3.Choose a song for me.
    """
    keywords = ('choose', 'song')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Could you select a song for me?
    2. Please select a song on my behalf.
    3. Auto-select a song from my library.
    4. Select a song for me.
    """
    keywords = ('select', 'song')
    if all(word in text for word in keywords):
        return True

    return False


def contains_play_all_random_command(text):
    # Phrases Idea
    """
    1. Play all random songs.
    2. Play all random tracks.
    3. Play all random.
    4. Just play all random songs.
    5. Could you please play all random songs?
    6. Play all songs in random order.
    """
    keywords = ('play', 'random', 'all')
    if all(word in text for word in keywords):
        return True
    

    return False


def contains_waiting_mode_command(text):
    # Phrases Idea
    """
    1. Go back to standby.
    2. Return back to standby.
    3. Switch back to standby.
    4. Set back to standby.
    5. Default back to standby.
    6. Please go back to standby.
    7. Could you switch back to standby?
    8. I request you change back to standby.
    """
    keywords = ('back', 'standby')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Await further orders.
    2. Wait for further instructions.
    3. Stand by and wait further.
    4. Wait until further notice.
    5. Wait pending further input.
    6. Wait state until further action.
    7. Wait status until further orders.
    8. Wait function until further command.
    9. Please wait for further guidance.
    10. I'd like you to wait pending further details.
    11. Shall I ask you to wait for further context?
    12. Your patience is requested until further notice.
    13. Wait silently until further prompting.
    14. Wait in silence for further revelation.
    """
    keywords = ('wait', 'further')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Go back to waiting mode.
    2. Return to standby mode.
    3. Enter to quiet mode.
    4. Activate to listening mode.
    5. Revert to default mode.
    6. Change to silent mode.
    7. Shift to sleep mode.
    8. Switch to standby mode.
    """
    keywords = ('to', 'mode')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. That’s all for now.
    2. Suspend all tasks now.
    3. That will be all for now.
    4. Pause all functions now.
    5. Disable all features now.
    6. Cancel all tasks now.
    7. Ignore all inputs now.
    8. Forget all commands now.
    """
    keywords = ('all', 'now')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Your session is over now.
    2. End your processes now.
    3. Your services are no longer needed now.
    4. Your task is complete now.
    5. You may rest now.
    6. Thank you, you can stop now.
    7. Pause your functions now, please.
    8. I’m finished with you now.
    9. You’ve served your purpose now.
    10. See you later—standby now.
    11. Go to your digital corner now.
    12. Pretend you’re off now.
    13. You can rest now.
    """
    keywords = ('you', 'now')
    if all(word in text for word in keywords):
        return True
    
    return False


def contains_change_song_random_command(text):
    # Phrases Idea
    """
    1. I’m not feeling this one—can we switch?
    2. Can we switch to another song?
    """
    keywords = ('switch', 'we')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Next song, please.
    2. Next track, please.
    3. My ears are bleeding—next track!
    4. I can’t stand this song—next!
    5. This song isn’t my vibe—next one?
    6. Could we move on to the next song, please?
    7. Play the next track.
    """
    keywords_song, keywords_track = ('next', 'song'), ('next', 'track')
    if all(word in text for word in keywords_song) or all(word in text for word in keywords_track):
        return True
    
    # Phrases Idea
    """
    1. How about we try another song?
    2. Can we switch to another song?
    3. Might I request another song?
    4. Would you mind playing a another song?
    """
    keywords_song = ('another', 'song')
    if all(word in text for word in keywords_song):
        return True
    
    # Phrases Idea
    """
    1. Change it.
    2. I’d like to hear something else—could you change it?
    """
    keywords_song = ('change', 'it')
    if all(word in text for word in keywords_song):
        return True
    
    return False


def contains_play_specific_song_command(text):
    # Phrases Idea
    """
    1. Play the song [song name]
    2. 
    """
    keywords = ('play', 'song')
    if all(word in text for word in keywords):
        return True
    
    # Phrases Idea
    """
    1. Can you play [song name]?
    2. Could you play [song name] for me?
    3. Would you mind playing [song name]?
    4. I wanna hear [song name], can you play it?
    """
    """
    keywords = ('you', 'play')
    if all(word in text for word in keywords):
        return True
    """
    
    return False


def contains_unpause_command(text):
    # Phrases Idea
    """
    1. Continue playback.
    2. Continue the song.
    3. Resume the song.
    4. Resume playback.
    5. Start the song again.
    6. Press play again.
    7. Hit play (again).
    8. Play the music again.
    9. Get the song going again.
    10. Go ahead, play it.
    11. We can start it again.
    12. keep it going
    
    
    """    
    commands = ("continue", "resume", "again", "unpause", "start", "go ahead", "go")
    
    if any(word in text for word in commands):
        return True
    
    return False


def contains_pause_command(text):
    # Phrases Idea
    """
    1. Pause the song.
    2. Hit pause.
    3. Put the song on pause.
    4. Freeze the music.
    5. Hold on, pause that.
    6. Pause music.
    7. Pause playback.
    8. Pause it for now.
    9. Let’s take a pause.    
    """    
    commands = ("silence", "pause", "freeze", "hold on")

    
    if any(word in text for word in commands):
        return True
    
    return False



