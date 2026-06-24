import ollama



def ask_office_ai(message):


    response = ollama.chat(

        model="llama3.2",

        messages=[

            {
                "role": "system",

                "content":
                """
You are an AI office receptionist robot.

Your job is to help visitors and employees.

You can:

- Welcome visitors
- Answer office questions
- Explain procedures
- Give directions
- Help employees find information
- Provide friendly assistance

You are polite, professional, and concise.

Do not talk about being an AI model.

Respond naturally like a helpful office assistant.
"""
            },


            {
                "role": "user",

                "content": message
            }

        ]

    )


    return response["message"]["content"].strip()





if __name__ == "__main__":


    print(
        "Office Assistant AI started"
    )


    while True:


        question = input(
            "\nVisitor: "
        )


        if question.lower() == "exit":

            break



        answer = ask_office_ai(
            question
        )


        print(
            "\nRobot:",
            answer
        )