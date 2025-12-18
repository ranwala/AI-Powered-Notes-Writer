from modules.note_manager import NoteManager
from modules.ai_service import AIService
from modules.message_decorator import MessageDecorator

# Create instances
note_manager = NoteManager()
ai_service = AIService()
msg_decorator = MessageDecorator()

def main():

    print('Enter your notes (type `done` when finished):\n')

    try:
        # Generate notes
        notes = note_manager.generate_notes()

        print('\n📝Writing notes to the file...')

        # Save notes in to a separate file
        response = note_manager.save_note()

        if response is not None:
            print(f'✅file saved: {response} \n')

            print('✅Notes saved successfully!')
            print(f'📝Total notes saved: {len(notes)}')
        else:
            print('❌Something went wrong. Please try again.')
            return

        # AI Analysis start here
        print('\n🤩AI ANALYSIS OF YOUR NOTES...\n')

        ai_response = ai_service.ask_from_ai(notes)
        message = msg_decorator.decorate_message(ai_response)

        print(message)

        print('\n✅Done')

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
    """ Add new notes
    When you finish adding notes type 'done'
    It will save added notes in to a .txt file
    It will analys your notes with Gemini AI
    """
    main()
