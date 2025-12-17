from note_manager import NoteManager

# Create note manager instance
note_manager = NoteManager()

def main():

    print('Enter your notes (type `done` when finished):\n')

    user_input = ''
    notes = []

    while user_input != 'done':
        user_input = input('Note: ')

        if user_input.lower() == 'done':
            break

        notes.append(user_input)

    print('\nWriting notes to the file...')

    # Save notes in to a separate file
    response = note_manager.save_note(notes)

    if response is not None:
        print(f'file saved: {response} \n')

        print('Notes saved successfully!')
        print(f'Total notes saved: {len(notes)}')
    else:
        print('Something went wrong. Please try again.')


if __name__ == '__main__':
    main()