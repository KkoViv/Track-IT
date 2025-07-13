#!/usr/bin/env python3
#
#  track_it.py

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
#  

# This a dispatcher that calls functions and maintains the program flow


###################################
# IMPORTED MODULES
###################################



###################################
# IMPORTED functions
###################################



###################################
# MAIN FUNCTION
###################################

def main():

# print a welcome banner


##########################
    
# !!!!!!!! The below function is not called by the main function
# create_packet(parameters) #  Packet crafting function receives the class parameters

    # while loop that is true

        #Takes target IP 
        
        # and TTL as inputs.

        #Constructs the appropriate packet (ICMP or UDP) with correct headers.

        #Calls checksum function.
        
        #return packet
