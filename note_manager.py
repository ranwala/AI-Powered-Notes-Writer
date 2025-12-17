from datetime import datetime


class NoteManager:

    @classmethod
    def save_note(cls, note: list[str]) -> str | None:
        try:
            now = datetime.now()
            file_name = f'notes_{now.strftime('%Y-%m-%d-%H-%M-%S')}.txt'

            with open(file_name, 'at', encoding='utf-8') as file:
                file.write('\n'.join(note))

            return file_name

        except FileNotFoundError as fe:
            print(f'Note does not exist {fe}')
        except PermissionError as pe:
            print(f'Permission denied {pe}')
        except OSError as oe:
            print(f'OS error {oe}')
        except ValueError as ve:
            print(f'Value error {ve}')
        except Exception as ex:
            print(f'Unknown error {ex}')

        return None