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
        
