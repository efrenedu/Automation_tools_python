                         English
-----------------------------------------------------------------------------------

# Builder of Students for Inscription QA Automatitation

   Ligthweight Python Command Line Interface(CLI) Tool that Build Students Data in Json Format for
the QA Automatitation of Inscription Process of the Administrative System Repository 'Sae-Python' :
https://github.com/efrenedu/Sae-Python.git
  

 
## Overview

 -Inputs:  the Number of Students to Build ( use a default value if it is not indicated)
 
 -Output:Structured Json With the Student Data: Student Data,Representant Data, Section, Inscription Type,...

 -Interface:Command-Line Interface (CLI) using argparse for get Input and Output Data
 
 -Dependences:Use Python Standard library (argparse,os,pathlib ,random,json) and a Json File to Get the Available Data for Build the Students

## Usage

  Execute the Script Using the Bash Command Lines
  
### Run Modes:

- bash Command with Input and Output: 

    python inscription_students_builder.py 25 -o Test.json
	
  
- bash Command without Output (Use the Default Filename) 

    python inscription_students_builder.py 25
	
  
- bash Command with No Args (Use Default Filename y Default Student Count)

   python inscription_students_builder.py 
   

## Output Example:

  To See  a Example of the Output Structure , you can Inspect the Json File Stored in : example/Example.json
 
## Notes:

  -Automatically Append .json extension if it is Omitted on Output File
  
  -if Run with No Args, use the Default Values for Input and Output 
  
  -The Students Data are setted Selecting Random Values from a Custom Data,
   you can Change the Values editing the RandomData.json file
  
  
 
                         Español
-----------------------------------------------------------------------------------

# XML-JSON Atlas Convertidor
  
  Herramienta Ligera de Linea de Comandos de Python que Genera Data de Estudiantes en Json Formato para el 
  Proceso de Inscripcion del Sistema Administrativo del Repositorio 'Sae-Python' :
  https://github.com/efrenedu/Sae-Python.git
 
  
## Descripcion General

  -Entradas: Numero de Estudiantes a Construir (usa un numero por defecto si este no es indicado)
  
  -Salidas:Archivo Json Estructurado con los Datos del Estudiante, Representante,Seccion, tipo de Inscripcion,..

  -Interfaz:Interfaz de Linea de Comandos (CLI) usando argparse  para Obtener los datos de Entrada y Salida

  -Dependencias: Python Standard library (argparse,os,pathlib,random,json) y un Archvio Json para Obtener la Data Disponible para Generar los Estudiantes

## Uso

  Ejecute el Script Usando las Lineas de Comando
  
### Modos de Ejecucion:

 -Comando con Input y Output:
 
    python inscription_students_builder.py 25 -o Test.json 
  
 -Comando Sin Output (Usa como Output el Nombre de Archivo por Defecto) 
  
    python inscription_students_builder.py 25
  
 -Comando sin Argumentos(Numero de Estudiantes y Nombre de Archivo del Ouptut por defecto) 
  
    python inscription_students_builder.py 
	

## Ejemplo de Salida:

   Para Ver un Ejemplo de la Estructura de Salida , puedes Inspeccionar el Archivo Json Guardado en : example/Example.json
 
  
## Notas:

  -Automaticamente Agrega .json extension en el Archivo de Salida si es Omitido 
  
  -Si se Ejecuta sin Argumentos se utiliza los Valores por defecto de Entrada y Salida
  
  -La data de los Estudiantes es Establecida Seleccionando Valores Aleatorios a partir de una Data Personalizada,
   Se puede Cambiar los Valores editando el Archivo RandomData.json 
  