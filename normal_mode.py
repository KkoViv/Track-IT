# PROGRAM NAME : track_it
# FUNCTION NAME: normal_mode
# PARAMETERS: data
# PURPOSE: This function retrieve the input from the user calling function
# to validate them storing them in the data clasS
# calling functions to perform the tracking 

###################################
# IMPORTED MODULES
###################################

import ipaddress         # needed to check valid IP
from colorama import Fore, Back, init, Style

###################################
# IMPORTED FUNCTIONS
###################################

from send_recv import send_recv
from store_data import store_data

###################################
# CORE FUNCTION
###################################

def normal_mode(data):
    """
    Retrieve and validate user input for target IP and protocol choice,
    update the data object accordingly, and perform network tracking.

    Parameters:
        data (DataClass): An object containing tracking parameters and user inputs.

    No return value; modifies the data object and calls tracking functions.
    """

    # HANDLE the request for a Valid IP
    while True:
        try:
            user_IP = input(f"{Fore.GREEN}Please insert valid IP address: {Style.RESET_ALL}")
            check_ip = ipaddress.ip_address(user_IP)
            data.target_ip = user_IP
            break
        except ValueError as error:
            print(
                f"{Fore.YELLOW}>>> {Style.RESET_ALL}"
                f"{Fore.RED}{Style.BRIGHT}{error}{Style.RESET_ALL}"
                f"{Fore.YELLOW}{Style.BRIGHT}Seems that your IP is invalid\n"
                )
    # START informative banner 
    print(
        f"{Fore.GREEN}{Style.BRIGHT}Why choose UDP or ICMP?{Style.RESET_ALL}\n"
        f"Different operating systems handle traceroute probes using different protocols.\n"
        f"Generally:\n"
        f"  > Windows systems use {Fore.CYAN}ICMP echo requests{Style.RESET_ALL} for traceroute.\n"
        f"  > Linux and macOS systems commonly use {Fore.CYAN}UDP packets{Style.RESET_ALL} with varying TTL values.\n"
        f"\n"
        f"In{Fore.GREEN} Normal mode{Style.RESET_ALL} select the protocol based on the target system's OS.\n"
        f"In{Fore.GREEN} Interactive mode{Style.RESET_ALL}  you can dynamically switch protocols to observe different responses and behaviors. "
        )
    # END informative banner 

    # HANDLE the request for a protocol choice
    while True:
        packet_c = input(
            f"Do you want to select "
            f"{Fore.GREEN}U{Style.RESET_ALL}DP or {Fore.GREEN}I{Style.RESET_ALL}CMP protocol"
            f" (u or i): "
        ).lower()
        if packet_c == "i":
            data.packet_type = "ICMP"
            break
        elif packet_c == "u":
            data.packet_type = "UDP"
            break
        else:
            print(
                f"{Fore.RED}>>> {Style.RESET_ALL}"
                f"{Fore.YELLOW}{Style.BRIGHT}Seems that your choice is invalid\n"
                )
            continue
    
    data.TTL_range = [1,30]         # in normal mode the TTL range is fixed
    send_recv(data)                 # call function responsible to perform the tracking
    store_data(data)                # call the function that display result and store them



