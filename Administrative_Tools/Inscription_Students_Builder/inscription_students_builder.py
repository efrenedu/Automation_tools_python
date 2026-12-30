import json
import random
import argparse
from pathlib import Path
import os

#Build the Indicated Number of Students in Json Format
def Generate_Students(count_students):

    #Default Data for the Random Values of Student Data
    names_female = ["Sara", "Elena", "Carmen", "Daniela", "Sofia"]
    names_male= ["Carlos", "Oscar", "Luis", "Jesus", "Miguel"]
    fullnames = ["Hernandez", "Aguilar", "Martinez", "Perez", "Rodriguez", "Gomez"]
    availables_sectors = ["El Limón","Caña de Azúcar","La Coromoto","Las Delicias","El Paseo"]
    muncipality_list = {"Caña de Azúcar":"Girardot","La Coromoto":"Girardot","Las Delicias":"Girardot", "El Paseo":"Mario Briceño Iragorry","El Limón":"Mario Briceño Iragorry"}
    sections_Availables = ["1-A", "1-B", "2-A", "2-B", "3-A","4-A","4-B","5-A","5-B"]
    available_jobs = ["Policía", "Docente", "Comerciante", "Enfermero/a", "Mecánico"]
    student_relation=["hijo","sobrino","nieto","bisnieto"]

   
    #Get the Available Data for the Random Values if Exist
    random_data_file="RandomData.json"
    if(os.path.exists(random_data_file)==True):
       #Load Available Random Data to Use for Build the Data
       with open(random_data_file,"r",encoding="utf-8")as file_json:
          data_json=json.loads(file_json.read())
          names_male=data_json["Names_Male_List"]
          names_female=data_json["Names_Female_List"]
          fullnames=data_json["FullNames_List"]
          available_jobs=data_json["Ocupations"]
          availables_sectors=data_json["Sectors"]
          muncipality_list=data_json["Municipality_List"]
    
    #Build the Students
    students_list = []    
    for i in range(0,count_students):
        is_female = random.choice([True, False])
        target_name = random.choice(names_female if is_female else names_male)
        second_name=random.choice(names_female if is_female else names_male)
      
        gender = "femenino" if is_female else "masculino"
        patern_fullname = random.choice(fullnames)
        matern_fullname = random.choice(fullnames)

        sector = random.choice(availables_sectors)
        municipality=""
        if(sector in muncipality_list):
           municipality = random.choice(muncipality_list[sector])
        house_number = f"casa {random.randint(10, 999)}"

        # Student Data
        Id_student=random.randint(28000000, 35000000)
        nacionality=random.choice(["V","E"])
        student = {
            "cedula": f"{nacionality}-{Id_student}",
            "ID_Student":Id_student,
            "nombre": target_name,
            "apellido": patern_fullname,
            "segundo_nombre": second_name,
            "segundo_apellido": matern_fullname,
            "salud": random.choice(["saludable","de reposo","desnutrido","con problemas"]),
            "estatus": "activo",
            "año_curso": str(random.randint(1, 5)),
            "sector": sector,
            "municipio": municipality,
            "casa": house_number,
            "expediente_src": "...",
            "expediente_foto": "...",
            "colegio": "U.E. Test",
            "genero": gender
        }
        
        female_representant =random.choice([True, False])
        
        representant_name = random.choice(names_female if female_representant else names_male)
        representant_second_name=random.choice(names_female if female_representant else names_male)
        relation=random.choice(student_relation)
        if(is_female):
           relation=relation[:len(relation)-1]+"a"
           
        # Representant Data
        nacionality_representant=random.choice(["V","E"])
        representant = {
            "cedula": f"{nacionality_representant}-{random.randint(10000000, 18000000)}",
            "nombre": representant_name,
            "apellido": patern_fullname if female_representant==False else matern_fullname,
            "segundo_nombre": representant_second_name,
            "segundo_apellido": random.choice(fullnames),
            "sector": sector,
            "municipio": municipality,
            "casa": house_number,
            "telefono": f"0424{random.randint(1000000, 9999999)}",
            "correo": f"{representant_name}{i+1}@gmail.com",
            "ocupación": random.choice(available_jobs),
            "parentesco": relation
        }

        
        # Inscription Data of Student
        inscription = {
            "estudiante": student,
            "representante": representant,
            "sección": random.choice(sections_Availables),
            "tipo_inscripcion": "nuevo ingreso",
            "materias_pendientes": {
                "cursa": "False",
                "materias_list": []
            },
            "repitiendo": {
                "repitiendo": "False",
                "areas": []
            }
        }
        students_list.append(inscription)

    return {"students_list": students_list}
    
    
#Get the Input and Output Data
def get_InputOutput(default_count=20,default_file="Example.json"):
   parser=argparse.ArgumentParser(description="Inscription Student Builder")
   parser.add_argument("input",nargs="*",help="Student Count")
   parser.add_argument("-o","--output", default="",help="Json Output File")
   
   args=parser.parse_args()
   input_count=args.input
   output_file=args.output
   if(not input_count):
      input_count=default_count
   output_src=None
   if(output_file==""):
      output_src=Path(default_file)
   else:
     output_src=Path(output_file)
     if(output_src.suffix.lower()!=".json"):
        output_src=Path(f"{output_src}.json")
   output_src.parent.mkdir(parents=True, exist_ok=True)  
   return{"Count":int(input_count) ,"output":output_src}
   
# Build The Number of Students Requested
if __name__=="__main__":
   data_send=get_InputOutput() 
   data = Generate_Students(data_send["Count"])
   with open(data_send["output"], "w", encoding="utf-8") as f:
       json.dump(data, f, ensure_ascii=False, indent=4)
   print("Students Data Build Succesfull")