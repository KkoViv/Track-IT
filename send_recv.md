# !!!!!!!! The below function is not called by the main function    
#send_recv(parameters) # using the sockets in parameters class send and receive packet handling 

#    ????????????? better to use a send function and a receptacle to avoid tricky time-out handling? We can use the unix time to calculate time beetween sending and receiving?
#
#   Uses the stored socket in the class to send the crafted packet with current TTL.
#    Waits for a response or times out.
#    Processes reply: ICMP Time Exceeded or Echo Reply.