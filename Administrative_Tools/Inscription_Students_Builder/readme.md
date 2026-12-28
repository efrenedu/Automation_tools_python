                       ##      English
-----------------------------------------------------------------------------------

#                 Inscription Students Builder 

   Ligthweight Python Command Line Interface(CLI) Tool that Build Student Data in Json Format for
the Inscription Process of the Administrative System of the Repository Sae-Python 

 
 ##Overview
**Inputs:** the Number of Students to Build
**Output:** Structured Json With the Student Data: Student Data,Representant Data, Section, Inscription Type,...
**Interface:** Command-Line Interface (CLI) using argparse, set a Default Student Number if it is not indicate 
**Dependences:** Use Python Standard library (argparse,pathlib ,random,json) and a Json File for Get the Available Data for Build the Students

##Usage
  Execute the Script Using the Bash Command Lines
  
###Run Modes:

**bash Command with Input and Output:**
  python inscription_students_builder.py 5 -o Test.json 
  
**bash Command without Output (Use the Default Filename)
  python inscription_students_builder.py 5
  
**bash Command with No Args (Use Default Filename y Default Student Count)
  python inscription_students_builder.py 

##Samples:
  Sample Output:Example.json
 
##Notes:
  -Automatically Append .json extension if it is Omitted on Output File
  -The Students Data are setted Selecting Random Values from a Custom Data,
   you can Change the Values editing the RandomData.json file
  
  
 
                         ##      Español
-----------------------------------------------------------------------------------

#                 XML-JSON Atlas Convertidor
  
  Ligera Herramienta de Linea de Comandos de Python que Genera Data de Estudiantes en Json Formato para el 
  Proceso de Inscripcion del Sistema Administrativo del Repositorio Sae-Python
  
 ##Overview
**Entradas:** Numero de Estudiantes a Construir
**Salidas:** Archivo Json Estructurado con los Datos del Estudiante, Representante,Seccion, tipo de Inscripcion,..
**Interfaz:** Interfaz de Line de Comandos usando argparse
**Dependencias:** Python Standard library (argparse,pathlib,random,json) y un Archvio Json para Obtener la Data Disponible para Generar los Estudiantes

##Uso
  Ejecute el Script Usando las Lineas de Comando
  
###Modos de Ejecucion:

**Comando con Input y Output:**
  python inscription_students_builder.py 5 -o Test.json 
  
**Comando Sin Output (Usa como Output el Nombre de Archivo por Defecto)
  python inscription_students_builder.py 5
  
**Comando sin Argumentos(Numero de Estudiantes y Nombre de Archivo del Ouptut por defecto)
  python inscription_students_builder.py 

##Muestras:
  Muestra de Output: Example.json
##Notas:
  -Automaticamente Agrega .json extension si es Omitida en el Archivo de Salida
  -La data de los Estudiantes es Establecida Seleccionando Valores Aleatorios a partir de una Data Personalizada,
   Se puede Cambiar los Valores editando el Archivo RandomData.json 
  