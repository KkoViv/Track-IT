
# PROGRAM NAME: track_it
# FUNCTION NAME: print_response
# PARAMETERS: from send_recv : response, device_ip, x is the current TTL value from a For loop , rtt , data is the class of parameters
# PURPOSE: Display received results and store them in a temporary dict.

###################################
# IMPORTED MODULES
###################################

Colorama
stuct to parse the response

###################################
# IMPORTED FUNCTIONS
###################################


###################################
# CORE FUNCTION
###################################


def FUNCTION_NAME(response, device_ip, x, rtt, data):
	"""
	This function is responsible to display the result in the stdout and at the same time store them in the data.answer_dict = {} , with "x" as key and value a string builded by parameters values.
	"""

    # init colorama init(autoreset=True)

    # if r_key in data.icmp_dict
        # icmp_code = use response to retrieve definition from data.icmp_dict
    # elif r_key == (99, 99)
        # icmp_code = f"{Fore.RED}.inform user that we receive a malformed packet frm device_ip, the rtt can be displayed:{r_key}{Style.RESET_ALL}
    # else
        # icmp_code = f"{Fore.YELLOW}Noted an unexpected response:{r_key}{Style.RESET_ALL}.


    # out_str = create a string of output:
    f"{x:>3} | { device_ip:<15} | {RTT:^8} |  data.icmp_dict(response)"
    # store the string in data.answer_dict with x as key
    # display the string.
    # no return (side effects only)


print(f"{Fore.GREEN}{Style.BRIGHT}"
    f"TTL |"
    f" IP Address       |"
    f" RTT       |"
    f" Type-Code-Response"
    f"{Style.RESET_ALL}"
)







