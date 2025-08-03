# PROGRAM NAME: track_it
# FUNCTION NAME: send_recv.py
# PARAMETERS: data
# PURPOSE: Send/Recv the packets to check the netowrok topology 

###################################
# IMPORTED MODULES
###################################

import socket # socket to create socket
from colorama import Fore, init, Style, Back # colorama to format possible warnings
import time # time to manage a waiting time between sent packets and his answers

###################################
# IMPORTED FUNCTIONS
###################################

from print_response import print_response
from unpack import unpack
from bye_bye import bye_bye

###################################
# CORE FUNCTION
###################################


def send_recv(data,):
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

    init(autoreset=True)    # reset to default color/mode output
    # define the socket protocol as variable
    
    if data.packet_type == "ICMP":
        s_protocol = socket.IPPROTO_ICMP
        address_tuple = (data.target_ip, 0) # tuple used by socket.sendto(bytes, address)
    else:
        s_protocol = socket.IPPROTO_UDP
        address_tuple = (data.target_ip, data.UDP_port) # tuple used by socket.sendto(bytes, address)

    warn_flag = 0 # simple counter
    while True:     # create the sender socket

        try:
            warn_flag += 1 # increase warn_flag at every try 
            sender = socket.socket(socket.AF_INET, socket.SOCK_RAW, s_protocol) # create the sender socket by data parameters
            break
        except OSError as error:
            if warn_flag >= 3:
                print(
                    f"{Fore.RED}{Style.BRIGHT}WARNING{Style.RESET_ALL}: "
                    f"{Fore.YELLOW} The program is not able to create the sender socket{Style.RESET_ALL}.\n"
                    f"{Fore.RED}Error Info{Style.RESET_ALL}= {error}"
                )
                bye_bye()
            else:
                continue

    # create the receiver socket
    
    warn_flag = 0 # simple counter
    while True:     # create the sender socket

        try:
            warn_flag += 1 # increase warn_flag at every try 
            answer = socket.socket(socket.AF_INET,socket.SOCK_RAW, socket.IPPROTO_ICMP )  # create the sender socket by data parameters
            break
        except OSError as error:
            if warn_flag >= 3:
                print(
                    f"{Fore.RED}{Style.BRIGHT}WARNING{Style.RESET_ALL}: "
                    f"{Fore.YELLOW} The program is not able to create the receiver socket{Style.RESET_ALL}.\n"
                    f"{Fore.RED}Error Info{Style.RESET_ALL}= {error}"
                )
                bye_bye()
            else:
                continue

    # Start sending packets to the target

        with sender, answer:

            warn_flag = 0 # simple counter
            
            for x in range(data.TTL_range[0], data.TTL_range[1] + 1):
                
                try:
                    warn_flag += 1
                    sender.setsockopt(socket.IPPROTO_IP, socket.IP_TTL, x)
                    sender.sendto(data.pad_load, address_tuple)#use socket to send the packet
                    start = time.time() # start the timer for the RTT       
                    warn_flag = 0 # simple counter

                except OSError as error:
                    if warn_flag >= 3:
                        print(
                            f"{Fore.RED}{Style.BRIGHT}WARNING{Style.RESET_ALL}: "
                            f"{Fore.YELLOW} The program is not able to send packets{Style.RESET_ALL}.\n"
                            f"{Fore.RED}Error Info{Style.RESET_ALL}= {error}"
                        )
                        bye_bye()
                    else:
                        continue

    # Start receiving packets from the target

                print(f"{Fore.GREEN}{Style.BRIGHT}"
                f"TTL |"
                f" IP Address       |"
                f" RTT       |"
                f" Type-Code-Response"
                f"{Style.RESET_ALL}"
                )           


                try:
                    answer.settimeout(5) # answer.timeout = ???
                    response, device_ip = answer.recvfrom(2048) # response, device_ip = read response
                    end = time.time()                       # stop timer
                    rtt = (end - start)*1000 # calculate RTT
                    r_key = unpack(response)            # extract ICMP type,code
                    print_response (r_key, device_ip, x, rtt, data )
                except socket.timeout:
                    print_response ("*", "*" , x, "*", data )



    




