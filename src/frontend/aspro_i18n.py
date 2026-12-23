"""Minimal English/Spanish message catalog for the ASPRO GTK frontend.

English is the default. Spanish is used when the locale starts with "es".
Set ASPRO_LANG=en or ASPRO_LANG=es to force a language.
"""
import os


def _detect():
    for name in ("ASPRO_LANG", "LC_ALL", "LC_MESSAGES", "LANG"):
        value = os.environ.get(name, "")
        if value:
            return "es" if value.lower().startswith("es") else "en"
    return "en"


LANG = _detect()

ES = {
    "ASPRO Emulator": "Emulador ASPRO",
    "ASPRO Emulator \u2014 PC: {state}": "Emulador ASPRO \u2014 PC: {state}",
    "ASPRO \u2014 waiting for the core": "ASPRO \u2014 esperando al n\u00facleo",
    "File": "Archivo",
    "Open Pro ROM\u2026": "Abrir ROM del Pro\u2026",
    "Open bootstrap payload\u2026": "Abrir payload de arranque\u2026",
    "Normal boot": "Arranque normal",
    "Save screenshot\u2026": "Guardar captura\u2026",
    "Quit": "Salir",
    "Machine": "M\u00e1quina",
    "Reset AlphaSmart Pro": "Reiniciar AlphaSmart Pro",
    "PC connected": "PC conectada",
    "View": "Ver",
    "LCD scale {n}\u00d7": "Escala del LCD {n}\u00d7",
    "Full screen": "Pantalla completa",
    "Settings": "Configuraci\u00f3n",
    "Open ROM and payload folder": "Abrir carpeta de ROM y payload",
    "Help": "Ayuda",
    "About ASPRO Emulator": "Acerca de ASPRO",
    "Cancel": "Cancelar",
    "Open": "Abrir",
    "Save": "Guardar",
    "Save LCD": "Guardar LCD",
    "Original AlphaSmart Pro ROM \u2014 32768 bytes": "ROM original del AlphaSmart Pro \u2014 32768 bytes",
    "HC11D0 bootstrap payload (1..192 bytes)": "Payload de arranque HC11D0 (1 a 192 bytes)",
    "Invalid ROM: 32768 bytes required": "ROM no v\u00e1lida: se requieren 32768 bytes",
    "ROM installed in the private ASPRO folder. Close and reopen to apply.": "ROM instalada en la carpeta privada de ASPRO. Cierra y vuelve a abrir para aplicarla.",
    "Invalid payload: 192-byte limit": "Payload no v\u00e1lido: l\u00edmite de 192 bytes",
    "PC Send captured: ": "Env\u00edo desde PC capturado: ",
    "An emulator of the AlphaSmart Pro, built on MAME with a GTK window and menus.": "Un emulador del AlphaSmart Pro, basado en MAME, con ventana GTK y men\u00fas.",
    "ROMs and firmware are not included and must be supplied by the user.": "Las ROM y el firmware no se incluyen; los debe aportar el usuario.",
    "AlphaSmart is a trademark of its owner. This project is not affiliated with or endorsed by them.": "AlphaSmart es una marca de su propietario. Este proyecto no est\u00e1 afiliado ni respaldado por ellos.",
    "ASPRO \u2014 configuration error": "ASPRO \u2014 error de configuraci\u00f3n",
    "Missing valid original ROM: ": "Falta una ROM original v\u00e1lida: ",
    "Unexpected SHA-1 for original ROM: ": "SHA-1 inesperado para la ROM original: ",
    "ASPRO core missing": "Falta el n\u00facleo de ASPRO",
}


def _(text):
    return ES.get(text, text) if LANG == "es" else text
