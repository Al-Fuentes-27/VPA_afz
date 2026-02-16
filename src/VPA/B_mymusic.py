import os, random, re
import threading, time

from mutagen.mp3 import MP3

from pygame import mixer

import B_mysay, B_mysr



"""
The following script can not be used with bluetooth headphones "Hands-Free (HFP)".
"""



# The Hard Drive partition from the music / the directory where you can find your download music

file_path = "..\\Set up to modify\\Filepaths_to_use.txt"  # replace with your actual file

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.readlines()

except FileNotFoundError:
    print(f"File {file_path} not found.")
    exit()

except Exception as e:
    print(f"An error occurred: {e}")
    exit()

musicFilesPath = content[1]  # second line of the file, the music file path








class Music:
    def __init__(self):
        mixer.init()
        self.songsMissing = 0
                
    """
    Different kinds of playing music
    """
    # method to play random music
    def music_play_random(self):
        # Extract all the songs
        songsInTheDrive = getAllSongs(musicFilesPath)
        
        # Let you know if no song by the hard disk drive
        if len(songsInTheDrive) == 0:
            B_mysay.print_say('Please download a song in a ".mp3" format.')
    
            return True

        else:
            # Randomly select one song from the list and play
            mysong = random.choice(songsInTheDrive)
            B_mysay.print_say(f"play the song {os.path.basename(mysong)} for you.")
            playSong(mysong, "indefinitely")

            # Extract all the songs without the current song being played
            self.songsMissing = [song for song in songsInTheDrive if song != mysong]
                    
            return False
    
    # method to play random playlist music
    def music_play_playlist(self, v_inp):
        # Get all the songs from the wanted playlist
        songsInThePlaylist = getAllSongsPlaylist(v_inp)

        # Let you know if no song by the hard disk drive
        if len(songsInThePlaylist) == 0:
            B_mysay.print_say('Please download a song in a ".mp3" format.')

            return True

        else:
            # Randomly select one from the list and play
            mysong = random.choice(songsInThePlaylist)
            B_mysay.print_say(f"play the song {os.path.basename(mysong)} for you.")
            playSong(mysong, "indefinitely")
    
            # Extract all the songs without the current song being played
            self.songsMissing = [song for song in songsInThePlaylist if song != mysong]
        
            return False
    
    # method to play a certain song
    def music_play_song(self, v_inp):
        # Text Pattern from the request
        order = re.compile("(.*play.+song)(\W+)(.+)(\W*)")
        # (.*play.+song)(\W+)(.+)(\W+)
        # (1)(2)(3)(4)

        try:
            # Find the text pattern from the request
            match_object = order.search(v_inp)
            
            # Get the piece of name from the user song
            song_name = match_object.group(3).split()
        
            # Get all the songs location
            songsLocation = getAllSongs(musicFilesPath)
               
            # Get all possible matched songs
            song_to_play = getPossibleMatchedSongs(songsLocation, song_name)
                    
            # Play the user wanted song
            B_mysay.print_say(f"play the song {os.path.basename(song_to_play)} for you.")
            playSong(song_to_play, "indefinitely")
            
            # playlist location from the song
            playlistSongs = getAllSongs(os.path.dirname(song_to_play))
        
            # Extract all the songs without the current song being played
            self.songsMissing = [missingSong for missingSong in playlistSongs if missingSong != song_to_play]
      
            return False

        except Exception as e:
            print(f"An error occurred: {e}")
            return True
            
    """
    Playing all songs automatically in sequential form
    """
    # method to play automatically random music in sequential order
    def play_all_random_songs(self):
        # Extract all the songs
        songsInTheDrive = getAllSongs(musicFilesPath)

        # Give a random order to the songs
        random.shuffle(songsInTheDrive)
        
        # Let you know if no song by the hard disk drive
        if len(songsInTheDrive) == 0:
            B_mysay.print_say('Please download a song in a ".mp3" format.')
            return True, None

        else:
            # Select the first song from the random list and play it
            mysong = songsInTheDrive[0]  # first song    
            B_mysay.print_say(f"play the song {os.path.basename(mysong)} for you.")
            playSong(mysong, "one time")

            # Start the mechanism that play sequential songs automatically            
            songThread = ControllableThread(songsInTheDrive)
            songThread.start()
                   
            return False, songThread
        
    # method to play automatically random music in sequential order in a playlist
    def play_all_playlist_random_songs(self, v_inp):
        # Get all the songs from the wanted playlist
        songsInThePlaylist = getAllSongsPlaylist(v_inp)
        
        # Give a random order to the songs
        random.shuffle(songsInThePlaylist)
        
        # Let you know if no song by the hard disk drive
        if len(songsInThePlaylist) == 0:
            B_mysay.print_say('Please download a song in a ".mp3" format.')
            return True, None

        else:
            # Select the first song from the random playlist list and play it
            mysong = songsInThePlaylist[0]  # first song
            B_mysay.print_say(f"play the song {os.path.basename(mysong)} for you.")
            playSong(mysong, "one time")
            
            # Start the mechanism that play sequential songs automatically
            songThread = ControllableThread(songsInThePlaylist)
            songThread.start()
                   
            return False, songThread
    
    """
    Changing the song while another is being played
    """
    # Define a function to play a different song
    def music_random_change(self): 
        # Stop the current song
        music_stop()
        
        # Let you know if there isn't any song left to be played
        if len(self.songsMissing) == 0:
            B_mysay.print_say('Please download a new song, all available songs were finished.')    

            return True

        # Play the next song
        else:
            # Randomly select one song from the list and play
            mysong = random.choice(self.songsMissing)
            playSong(mysong, "indefinitely")
    
            # Extract all the songs without the current song being played
            self.songsMissing = [song for song in self.songsMissing if song != mysong]
        
            return False

    # Define a function to play a different song
    def music_change_play_song(self, v_inp):
        # Stop the current song
        music_stop()
        
        # Text Pattern from the request
        order = re.compile("(.*play.+song)(\W+)(.+)(\W*)")
        # (.*play.+song)(\W+)(.+)(\W+)
        # (1)(2)(3)(4)
        try:
            # Find the text pattern from the request
            match_object = order.search(v_inp)

            # Get the piece of name from the user song
            song_name = match_object.group(3).split()
        
            # Get all the songs location
            songsLocation = getAllSongs(musicFilesPath)
                
            # Get all possible matched songs
            song_to_play = getPossibleMatchedSongs(songsLocation, song_name)
                        
            # Play the user wanted song
            B_mysay.print_say(f"play the song {os.path.basename(song_to_play)} for you.")
            playSong(song_to_play, "indefinitely")
                
            # playlist location from the song
            playlistSongs = getAllSongs(os.path.dirname(song_to_play))
            
            # Extract all the songs without the current song being played
            self.songsMissing = [missingSong for missingSong in playlistSongs if missingSong != song_to_play]
                
            return False
        
        except Exception as e:
            print(f"An error occurred: {e}")
            return True

    





class ControllableThread(threading.Thread):
    def __init__(self, allSongsPaths):
        super().__init__()
        # We create an Event to control the thread execution
        self._stop_flag = threading.Event()  # event object (flag or traffic light)
        self._all_songs = allSongsPaths
        self._song_index = 0  # Current Song
        self._change_song = False

    def ask_to_stop(self):  # requests the thread to stop.
        # enable the flag (indicate the thread must stop)
        self._stop_flag.set()
        # songs already played
        return self._all_songs[:self._song_index + 1]

    def must_continue(self):  # check whether the thread should keep running
        # check the flag state
        return not self._stop_flag.is_set()
    
    def next_song(self):  # change to a new song
        self._change_song = True
    
    def run(self):  # Play a song after another
        print("Started Thread.")        
        
        # Principal loop controled by the flag
        while self.must_continue():
            print("Playing sequential songs ...")
            try:
                # Current song total time
                currentSong = self._all_songs[self._song_index] 
                audio = MP3(currentSong)
                songDuration = audio.info.length  # Total time
                Ending_Second = int(str(songDuration).split('.')[0])
                
                # Wating before the song finishes to assign the next song
                while True:
                    time.sleep(1)  # Check every second for changes
                    
                    # Stops the waiting loop when the user wants a new song
                    if self._change_song == True:
                        break

                    # originally in mili-seconds
                    CurrentSong_seconds = mixer.music.get_pos()/1000
            
                    # Current integer second being played
                    Current_Second = int(str(CurrentSong_seconds).split('.')[0])
                    
                    #print(f"Song position: {CurrentSong_seconds}")
                    # Stop waiting because we have already achieved the moment we want
                    if (Current_Second > (Ending_Second - 7)) and (Current_Second < (Ending_Second - 5)):
                        break
                    # The thread function has terminated while being on the last song
                    if self._song_index == len(self._all_songs) - 1:
                        break
                    # Leave the thread when any song has stopped playing
                    if mixer.music.get_busy() == False:
                        break
                    
                # Play the next song now
                if self._change_song == True:
                    # Change to the following song                
                    self._song_index += 2
                    nextSong = self._all_songs[self._song_index]
                    
                    # Stop the current song
                    music_stop()

                    # Play the next song
                    playSong(nextSong, "one time")

                    # Reset the flag that change the song                    
                    self._change_song = False
                                    
                # Play the next song until the current song has finished
                else:
                    # Change to the following song                
                    self._song_index += 1
                    nextSong = self._all_songs[self._song_index]
                    
                    # Load automatically the next song to be played
                    mixer.music.queue(nextSong) 
                        
            except:
                # If there is an exception, stop the thread
                self._stop_flag.set()   
                
        print("Thread exited cleanly.")

    



            
            
            




"""
Functions to play the song, get all songs path, get all possible matched songs
"""
def getAllSongs(musicPath):
    # Get all the songs location
    songsLocation = []
    for folderName, subfolders, filenames in os.walk(musicPath):
        # collect each ".mp3" song
        for filename in filenames:
            if filename.endswith(".mp3"):
                songsLocation.append(os.path.join(folderName, filename))
                
    return songsLocation

def getAllSongsPlaylist(v_inp):
    # Get all the songs from the wanted playlist
    songsInThePlaylist = []
    for folderName, subfolders, filenames in os.walk(musicFilesPath):
        # Skip the "M:\\" directory
        if v_inp in folderName:
            for filename in filenames:
                if filename.endswith(".mp3"):
                    songsInThePlaylist.append(folderName + '\\' + filename)
    
    return songsInThePlaylist

def getPossibleMatchedSongs(songs, songName):
    song_to_play = " "
    for song in songs:
        if all(word in os.path.basename(song).lower() for word in songName):
            song_to_play = song
            
    return song_to_play
    

    




"""
Functions to stop, pause or unpause the music currently being played
"""
# Define a function to stop music
def music_stop(): 
    try:
        # actually stops the song
        mixer.music.stop()
        # Free RAM resources by unloading the song
        mixer.music.unload()
    except:
        print('no music to stop')

# Define a function to pause music
def music_pause(): 
    try:
        # pause the song
        mixer.music.pause()
    except:
        print('no music to pause')

# Define a function to unpause music
def music_unpause():
    try:
        # unpause the song
        mixer.music.unpause()
    except:
        print('no music to unpause') 
    
# Define a function to load and play a song
def playSong(song_to_play, number_of_plays):
    # Load the song into the RAM
    mixer.music.load(song_to_play)

    # Play the song any number of times
    if number_of_plays == "indefinitely":
        mixer.music.play(-1)  # loop playback

    # Play the song one time
    if number_of_plays == "one time":
        mixer.music.play()  # loop playback
    
    
    
    
    
    
    
    
    
    
    
    
    
"""
Functions to display assistance to the user or to choose 
"""
# Define a function to choose the playlist from the user
def choose_playlist(): 
    # Get all the playlists
    playlistDirectories = []
    for folderName, subfolders, filenames in os.walk(musicFilesPath):
        # Skip the "M:\\" directory
        if folderName == musicFilesPath:
            continue

        # Check if the folder has ".mp3" files
        mp3Files = []
        for filename in filenames:
            if filename.endswith(".mp3"):
                mp3Files.append(True)

        # If there are any ".mp3" files, collect the directory
        if any(boolean == True for boolean in mp3Files):
                playlistDirectories.append(folderName)
            
    
    # Collect each playlist name
    playlists = [os.path.basename(directory) for directory in playlistDirectories]

    # Collect and group each word from each playlist name
    playlists_words = {}
    for index, each_playlist in enumerate(playlists):
        each_playlist_name = each_playlist

        # Separate each word in the playlist name
        if " " in each_playlist:
            each_playlist_name = each_playlist.split(" ")
        # There is no need to separate one word
        else:
            each_playlist_name = [each_playlist_name]
            
        # Group each playlist name        
        playlists_words.setdefault(each_playlist, each_playlist_name)
    
    
    # Ask for the playlist the user wants    
    enumerated_playlists = [str(index + 1) + ". " + os.path.basename(directory) for index, directory in enumerate(playlistDirectories)]
    enumerated_playlists_text = "\n".join(enumerated_playlists)
    playlist_choosed = ""
    while True:
        # Stop the loop with a keyword
        stop_or_not = " "

        # Display the instructions
        B_mysay.print_say('Please choose a playlist 📂.')
        print(f"{enumerated_playlists_text}\n\n")

        # Collect the user answer
        inp = B_mysr.voice_to_text().lower()

        # If the user wants, read the playlist
        if contains_tell_me_playlists_command(inp):
            B_mysay.print_say(enumerated_playlists_text)

        # For each word in the playlist check if any of those matches
        for k, v in playlists_words.items():
            if all(word_play in inp for word_play in v):
                stop_or_not = k
                break

        # there is no need to ask to the user for an answer, we already have the answer
        if stop_or_not != " ":
            playlist_choosed = stop_or_not
            break
        
    # Playlist choosed by the user
    return playlist_choosed
        

        
        
        
        
        
        
        
        
        
        
"""

"""
def contains_tell_me_playlists_command(text):
    # Phrases Idea
    """
    1. What playlists are there?
    2. What playlists are available?
    3. What kind of playlists are there?
    4. Could you please tell me which playlists are available?
    5. Which playlists are in my library?
    """
    keywords = ('playlist', 'are')
    if all(word in text for word in keywords):
        return True
    # Phrases Idea
    """
    1. Can you show me the playlists available?
    2. What playlists are available?
    3. Could you please tell me which playlists are available?
    4. Please provide a list of the available playlists
    """
    keywords = ('playlist', 'available')
    if all(word in text for word in keywords):
        return True
        
    return False
     














