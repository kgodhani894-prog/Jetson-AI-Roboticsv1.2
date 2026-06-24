import threading
import time
import random



class MouthController:


    def __init__(self, callback):

        self.callback = callback

        self.running = False

        self.thread = None



    def start(self, text):

        self.running = True


        self.thread = threading.Thread(
            target=self.animate,
            args=(text,)
        )


        self.thread.daemon = True

        self.thread.start()





    def stop(self):

        self.running = False


        if self.callback:

            self.callback(
                "smile"
            )







    def get_shape(self, char):


        char = char.lower()



        if char in [
            "m",
            "b",
            "p"
        ]:

            return "closed"



        if char in [
            "a"
        ]:

            return "wide"



        if char in [
            "o",
            "u"
        ]:

            return "round"



        if char in [
            "e",
            "i",
            "y"
        ]:

            return "smile"



        return "small"







    def animate(self,text):


        for char in text:


            if not self.running:

                break



            shape = self.get_shape(
                char
            )



            if self.callback:

                self.callback(
                    shape
                )



            # smooth talking speed

            time.sleep(
                random.uniform(
                    0.06,
                    0.12
                )
            )



        self.stop()