# PROGRAM NAME : track_it
# FUNCTION NAME: normal_mode
# PURPOSE: This function retrieve the input from the user calling function to validate them storing them in the data class, calling functions to perform the tracking 


###################################
# IMPORTED MODULES
###################################

IMPORT colorama to format answer and warning
IMPORT ipaddress to check IP target

###################################
# IMPORTED functions
###################################

IMPORT send_recv
IMPORT store_data

###################################
# CORE FUNCTION
###################################


DEFINE THE FUNCTION that receives data from track_it()

LOOP boolean while
    TRY:
        ASK input to fill target_ip
        CHECK BY ipdddress on the input
            IF valid
                UPDATE data.target_ip
        BREAK
    EXCEPT:
        PRINT a warning about invalid ip address
        CONTINUE

PRINT why UDP vs ICMP

LOOP boolean while
    ASK with .lower() input to input packet type u or i
        IF i or u
            UPDATE data.packet_type
            break
        else:
            PRINT a warning
            CONTINUE

# normal_mode runs a standard tracking no need to ask TTL_range or UDP port number

UPDATE data.TTL_range = [1,30]

# END the user input phase for normal mode

CALL send_recv(data) function that handle the socket functionality 
CALL store_data(data) function that display the result and ask user if he wants to save the result.

# exit the function not return needed







    

