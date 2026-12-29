                       ##      English
-----------------------------------------------------------------------------------

#                    Metadata Atlas Builder
  
   Ligthweight Python Command Line Interface(CLI) Tool that Build Metadata of Sprite Atlas Sheets in Xml or Json Format
   for Pipelines of 2D GameEngines and Edition Tools 
 
 ## Overview
** Inputs: ** the Image Filename (Png or Bmp) , grid Size, Margin of Atlas and Sprites Separation (in pixels)
** Output: ** Structured Json or Xml File With the Metadata (already to Load in Game Engines or Editors)
** Interface: ** Command-Line Interface (CLI) using argparse, has a Interactive Mode (-i) for Get The Input and Output Data with input() Command of Python
** Dependences: ** Python Standard library only (argparse,pathlib,os,xml.etree.ElementTree,json)

## Input Args Order
  ** -First Arg: ** Image Filename (Png or Bmp Format)
  ** -Second Arg: ** Grid Size in Pixels
  ** -Third Arg: ** Margin of Atlas in Pixels
  ** -Four Arg: ** Separation of Sprites in Pixels

## Usage
  Execute the Script Using the Bash Command Lines, the json_build.py for json format and xml_build.py for xml format
  
### Run Modes:

** bash Command with Input and Output:**
   python json_build.py image.png 32 2 2 -o Test.json 
   python xml_build.py image.png 32 2 2 -o Test.xml
  
** bash Command without Output (Use Same Image Name as output with json or xml extension) **
    python json_build.py image.png 32 2 2 
    python xml_build.py image.png 32 2 2 
  
  
** Interactive Mode (the Args are Requested by Input() command of Python) **
    python json_build.py -i
    python xml_build.py -i

## Samples:
  Sample Xml Output:XML_Output_Sample.xml
  Sample Json Output:XML_Output_Sample.json
  
## Notes:
  -Automatically Append .xml or .json extension if it is Omitted
  -Only Build Metadata using a Determinate Grid Size , Margin and Separation Not Pack the Images
  -A Image is Requerid for Get the Width and Height of Atlas
 
 
                         ##      Español
-----------------------------------------------------------------------------------

#                 XML-JSON Atlas Convertidor
  
  Herramienta Ligera de Linea de Comandos de Python que Construye Metadata de Atlas en Archivos XML o JSON 
  para Pipelines de 2D GameEngines y Herramientas de Edicion
 
 ## Overview
** Entradas: ** Nombre de la Imagen (Formato Png o Bmp), tamaño de la grid, margen del atlas y separacion de Sprites en Pixeles
** Salidas: ** Archivo Json Estructurado o XML con la Metadata(Listo para Cargar en Game Engines o Editores)
** Interfaz: ** Interfaz de Line de Comandos usando argparse, Tiene un Modo Interactivo (-i) para Obtener los Datos de Entrada y Salida con el comando input() de Python
** Dependencias: ** Python Standard library (argparse,pathlib,os,xml.etree.ElementTree,json)


## Orden de los Argumentos de Entrada
  ** -Primer Argumento: ** Nombre del Archivo de Imagen (Formato Png o Bmp)
  ** -Segundo Argumento: ** Grid Size en Pixeles
  ** -Tercer Argumento: ** Margen del Atlas en Pixeles
  ** -Cuarto Argumento: ** Separacion de los Sprites en Pixeles

## Uso
  Ejecute el Script Usando las Lineas de Comando, json_build.py para Formato Json y xml_build.py para Formato Xml
  
### Modos de Ejecucion:

** Comando con Input y Output: **
   python json_build.py image.png 32 2 2 -o Test.json 
   python xml_build.py image.png 32 2 2 -o Test.xml
  
** Comando Sin Output (Usa el mismo nombre de la Imagen con json o xml extension) **
    python json_build.py image.png 32 2 2 
    python xml_build.py image.png 32 2 2 
  
** Mode Interactivo(Los Argumentos son Solicitados por el Comando de Python Input()) **
   python json_build.py -i
   python xml_build.py -i

## Muestras:
  Muestra de Json Output:XML_Output_Sample.json
  Muestra de Xml Output: JSON_Output_Sample.xml
## Notas:
  -Automaticamente Agrega .xml o .json extension si esta es Omitida
  -Solot Construye la Metadata no Empaqueta Imagenes
  -Una Imagen es Requerida para Obtener el Ancho y Alto del Atlas