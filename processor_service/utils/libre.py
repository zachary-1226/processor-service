import os
import platform

from processor_service.exceptions import ConvertError
from processor_service.utils.commands import run


def find(name: str, paths: list):
    for path in paths:
        for root, dirs, files in os.walk(path):
            if name in files:
                return os.path.join(root, name)


# Search for soffice in common installation paths


def get_command():
    _os = platform.system()
    ext_d = os.path.abspath(" ")

    match _os:
        case "Windows":
            paths = ['\\Program Files', '\\Program Files (x86)', '\\ProgramData', '\\Users']
            slash = '\\'
            cd = f'{ext_d[:-2]}{slash}static{slash}'
            libre_path = find('soffice.exe', paths)
            command = f'cd {cd} && "{libre_path}" --headless --convert-to pdf'
        case "Linux":
            slash = '/'
            cd = f'{ext_d[:-2]}{slash}static{slash}'
            command = f'cd {cd}; libreoffice --headless --convert-to pdf'
        case "Darwin":
            slash = '/'
            cd = f'{ext_d[:-2]}{slash}static{slash}'
            command = f'cd {cd}; soffice --headless --convert-to pdf'

    async def command_exec(filename: str, _new_filename: str):
        await run(f'{command} {filename}')
        os.remove(f'{cd}{filename}')  # Удаляет старый файл после конвертации
        if not os.path.exists(f'{cd}{_new_filename}'):  # Проверка на успешность конвертации
            raise ConvertError()

    return command_exec


# Executes command and handles file directory independent of OS
