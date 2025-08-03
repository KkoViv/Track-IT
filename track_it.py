#!/usr/bin/env python3

# This a dispatcher that calls functions and maintains the program flow

#  Legal disclaimer

# This program actively send ICMP/UDP packets with a tampered TTL value in order to retrieve network information.
# This program is an ethical hacking tool and the use of it needs to be complaint with the ethical hacking principles
#  
#  Copyright 2025 Kko <kko.viviani@gmail.com>
#  
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#  
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#  
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#  


###################################
# IMPORTED MODULES
###################################

from colorama import Fore, Style, Back, init

###################################
# IMPORTED functions
###################################

from bye_bye import bye_bye
from parameters import parameters
# from interactive import interactive
from normal_mode import normal_mode
from store_data import store_data

###################################
# MAIN FUNCTION
###################################


def track_it():

    init(autoreset=True)    # reset to default color/mode output

# PRINT the welcome banner
    print("")
    print(f"{Fore.GREEN}{Style.BRIGHT}##############################")
    print(f"#{Fore.RED}{Style.BRIGHT}          TRACK IT{Fore.GREEN}{Style.BRIGHT}          #")
    print(f"{Fore.GREEN}{Style.BRIGHT}##############################")
    print(f"{Style.RESET_ALL}")

    print(f"Track It is a program that allows to map the network between the attacker and the target")
    print("")
# END welcome banner

    data = parameters()        # call the function responsible to store global parameters


    while True:
        
        #THIS IS JUST A PLACEHOLDER FOR FUTURE DEVELOPEMENT
        
        #ENTER in a while true
        #RETRIVE INPUT "Interactive or Normal?"
        #CHECK the input i/n
        #RIGHT update interactive boolean 
        #    exit the loop
        #WRONG ask again
        
        #if data.interactive_mode == True:
        #    interactive()
        #else:
        #    normal_mode()


        normal_mode(data)       # enter in the function that retrive data and performs tracking

        while True:
            store = input(
                f"{Fore.YELLOW}"
                "Do you want to save the track results? ("
                f"{Fore.GREEN}{Style.BRIGHT}Y{Style.RESET_ALL}es or "
                f"{Fore.GREEN}{Style.BRIGHT}N{Style.RESET_ALL}o )"
                ).lower()
            if store == "y":
                store_data(data)            # launch the store function
            elif store == "n":
                break
            else:
                print(
                    f"{Fore.YELLOW}The only valid inputs are {Style.RESET_ALL}"
                    f"{Fore.GREEN}{Style.BRIGHT}Y{Style.RESET_ALL}es or "
                    f"{Fore.GREEN}{Style.BRIGHT}N{Style.RESET_ALL}o )"
                    )
                continue       
        
        while True:
            new_run = input(
                f"{Fore.YELLOW}"
                "Do you want to perform another tracking? ("
                f"{Fore.GREEN}{Style.BRIGHT}Y{Style.RESET_ALL}es or "
                f"{Fore.GREEN}{Style.BRIGHT}N{Style.RESET_ALL}o )"
                ).lower()
            if new_run == "y":
                break               # exit the loop starting a new interaction
            elif new_run == "n":
                bye_bye()           # exit the program
            else:
                print(
                    f"{Fore.YELLOW}The only valid inputs are {Style.RESET_ALL}"
                    f"{Fore.GREEN}{Style.BRIGHT}Y{Style.RESET_ALL}es or "
                    f"{Fore.GREEN}{Style.BRIGHT}N{Style.RESET_ALL}o )"
                    )
                continue       

def main():
    track_it()

if __name__ == "__main__":
    main()
