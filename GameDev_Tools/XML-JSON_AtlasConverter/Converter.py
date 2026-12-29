import xml.etree.ElementTree as Et
import json
import os
import argparse
from pathlib import Path

#Convert Xml SpriteSheet MetaData to Json Metadata (Free Texture Packer Format)
def convert_xmlToJson(input_file,output_file):
   atlas_image=""
   width_atlas=0
   height_atlas=0
   width=0
   height=0
   pivot_x=0.0
   pivot_y=0.0
   trimX=0
   trimY=0
   
   try:
   
      #Build the Json Data from Xml Data
      tree=Et.parse(input_file)
      root=tree.getroot()
      atlas_image=root.get("imagePath")
      width_atlas=int(root.get("width"))
      height_atlas=int(root.get("height"))

      json_data={
          "frames":{},
          "meta":{
              "app":"Xml-JSON Atlas Converter",
              "version":"1.0",
              "image":atlas_image,
              "size":{"w":width_atlas,"h":height_atlas},
              "scale":"1"
          
          }
      }
      
      #Get the Data of Each Sprite Tag and Save it on json data
      for sprite in root.findall('.//sprite'):
          name=sprite.get("n")
          x=int(sprite.get("x"))
          y=int(sprite.get("y"))
          pivot_x=float(sprite.get("pX"))
          pivot_y=float (sprite.get("pY"))
          trimX=int(sprite.get("oX"))
          trimY=int(sprite.get("oY"))
          original_W=int(sprite.get("oW"))
          original_H=int(sprite.get("oH"))
          width=int(sprite.get("w"))
          height=int(sprite.get("h"))
          trimmed=False
          if(width<original_W or height<original_H):
              trimmed=True
          json_data["frames"][name]={
             "frame":{"x":x,"y":y,"w":width,"h":height},
             "rotated":False,
             "trimmed":trimmed,
             "spriteSourceSize":{"x":trimX,"y":trimY,"w":width,"h":height},
             "sourceSize":{"w":original_W,"h":original_H},
             "pivot":{"x":pivot_x,"y":pivot_y}
             
          }
          
      #Write Json
      with open(output_file,"w",encoding="utf-8") as f:
         json.dump(json_data,f,indent=2)
      print("Convertion Success\n")
      input("Exit?")
   except FileNotFoundError:
      print(f"Input File :{input_file} Not Found")
   except Exception as e:
      print(f"Exceptio on the Conversion Process : {e}")
 
 #Get the Input and Output Files
def get_InputOutput():
   parser=argparse.ArgumentParser(description="Converter Atlas Metadata  from Xml to Json")
   parser.add_argument("input",nargs="?",help="Xml Input File")
   parser.add_argument("-o","--output", default="",help="Json Output File")
   parser.add_argument("-i","--interactive",action="store_true",help="Request Args by Console")
   
   args=parser.parse_args()
   input_file=args.input
   output_file=args.output
   if(not input_file):
      if(args.interactive):
         input_file=input("Enter the Input File (ej Filename.xml)\n").strip()
         if(not input_file):
            return {"input":"" ,"output":"","message":"Input File Invalid","Succes":False}
         output_file=input("Enter the Output File (ej Filename.json) , Leave in Blank for use Same Name as Input File\n")
      else:
        parser.error("Enter Filename or use (--interactive)")
        
   input_src=Path(input_file)
   if(input_src.suffix.lower()!=".xml" and not input_src.exists()):
      input_src=Path(f"{input_file}.xml") 
   
   output_src=None
   if(not output_file):
      output_src=input_src.with_suffix(".json")
   else:
     output_src=Path(output_file)
     if(output_src.suffix.lower()!=".json"):
        output_src=Path(f"{output_src}.json")
   output_src.parent.mkdir(parents=True, exist_ok=True)  
   return{"input":input_src ,"output":output_src,"message":"","Succes":True}
   
if __name__=="__main__":
   data_send=get_InputOutput()
   if(data_send["Succes"]==False):
      raise SystemExit( data_send["message"]) 
   convert_xmlToJson(data_send["input"],data_send["output"])