# Завдання 1


# bad_names = [" іванов пЕТРО", "сидорЕНКО марія ", " Коваленко    АНДРІЙ", " мИХАЙЛЕНКО оЛЕНА   "]
#
# for name in bad_names:
#     normal_names = name.strip().title()
#     normal_names = normal_names.split()
#     normal_names = " ".join(normal_names)
#     print(normal_names)


# Завдання 2

# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
# norm_passwords = []
#
# for password in bad_passwords:
#     password = password.split()
#     password = "".join(password)
#     password = password.replace("-","")
#     if password.isdigit() and len(password) == 16:
#         password = password[:4] + "********" + password[-4:]
#         norm_passwords.append(password)
#
# print(norm_passwords)

# Завдання 3
