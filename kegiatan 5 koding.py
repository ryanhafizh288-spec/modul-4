import getpass

# Memperbaiki penulisan variabel input
uid = input('masukkan user id anda: ')
pwd = getpass.getpass('masukkan password anda: ')

print('\n===Data Login anda===')
print('username:', uid)
print('password:', pwd)