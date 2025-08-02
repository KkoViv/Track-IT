# PROGRAM NAME: track_it
# FUNCTION NAME: unpack
# PARAMETERS: receive raw response from recvfrom()
# PURPOSE: extract ftom the response the Icmp type and code

###################################
# IMPORTED MODULES
###################################

import struct

###################################
# IMPORTED FUNCTIONS
###################################


###################################
# CORE FUNCTION
###################################


def unpack(recv_data):
    """
    The function receives the response as raw data and unpack it to return ICMP Type and Code
    """
    try:

            # Check overall length to safely access recv_data[0]
        if len(recv_data) < 1:
            raise ValueError("Packet too short to read IHL")
        
        ihl_value = recv_data[0] & 0x0F                        # calculate the value of IHL with & op to drop the version bits
        ip_header_length = ihl_value * 4                    # calculate the lenght of ip header
        
            # Check if packet is long enough to contain IP header + ICMP header
        if len(recv_data) < ip_header_length + 8:
            raise ValueError("Packet too short for ICMP header")

        recv_data = recv_data[ip_header_length:]                  # parse the recv_data to take only the ICMP packet

        icmp_header = recv_data[:8]

        i_type, i_code, i_checksum, i_Id, i_seq = struct.unpack('!BBHHH', icmp_header) # unpack in signel variables
        ret_value = (i_type, i_code)

    except struct.error:
        ret_value = ("*", "*")
    except Exception:
        ret_value = ("*", "*")


    return ret_value

