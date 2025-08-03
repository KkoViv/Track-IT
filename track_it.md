// WRITE function responsability

// WRITE legal disclaimer

// import module Currenctly only colorama needed

// import all function called below

DECLARE track_it()

PRINT a welcome banner

DATA = CALL parameters() no arguments / no return
    >>> function that create parameters class

LOOP boolean while True

    // TO DO when iteractive mode will be added

    ENTER in a while true
        RETRIVE INPUT "Interactive or Normal?"
        CHECK the input i/n
        RIGHT update interactive boolean 
            exit the loop
        WRONG ask again

    IF the interactive mode is True
        CALL interactive() no return
            >>> the function that manage interactive mode >>> socket/packet creation in user input loop -> output -> save the output.
    ELSE
        CALL normal_mode() no return
            >>> the fucntion that manage the not interactive mode >>> socket/packet creation inside a for loop inside the TTL range -> output -> save the output
    // exit TO DO

    CALL normal_mode(parameters) no return
            >>> the function that manage the not interactive mode >>> retrive user input, socket/packet creation inside a for loop inside the TTL range -> output -> save the output
    
    LOOP while boolean True
        ASK user with .lower() if he wants to save result y/n
        IF Yes
            CALL store_data
        ELIF No
            break
        ELSE
            PRINT warning asking right input
            continue    

    LOOP while boolean True
        ASK user with .lower() if he wants to exit or runs another time the program y/n
        IF Yes
            BREAK
        ELIF No
            CALL bye_bye() no arguments / no return
                >>> function that provides a good exit from the program
        ELSE
            PRINT warning asking right input
            continue    


CODE if __name__ == "__main__": track_it()