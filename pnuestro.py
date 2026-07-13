
import win32com.client

# Crear instancia de Word
word = win32com.client.Dispatch("Word.Application")

# Hacer visible Word (opcional)
word.Visible = True

# Crear un documento nuevo
doc = word.Documents.Add()

# Texto del Padrenuestro
texto = """Padre nuestro que estás en el cielo,
santificado sea tu Nombre;
venga a nosotros tu reino;
hágase tu voluntad en la tierra como en el cielo.
Danos hoy nuestro pan de cada día;
perdona nuestras ofensas,
como también nosotros perdonamos a los que nos ofenden;
no nos dejes caer en la tentación,
y líbranos del mal. Amén.
"""

# Escribir el texto en el documento
doc.Content.Text = texto

# Esperar unos segundos (opcional para ver el resultado)
import time
time.sleep(10)

# Cerrar el documento SIN guardar
doc.Close(False)

# Cerrar Word
word.Quit()
