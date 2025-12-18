from datetime import datetime


class NoteManager:
    def __init__(self):
        self.__notes = []

    def generate_notes(self) -> list:
        """ Generate notes """
        while True:
            user_input = input('Note: ')

            if user_input.lower() == 'done':
                break

            if user_input:
                self.__notes.append(user_input)
            else:
                continue

        return self.__notes


    def save_note(self) -> str | None:
        """ Save note to disk """
        now = datetime.now()
        file_name = f'notes_{now.strftime('%Y-%m-%d-%H-%M-%S')}.txt'

        if not self.__notes:
            return None

        with open(file_name, 'at', encoding='utf-8') as file:
            file.write('\n'.join(self.__notes))

        return file_name