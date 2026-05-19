# Jonathan Gabriel Morales Torres
# Crud #2
import pwinput
import Biblioteca
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Jona Jona")
print(Fore.LIGHTBLACK_EX + titulo + Style.RESET_ALL)

user_c= "jona"
ps_c = "papayero"
print(" -- Good morning :D --\n -- Bienvenido a mi librería --")

while True:


    user = input("Escriba su usuario: ").strip()
    ps = pwinput.pwinput(prompt="Escribe tu contraseña: ", mask="*").strip()

    if user == "" or ps == "":
        print("\nNo puede dejar espacios vacíos\n")
    elif user == user_c and ps_c == ps:
        Biblioteca.activar()

    else:
        print("\nInválido, intente de nuevo\n")