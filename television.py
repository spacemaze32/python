class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    

    def __init__(self) -> None:
        """
        Function that initizializes the Television object.
        """
        self.__muted = False
        self.__status = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Function that allows the user to set the Television power on and off.
        """
        if self.__status == False:
            self.__status = True

        else:
            self.__status = False

    def mute(self) -> None:
        """
        Function that allows the user to mute and unmute the Television.
        """
        if self.__status:
            if self.__muted == False:
                self.__muted = True

            else:
                self.__muted = False

    def channel_up(self) -> None:
        """
        Function that allows the user to increase the Television channel once per call. 
        If channel is set to maximum value of 3 on call, value will wrap to minimum channel value before counting up again.
        """
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1

            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """
        Function that allows the user to decrease the Television channel once per call. 
        If channel is set to minimum value of 0 on call, value will wrap to maximum channel value before counting down again.
        """
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1

            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """
        Function that allows the user to increase the volume of the television once per call. 
        If Television is muted, this function will unmute it.
        """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Function that allows the user to decrease the volume of the television once per call. 
        If Television is muted, this function will unmute it.
        """
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Function that allows print statement to print Television attributes in real time.
        :return: Television attributes in the format 'Power = current power, Channel = current channel, Volume = current volume'
        """
        if self.__muted:
           return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        
        else:
            return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"