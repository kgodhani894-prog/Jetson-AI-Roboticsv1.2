import pyttsx3

from audio.mouth_controller import MouthController




def speak(
    text,
    start_callback=None,
    end_callback=None,
    mouth_callback=None
):


    try:


        if start_callback:

            start_callback()



        mouth = MouthController(
            mouth_callback
        )



        mouth.start(
            text
        )





        engine = pyttsx3.init()



        engine.setProperty(
            "rate",
            175
        )


        engine.setProperty(
            "volume",
            1.0
        )



        voices = engine.getProperty(
            "voices"
        )



        if len(voices) > 1:

            engine.setProperty(
                "voice",
                voices[1].id
            )





        engine.say(
            text
        )


        engine.runAndWait()



        engine.stop()



        mouth.stop()





        if end_callback:

            end_callback()






    except Exception as e:


        print(
            "Voice error:",
            e
        )


        if end_callback:

            end_callback()