def signup_user():
    while True:
        email = input('Enter your email: ')
        if email.lower() == 'exit':
            print('Goodbye')
            break
        with open("emails.txt", "a") as file:
            file.write(email + '\n')

        print('Email added successfully')

if __name__ == '__main__':
    signup_user()