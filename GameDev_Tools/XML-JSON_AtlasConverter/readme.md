                         English
-----------------------------------------------------------------------------------

# XML-JSON Atlas Converter
  
   Ligthweight Python Command Line Interface(CLI) Tool that Convert Sprite Atlas Image Metadata from XML File into clean
 structured JSON File for Pipelines of 2D GameEngines and Edition Tools using the Free Texture Packer Format
 
## Overview
  -Inputs: Xml Metadata File in Free Texture Packer Format (name Sprite, positions,Size, pivot,Trim Values,...)
  
  -Output: Structured Json With the Metadata (already to Load in Game Engines or Editors)
  
  -Interface: Command-Line Interface (CLI) using argparse, has a Interactive Mode (-i) for Get The Input and Output Files with input() Command of Python
  
  -Dependences: Python Standard library only (argparse,pathlib,os,xml.etree.ElementTree,json)

## Usage

  Execute the Script Using the Bash Command Lines
  
### Run Modes:

- bash Command with Input and Output:
  
  python Converter.py Test.xml -o Test.json 
  
  
-bash Command without Output (Use Same Input Name as output with json extension) 
  
  python Converter.py Test.xml 
  
  
-Interactive Mode (the Args are Requested by Input() command of Python) 
  
  python Converter.py -i


## Examples:

  To See Examples of the Input and Output Structures , you can Inspect the Files: 
  
  examples/input_example.xml
  
  examples/output_example.json
  
## Notes:
  
  -Automatically Append .xml or .json extension if it is Omitted
  
  -Only Transform Metadata Format Not Pack the Images
  
  -Verify Inside Input Xml File the Correct Values of TextureAtlas Tag ( imagePath, with, height ) Before Convert the File 
 
 
                            Español
-----------------------------------------------------------------------------------

#                 XML-JSON Atlas Convertidor
  
  Ligera Herramienta de Linea de Comandos de Python que Convierte Sprite Atlas Metadata de Archivos XML en Arhivos JSON
 Estructurados para Pipelines de 2D GameEngines y Herramientas de Edicion, usando el Formato de Free Texture Packer
 
 ## Overview
  
  -Entradas: Archivo XML con la Metadata en el Formato de Free Texture Packer (nombre del sprite, posicion, pivote,tamaño, Valores de Recorte,...)
  
  -Salidas:  Archivo Json Estructurado con la Metadata(Listo para Cargar en Game Engines o Editores)
  
  -Interfaz: Interfaz de Line de Comandos usando argparse, tiene un modo Interactivo (-i) en el que se obtienen los datos de Entrada Y Salida con el comando input() de Python
  
  -Dependencias: Python Standard library (argparse,pathlib,xml.etree.ElementTree,json)

## Uso

  Ejecute el Script Usando las Lineas de Comando
  
## Modos de Ejecucion:

 -Comando con Input y Output: 
 
  python Converter.py Test.xml -o Test.json 
  
  
-Comando Sin Output (Usa el mismo nombre de la Entrada con json extension) 
  
  python Converter.py Test.xml 
  
- Modo Interactivo(Los Argumentos son Solicitados por el Comando de Python Input())
  
  python Converter.py -i


## Muestras:
  
  Para ver Ejemplos de las Estructuras de Entrada y Salida, puedes inspeccionar los Archivos: 
  
  examples/input_example.xml
  
  examples/output_example.json
  
## Notas:
  
  -Automaticamente Agrega .xml o .json extension si esta es Omitida
  
  -Solo Transforma el Formato de la Metadata no Empaqueta Imagenes
 
 -Verifica Dentro del Archivo de Entrada XML que sean correctos los valores de la Etiqueta TextureAtlas ( imagePath, with, height ) Antes de Convertir el Archivo
  