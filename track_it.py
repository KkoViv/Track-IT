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

# parameters(), a function that store all parameters neeeded to handle the tracking job
	# list of parameters initializated with values, None or Empty
	# raw socket to send  ICMP or UDP packets
	# socket to receive packets
	
	# target_ip = None
	# packet_type = None
	# TTL_range = []
	# UDP_port = 55783
	# answer_dict =
	# code/type_dict = 
	# time_out = 2
	# raw socket to send  ICMP or UDP packets
	# socket to receive packets

##########################

# user_input(parameters) # Input function receives by references the class parameters saving all in it.

    # Prompts the user for a target IP.

    # Validates IP format.
    # ask packet_type
    # ask ttl range
    
##########################
    
# !!!!!!!! The below function is not called by the main function
# create_packet(parameters) #  Packet crafting function receives the class parameters

    #Takes target IP and TTL as inputs.

    #Constructs the appropriate packet (ICMP or UDP) with correct headers.

    #Calls checksum function.
    
    #return packet
    
##########################

# !!!!!!!! The below function is not called by the main function    
#calculate_checksum(packet) # Checksum function receives the packet and return the checksum value

    #Calculates packet checksum.

    #return checksum

##########################

# !!!!!!!! The below function is not called by the main function    
#send_recv(parameters) # using the sockets in parameters class send and receive packet handling 

#    ????????????? better to use a send function and a receptacle to avoid tricky time-out handling? We can use the unix time to calculate time beetween sending and receiving?
#
#   Uses the stored socket in the class to send the crafted packet with current TTL.
#    Waits for a response or times out.
#    Processes reply: ICMP Time Exceeded or Echo Reply.

##########################

# probe( parameters)  controller

 #   For loop from TTL=1 to 30 (or user-defined max).

  #  Calls packet crafting, sending/receiving, and display functions in sequence.

   # Stops early if the target replies directly (echo reply).
   
##########################

# !!!!!!!! The below function is not called by the main function    
   
#output(parameters and send/receiving data) # ideally called by receiver displays data info

#    ???????????? maybe this function receives data managing a tmp file and displyaing it.    

#    Prints hop number, IP address (and optionally hostname), and RTT.

#    Handles no reply cases gracefully.

##########################

# store_data(Parameters and output of Optional post-run save prompt

# Asks user if they want to save output to a file.
# store in a file the result of activities stored in a dictionary in the parameters.

##########################

#bye_bye() # function that provides a good exit from the program









if __name__ == "__main__":
    main()
