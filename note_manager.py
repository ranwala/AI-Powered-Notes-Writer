from datetime import datetime


class NoteManager:
    def __init__(self):
        self.__notes = []

    def generate_notes(self):

        while True:
            user_input = input('Note: ')

            if user_input.lower() == 'done':
                break

            self.__notes.append(user_input)

        return self.__notes


    def save_note(self) -> str | None:
        now = datetime.now()
        file_name = f'notes_{now.strftime('%Y-%m-%d-%H-%M-%S')}.txt'

        with open(file_name, 'at', encoding='utf-8') as file:
            file.write('\n'.join(self.__notes))

        return file_name