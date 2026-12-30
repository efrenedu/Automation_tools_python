                         English
-----------------------------------------------------------------------------------

# Tkinter Python Code to Json Parser

   Ligthweight Python Command Line Interface(CLI) Tool that Parse Tkinter Python Code to Json Format using Regular Expressions. It was Requerid
in the Process of Code Clean of the Administrative System of the Repository 'Sae-Python':
https://github.com/efrenedu/Sae-Python.git
 
## Overview

 -Inputs: Filename to Parse , Offset of Lines to start read the File
 
 -Output:a List of Structured Json With the Data of Tkinter Widgets of Each Panel 

 -Interface:Command-Line Interface (CLI) using argparse , has a Interactive Mode (-i) for get Input and Output Data using the Python Command 'input()'
 
 -Dependences:Use Python Standard library (argparse,os,pathlib ,re,ast,json)

## Input Args Order

  -First Arg: the Python Script to Parse
  
  -Second Arg: the Offset Number of Lines to Start to Read the Code
  

## Usage

  Execute the Script Using the Bash Command Lines
  
  
### Run Modes:

- bash Command with Input and Output: 

    python parser.py fileParse.py 200 -o FolderPath
  
- bash Command without Output (Use the Default Filename) 

    python parser.py fileParse.py 200
  
- Interactive Mode (Request the Input and Output Data using Python Commands)

     python parser.py
   

## Input and Output Example:

  To See a Example of the Input and Output Structure , you can Inspect the Files: 
  
      example/output_example.json   (Output)
	  
	  example/TkinterCode.py         (Input)
 
## Notes:

  -Automatically Append .py extension to the Input if it is Omitted on Output File
 
  -Convert Color format from Tkinter to CustomTkinter if it widget is Compatible with the Library
 
                         Español
-----------------------------------------------------------------------------------

# Conversor de Codigo de Python DE Tkinter a  Json 
  
  Herramienta Ligera de Linea de Comandos de Python que Convierte el Codigo de Python de Tkinter a formato Json, usando Expresiones Regulares.
  Esto fue Reqerido en el Proces de Limpieza de Codigo del Sistema Administrativo del Repositorio 'Sae-Python' :
  https://github.com/efrenedu/Sae-Python.git
 
  
## Descripcion General

  -Entradas: Nombre del Archivo a Convertir y desplazamiento de Lineas para comenzar a Leer el Codigo
  
  -Salidas:una Lista de Archivos JSON con la data de los Widgets de cada Panel

  -Interfaz:Interfaz de Linea de Comandos (CLI) usando argparse  , tiene un modo Interactivo (-i) para obtener los datos de Entrada y Salida 
  usando el Comando de Python 'input()'

  -Dependencias: Python Standard library (argparse,os,pathlib,re,ast,json) 


## Orden de los Argumentos de Entrada

  -Primer Argumento: El Script de Python a Convertir
  
  -Segundo Argumento: el Numero de Lineas a Desplazar antes de comenzar a Leer
  
  
## Uso

  Ejecute el Script Usando las Lineas de Comando
  
  
### Modos de Ejecucion:

 -Comando con Input y Output:
 
    python parser.py fileParse.py 200 -o FolderPath
  
 -Comando Sin Output (Usa como Carpeta de Salida la Carpeta en la que se Ubica el Script del Convertidor) **
    
    python parser.py fileParse.py 200 
  
 -Comando sin Argumentos(Solicita con los Comandos de Python los Datos de Entrada y Salida) **
  
    python parser.py 
	

## Ejemplo de Salida:

   Para ver un Ejemplo de la Estructura de Entrada y Salida , puedes Inspeccionar los Archivos: 
  
      example/output_example.json   (Salida)
	  
	  example/TkinterCode.py         (Entrada)
  
## Notas:

  -Automaticamente Agrega .py extension al Archivo de Entrada si es Omitida en el Archivo de Salida
  
  -Convierte el formato del Color de tkinter  a CustomTkinter si este widget es compatible con la libreria
  
 