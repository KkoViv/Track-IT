# PROGRAM NAME: track_it
# FUNCTION NAME: send_recv.py
# PARAMETERS: data
# PURPOSE: Send/Recv the packets to check the netowrok topology 

###################################
# IMPORTED MODULES
###################################

# socket to create socket
# colorama to format possible warnings
# time to manage a waiting time between sent packets and his answers

###################################
# IMPORTED FUNCTIONS
###################################

# print_response
# bye_bye

###################################
# CORE FUNCTION
###################################


def FUNCTION_NAME():
	"""
    This function sends n°packets to a target increasing the TTL value for every packets.

    The received ICMP responses allows the user to track the path of a packet between host and target drawing the network.

    To reach his targets the function:
    - creates a socket responsible to send packets
    - creates a socket responsible to receive the answers stored in a class parameters.
    - calls a function that creates packets to send.

    Parameters:
        data (Data Class): An object containing tracking parameters and user inputs.

    No return value;
	"""

    # colorama init 
    # define the socket protocol as variable

    # if self.packet_type = ICMP
        # s_protocol = socket.IPPROTO_ICMP
        # create tuple for sendto
    # else:
        # s_protocol = socket.IPPROTO_UDP
        # create tuple for sendto
 

    # create the sender socket
    
    # warn_flag = 0 # simple counter
    # True while loop

        # try:
            # warn_flag =+ 1 # increase warn_flag at every try 
            # create the sender socket by data parameters
            # break
        # except:
            # if warn_flag >= 3:

                # inform user that the socket creation fails too much time
                # bye_bye
            # else:
                continue

    # create the receiver socket

    # warn_flag = 0 # simple counter 
    # True while loop

        # try:
            # warn_flag =+ 1 # increase warn_flag at every try 
            # create the receiver socket by data parameters
            # break
        # except:
            # if warn_flag >= 3:

                # inform user that the socket creation fails too much time
                # bye_bye
            # else:
                continue

    # Start sending packets to the target

    # with send socket and recv socket :

        # warn_flag = 0 # simple counter

        # for x in range(data.TTL_RANGE +1)
            
            # try:
                # handle TTL by setsockopt; the value is x
                # use socket to send the packet
                # start the timer for the RTT
                #reset the warn_flag    
            # except OSError
                        # except:
            # if warn_flag >= 3:

                #  inform user that something went wrong in the delivery
                # bye_bye
            # else:
                continue
            
             # Start receiving packets from the target


            # try:
                # answer.timeout = ???
                # response, device_ip = read response
                # stop the timee for the RTT
                # calculate the RTT
                # r_key = unpack(response)      # unpack response to retrieve Icmp Type,Code
                    # if the unpack fails the type, code will be ("*")
                # print_response (r_key, device, x, RTT, data )
            # except socket_time-out
                # print_response ("*", "*" , x, RTT, data )



    




