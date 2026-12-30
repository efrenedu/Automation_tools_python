                        English
-----------------------------------------------------------------------------------

# Metadata Modular Sprite Sheet Builder
  
   Ligthweight Python Command Line Interface(CLI) Tool that Build Metadata of  Modular Sprite Sheets in Xml or Json Format
   for Pipelines of 2D GameEngines and Edition Tools
 
## Overview
 
 -Inputs: the Image Filename (Png or Bmp) , grid Size, Margin of Atlas and Sprites Separation (in pixels) .Optionally Can Read Prefix Name of Sprite ,column count and row count

 - Output: Structured Json or Xml File With the Metadata
 
 - Interface: Command-Line Interface (CLI) using argparse, has a Interactive Mode (-i) for Get The Input and Output Data with the Python Command 'input()'

 -Dependences: Python Standard library only (argparse,pathlib,os,xml.etree.ElementTree,json)

## Input Args Order
   
   -First Arg: Image Filename (Png or Bmp Format)
  
   -Second Arg: Grid Size in Pixels
   
   -Third Arg: Margin of Atlas in Pixels
  
   -Four Arg:  Separation of Sprites in Pixels
   
## Optional Input Args
   
    -columns (--columns) : integer of Number of Columns of Atlas
	-rows (--rows) : Integer of Number of Rows of Atlas
	-Prefix (--prefix): Base Name for the Sprites Names

## Usage
  
  Execute the Script Using the Bash Command Lines, the json_build.py for json format and xml_build.py for xml format
  
## Run Modes:

 -bash Command with Input , output and Optional Args
   
   python json_build.py image.png 32 2 2 -o Test.json --columns 2 --rows 2 --prefix spriteBase
   
   python xml_build.py image.png 32 2 2 -o Test.xml --columns 2 --rows 2 --prefix spriteBase
 
 
 - bash Command with Input and Output:
   
   python json_build.py image.png 32 2 2 -o Test.json 
   
   python xml_build.py image.png 32 2 2 -o Test.xml
  
  
 - bash Command without Output (Use Same Image Name as output with json or xml extension) 
    
	python json_build.py image.png 32 2 2 
    
	python xml_build.py image.png 32 2 2 
  
  
 Interactive Mode (the Args are Requested by Input() command of Python) 
    
	python json_build.py -i
    
	python xml_build.py -i
	

## Output Examples:
  
  to See Examples of the Output Structure, you can Inspect the Files:
  
    examples/XML_Output_Sample.xml     (Xml Output)
  
    examples/JSON_Output_Sample.json   (Json Output)
  
## Notes:
  
  -Automatically Append .xml or .json extension if it is Omitted
  
  -Only Build Metadata using a Determinate Params Not Pack the Images
  
  -A Image is Requerid for Get the Width and Height of Atlas
 
 
                             Español
-----------------------------------------------------------------------------------

# Constructor de Metadata de Hojas de Sprites Modulares
  
  Herramienta Ligera de Linea de Comandos de Python que Construye Metadata de una Hoja de Sprites Modular en Archivos XML o JSON 
  para Pipelines de 2D GameEngines y Herramientas de Edicion
 
 ## Descripcion General
 
  -Entradas: Nombre de la Imagen (Formato Png o Bmp), tamaño de la grid, margen del atlas y separacion de Sprites en Pixeles. Opcionalmente puede Leer el Prefijo del nombre del Sprite,Numero de Columnas y Numero de Filas
  
  -Salidas: Archivo Json Estructurado o XML con la Metadata

  -Interfaz: Interfaz de Line de Comandos usando argparse, Tiene un Modo Interactivo (-i) para Obtener los Datos de Entrada y Salida con el comando de Python 'input()' 
  
  -Dependencias: Python Standard library (argparse,pathlib,os,xml.etree.ElementTree,json)


## Orden de los Argumentos de Entrada
   
   -Primer Argumento: Nombre del Archivo de Imagen (Formato Png o Bmp)
   
   -Segundo Argumento: Grid Size en Pixeles
   
   -Tercer Argumento: Margen del Atlas en Pixeles
   
   -Cuarto Argumento: Separacion de los Sprites en Pixeles

## Argumentos Opcionales

  -Prefijo (--prefix): Nombre Base para los Sprites
  
  -Columnas (--columns):  Numero de Columnas del Atlas
  
  -Filas (--Rows):  Numero de Filas del Atlas

## Uso
  
  Ejecute el Script Usando las Lineas de Comando, json_build.py para Formato Json y xml_build.py para Formato Xml
  
## Modos de Ejecucion:

 -Comando con Input , Output  y Argumentos Opcionales
   
   python json_build.py image.png 32 2 2 -o Test.json --columns 2 --rows 2 --prefix spriteBase
   
   python xml_build.py image.png 32 2 2 -o Test.xml --columns 2 --rows 2 --prefix spriteBase
  
 -Comando con Input y Output: 
 
   python json_build.py image.png 32 2 2 -o Test.json 
   
   python xml_build.py image.png 32 2 2 -o Test.xml
  
 -Comando Sin Output (Usa el mismo nombre de la Imagen con json o xml extension) 
    
	python json_build.py image.png 32 2 2 
    
	python xml_build.py image.png 32 2 2 
  
 -Modo Interactivo(Los Argumentos son Solicitados por el Comando de Python Input()) 
   
   python json_build.py -i
   
   python xml_build.py -i

## Ejemplos de Salida:
  
  Para ver Ejemplos de la Estructura de Salida, puedes inspeccionar los Archivos:
  
    examples/XML_Output_Sample.xml     (Salida en Xml)
  
    examples/JSON_Output_Sample.json   (Salida en Json)
  
  
## Notas:
  
  -Automaticamente Agrega .xml o .json extension si esta es Omitida
  
  -Solo Construye la Metadata usando determinados parametros no Empaqueta Imagenes
  
  -Una Imagen es Requerida para Obtener el Ancho y Alto del Atlas