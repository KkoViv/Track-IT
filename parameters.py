# parameters(), a function that store all parameters neeeded to handle the tracking job

###################################
# IMPORTED MODULES
###################################

# no modules neeeded

###################################
# IMPORTED functions
###################################

# no functions neeeded 

###################################
# Core FUNCTION
###################################

class parameters:

    def __init__(self):

        self.interactive_mode = None
        self.target_ip = None
        self.packet_type = None
        self.pad_load = b'ABCDEFGHIJKLMNOP'  # 16-byte fixed padding
        self.TTL_range = []
        self.UDP_port = 50980
        self.answer_dict = {0: f"TTL |     HOP IP     |  RTT  | ICMP Type, Code - Definition "}
        self.icmp_dict =  {
            (0, 0): "Echo Reply - No Code Definition",
            (3, 0): "Destination Unreachable - Net Unreachable",
            (3, 1): "Destination Unreachable - Host Unreachable",
            (3, 2): "Destination Unreachable - Protocol Unreachable",
            (3, 3): "Destination Unreachable - Port Unreachable",
            (3, 4): "Destination Unreachable - Fragmentation Needed and Don't Fragment was Set",
            (3, 5): "Destination Unreachable - Source Route Failed",
            (3, 6): "Destination Unreachable - Destination Network Unknown",
            (3, 7): "Destination Unreachable - Destination Host Unknown",
            (3, 8): "Destination Unreachable - Source Host Isolated",
            (3, 9): "Destination Unreachable - Communication with Destination Network is Administratively Prohibited",
            (3, 10): "Destination Unreachable - Communication with Destination Host is Administratively Prohibited",
            (3, 11): "Destination Unreachable - Destination Network Unreachable for Type of Service",
            (3, 12): "Destination Unreachable - Destination Host Unreachable for Type of Service",
            (3, 13): "Destination Unreachable - Communication Administratively Prohibited",
            (3, 14): "Destination Unreachable - Host Precedence Violation",
            (3, 15): "Destination Unreachable - Precedence Cutoff in Effect",
            (5, 0): "Redirect - Redirect Datagram for the Network (or subnet)",
            (5, 1): "Redirect - Redirect Datagram for the Host",
            (5, 2): "Redirect - Redirect Datagram for the Type of Service and Network",
            (5, 3): "Redirect - Redirect Datagram for the Type of Service and Host",
            (8, 0): "Echo - No Code Definition",
            (9, 0): "Router Advertisement - Normal router advertisement",
            (9, 16): "Router Advertisement - Does not route common traffic",
            (10, 0): "Router Solicitation - No Code Definition",
            (11, 0): "Time Exceeded - Time to Live exceeded in Transit",
            (11, 1): "Time Exceeded - Fragment Reassembly Time Exceeded",
            (12, 0): "Parameter Problem - Pointer indicates the error",
            (12, 1): "Parameter Problem - Missing a Required Option",
            (12, 2): "Parameter Problem - Bad Length",
            (13, 0): "Timestamp - No Code Definition",
            (14, 0): "Timestamp Reply - No Code Definition",
            (40, 0): "Photuris - Bad SPI",
            (40, 1): "Photuris - Authentication Failed",
            (40, 2): "Photuris - Decompression Failed",
            (40, 3): "Photuris - Decryption Failed",
            (40, 4): "Photuris - Need Authentication",
            (40, 5): "Photuris - Need Authorization",
            (42, 0): "Extended Echo Request - No Error",
            (43, 0): "Extended Echo Reply - No Error",
            (43, 1): "Extended Echo Reply - Malformed Query",
            (43, 2): "Extended Echo Reply - No Such Interface",
            (43, 3): "Extended Echo Reply - No Such Table Entry",
            (43, 4): "Extended Echo Reply - Multiple Interfaces Satisfy Query",
        }

        self.time_out = 2
        self.raw_socket = None      # store the socket to send
        self.receptacle = None      # store the socket to receive
