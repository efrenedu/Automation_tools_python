import json
import random
import sys


def Generate_Students(count=5):
    names_female = ["Sara", "Elena", "Carmen", "Daniela", "Sofia"]
    names_male= ["Carlos", "Oscar", "Luis", "Jesus", "Miguel"]
    fullnames = ["Hernandez", "Aguilar", "Martinez", "Perez", "Rodriguez", "Gomez"]
    availables_sectors = ["El Limón","Caña de Azúcar","La Coromoto","Las Delicias","El Paseo"]
    muncipality_list = {"Caña de Azúcar":"Girardot","La Coromoto":"Girardot","Las Delicias":"Girardot", "El Paseo":"Mario Briceño Iragorry","El Limón":"Mario Briceño Iragorry"}
    sections_Availables = ["1-A", "1-B", "2-A", "2-B", "3-A","4-A","4-B","5-A","5-B"]
    available_jobs = ["Policía", "Docente", "Comerciante", "Enfermero/a", "Mecánico"]

    students_list = []

    for i in range(count):
        is_female = random.choice([True, False])
        target_name = random.choice(names_female if is_female else names_male)
        second_name=random.choice(names_female if is_female else names_male)
      
        gender = "femenino" if is_female else "masculino"
        patern_fullname = random.choice(fullnames)
        matern_fullname = random.choice(fullnames)

        sector = random.choice(availables_sectors)
        municipality = random.choice(muncipality_list[sector])
        house_number = f"casa {random.randint(10, 999)}"

        # Estudiante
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
       
        # Representante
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
            "parentesco": "hija" if is_female else "hijo"
        }

        
        # Estructura completa de la inscripción
        inscription = {
            "estudiante": student,
            "representante": representant,
            "sección": random.choice(sections_Availables),
            "tipo_inscripcion": random.choice(["nuevo ingreso", "regular"]),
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

# Generate Three registers of Students for Test
if __name__=="__main__":
   number_students=1
   output="Test_File.json"
   if(len(sys.argv)>=3):
      number_students=int(sys.argv[1])
      output=sys.argv[2]
   if( not ".json" in output):
      output=output+".json"
   
   data = Generate_Students(number_students)
   with open(output, "w", encoding="utf-8") as f:
       json.dump(data, f, ensure_ascii=False, indent=4)
   print("¡Archivo 'inscripciones_prueba.json' generado con éxito!")