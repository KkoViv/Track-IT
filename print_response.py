
# PROGRAM NAME: track_it
# FUNCTION NAME: print_response
# PARAMETERS: from send_recv : response, device_ip, x is the current TTL value from a For loop , rtt , data is the class of parameters
# PURPOSE: Display received results and store them in a temporary dict.

###################################
# IMPORTED MODULES
###################################

from colorama import Fore, init, Style, Back

###################################
# IMPORTED FUNCTIONS
###################################


###################################
# CORE FUNCTION
###################################


def print_response(r_key, device_ip, x, rtt, data):
    """
    This function is responsible to display the result in the stdout and at the same time store them in the data.answer_dict = {} , with "x" as key and value a string builded by parameters values.
    """

    init(autoreset=True)  # init colorama 

    if r_key in data.icmp_dict:
        icmp_code = r_key
        icmp_value = data.icmp_dict[r_key]
    elif r_key == (99, 99):
        icmp_code = ("*", "*")
        icmp_value = f"{Fore.RED}.Received malformed packet{Style.RESET_ALL}"
    elif r_key == "*":
        icmp_code = ("*", "*")
        icmp_value = f"{Fore.YELLOW}Noted an unexpected response:{r_key}{Style.RESET_ALL}"
    else:
        icmp_code = ("*", "*")
        icmp_value = f"{Fore.YELLOW}Noted an unexpected response:{r_key}{Style.RESET_ALL}"


    out_str = f"{x:>3} | { device_ip:<15} | {rtt:^8} | {icmp_code}, {icmp_value }"
    data.answer_dict[x] = out_str   # store the string in data.answer_dict with x as key
    print(out_str)          #display the string.
    # no return (side effects only)








