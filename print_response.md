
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

    # try: 
    # ihl_value = response[0] & 0x0F    # calculate the value of IHL with & op to drop the version bits
    # header_len = ihl_value * 4
    # response = response[header_len:]
    # icmp_header = response[:8]
    # i_type, i_code, i_checksum, i_Id, i_seq = struct.unpack('!BBHHH', icmp_header) # unpack in signel variable
    # r_key = (i_type, i_code) 
    
    # if r_key in data.icmp_dict
        # icmp_code = use response to retrieve definition from data.icmp_dict
    # else
        # icmp_code = f"Noted an unexpected response:{r_key}.


    # out_str = create a string of output:
        #X, Device_IP, rtt , data.icmp_dict(response)
    # store the string in data.answer_dict with x as key
    # display the string.
    # no return (side effects only)









