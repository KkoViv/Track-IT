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
	
	# interactive_mode = None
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
import socket
import colorama


!!! only for future implementation of interactive mode not coded actually

    while loop:
        flag_mode.lower() = ask to the user if i want to enter in interactive mode y/n
        if y
            interactive_mode = True
            break
        elif n
            interactive_mode = False
            break
        else:
            inform user that he has inserted an invalid value
            continue
    

!!! we assume the user know what is a valid IPv4

    while loop:
        try:
            class.target_ip = ask a valid IP address
            validate input by socket.inet.aton(class.target_ip)
            break the while if the input is valid
        except and error:
            print error messagge
            continue to iterate the loop

!!! the user can set only ICMP/UDP more accurate options are out of scope for this program
!!! the packet type and range TTL option questions are provided only for not interactive mode.
!!! ignore if statement during coding and handle the else as a separate code.

    if interactive_mode == True
        return
    else:

        while loop
            packet_type.lower() = ask if the user want to use ICMP or UDP i/u
            if i
                packet_type = i
                break
            elif u
                packet_type = u
                break
            else
                inform the user that his input is invalid
                continue

        while loop
            TTL_flag.lower() = ask the user if he wants to define a limits different to 30 for the TTL Range y/n
                if y
                    while loop 
                        try:
                            TTL_up_limit = int( ask the user to insert the limit up to 255) 
                            if the range is  0 < TTL_up_limit > 255
                                inform user that the input is invalid
                                continue
                            else:
                                TTL_range = [1, TTL_up_limit]
                                break
                        except no int
                            informing user that he must insert an integer
                            continue
                elif:
                    TTL_range = [1,30]
                    break
                else:
                    inform user to insert a valid y/n
                    continue
        

##########################
    
# !!!!!!!! The below function is not called by the main function
# create_packet(parameters) #  Packet crafting function receives the class parameters

    # while loop that is true

        #Takes target IP 
        
        # and TTL as inputs.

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
