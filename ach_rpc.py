import time
import platform
from pypresence import Presence


#open your Discord Developer Portal and create an application to get your client ID
CLIENT_ID = "YOU-ID" 
rpc = Presence(CLIENT_ID)
rpc.connect()

kernel = platform.release()
start_time = int(time.time()) - 733455000 #time in seconds since epoch, you can change this to whatever you want

while True:
    rpc.update(
        details="Using Arch Linux", #you can change this to whatever you want
        state=f"Kernel: {kernel}",  
        start=start_time,
        large_image="_", #your large image key
        large_text="Arch linux", #your large image text
        small_image="arch_linux", #your small image key
        small_text="Level 10" #your small image text
    ) 
    time.sleep(15)