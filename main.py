from note_manager import NoteManager
from ai_service import AIService
from message_decorator import MessageDecorator

# Create note manager instance
note_manager = NoteManager()
ai_service = AIService()
msg_decorator = MessageDecorator()

def main():

    try:
        print('Enter your notes (type `done` when finished):\n')

        # Generate notes
        notes = note_manager.generate_notes()

        print('\nWriting notes to the file...')

        # Save notes in to a separate file
        response = note_manager.save_note()

        if response is not None:
            print(f'file saved: {response} \n')

            print('Notes saved successfully!')
            print(f'Total notes saved: {len(notes)}')
        else:
            print('Something went wrong. Please try again.')

        # AI Analysis start here
        print('\nAI ANALYSIS OF YOUR NOTES...\n')

        response = ai_service.ask_from_ai(notes)
        message = msg_decorator.decorate_message(response)

        print(message)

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


if __name__ == '__main__':
    main()
    # Today I learn about python file handling
    # I need to remember to practice regex tomorrow
    # The weather was beautiful today
    # I completed 3 codding projects this week
