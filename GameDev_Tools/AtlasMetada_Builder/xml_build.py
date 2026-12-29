import xml.etree.ElementTree as Et
import os
import math
import argparse
from pathlib import Path
import struct

PNG_SIG=b"\x89PNG\r\n\x1a\n"

#Build the Xml Metada File
def Build_XML(output,atlas_image,grid_size,margin,separation):
   width_atlas=0
   height_atlas=0
   header_Image=None
   if(os.path.exists(atlas_image)==False):
      print("Image not Found")
      return
      
   #Read Data of Image   
   with open(atlas_image,"rb") as f:
      header_Image=f.read(26)
   if(header_Image.startswith(PNG_SIG) and len(header_Image)>=26):
      #Png Image
      width,height,bit_depth,color_type=struct.unpack(">IIBB",header_Image[16:26])
      width_atlas=width
      height_atlas=height
   elif(header_Image.startswith(b"BM") and len(header_Image)>=26):
       #Bmp Image
       width,height=struct.unpack("<ii",header_Image[18:26])
       width_atlas=width
       height_atlas=height
   else:
      print("The Image Must be Bmp or Png")
      return

   #Calculate Columns and Rows
   row_count=int(math.floor(height_atlas/(grid_size+separation)))
   col_count=int(math.floor(width_atlas/(grid_size+separation)))
   atlas_basePath=os.path.basename(str(atlas_image))
   
   #Save Data to Write in Document
   fragments_atlas_tag=[]
   fragments_atlas_tag.append('<TextureAtlas imagePath="')
   fragments_atlas_tag.append(atlas_basePath)
   fragments_atlas_tag.append('" width="')
   fragments_atlas_tag.append(str(width_atlas))
   fragments_atlas_tag.append('" height="')
   fragments_atlas_tag.append(str(height_atlas))
   fragments_atlas_tag.append('">\n')
   lines=[]
   lines.append('<?xml version="1.0" encoding="UTF-8"?>\n')
   atlas_tag="".join(fragments_atlas_tag)
   lines.append(atlas_tag)
   grid_str=str(grid_size)
   sprite_count=0
   #Build the Sprites
   for i in range(0,row_count+1):
      for j in range(0, col_count+1):
        fragments=[]
        name_spr=f"sprite{sprite_count}.png"
        next_x=separation+((grid_size+separation)*j)
        next_y=separation+((grid_size+separation)*i)
        fragments.append(f'    <sprite n={name_spr} x="')
        fragments.append(str(next_x))
        fragments.append('" y="')
        fragments.append(str(next_y))
        fragments.append('" w="')
        fragments.append(grid_str)
        fragments.append('" h="')
        fragments.append(grid_str)
        fragments.append('" pX="0.0" pY="0.0" oX="0" oY="0" oW="')
        fragments.append(grid_str)
        fragments.append('" oH="')
        fragments.append(grid_str)
        fragments.append('"/>\n')
        str_tag="".join(fragments)
        lines.append(str_tag)
        sprite_count+=1
        
   #Write the Xml File With the Data   
   lines.append("</TextureAtlas>")
   with open(output,"w" , encoding="utf-8") as f:
     for i in range(0,len(lines)):
        f.write(lines[i])
    
   print("Xml Build Succesfull \n")
   input("Exit?")

#Get the Input and Output Data
def get_InputOutput():
   parser=argparse.ArgumentParser(description="XML Metadata Atlas Sprite Builder")
   parser.add_argument("input",nargs="*",help="Image File , Grid Size , Sprites Separation and Margin Atlas")
   parser.add_argument("-i","--interactive",action="store_true",help="request args by console")
   parser.add_argument("-o","--output",default="",help="Output Xml FileName")
   args=parser.parse_args()
   input_dat=args.input
   input_src=None
   grid_size=0
   margin=0
   separation=0
   input_file=""
   output_file=args.output
   output_src=None
   if(not input_dat):
      if(args.interactive):
         input_file=input("Enter the Image File (ej atlas.png)\n").strip()
         if(not input_file):
               return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"message":"Image Filename Invalid","success":False}
   
         input_src=Path(input_file) 
         output_file=input("Enter the Output FileName(ej atlas.xml)").strip()
         grid_size=input("Enter Grid Size in Pixels\n")
         margin=input("Enter Atlas Margin in Pixels\n")
         separation=input("Enter Sprites Separation in Pixels\n")
         try:
             grid_size=int(grid_size)
             margin=int(margin)
             separation=int(separation)
         except:
             return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"message":"Grid Size, Margin and Separation must be Numbers","success":False}
   
      else:
           parser.error("Enter Filename ,Grid Size, Margin and Separation or use (--interactive)")
          
   else:
      if(len(input_dat)<4):
            parser.error("Enter Filename ,Grid Size, Margin and Separation or use (--interactive)")
      input_file=input_dat[0]     
      input_src=Path(input_file)
      grid_size=input_dat[1]
      margin=input_dat[2]
      separation=input_dat[3]
      try:
         grid_size=int(grid_size)
         margin=int(margin)
         separation=int(separation)
      except:
         return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"message":"Grid Size, Margin and Separation must be Numbers","success":False}
   
   if(input_src.suffix.lower()!=".png" and not input_src.exists()):
        input_src=Path(f"{input_file}.png") 
   if(not output_file):
       output_src=input_src.with_suffix(".xml")    
   else:
       output_src=Path(output_file)  
       if(output_src.suffix.lower()!=".xml"):
          output_src=Path(f"{output_file}.xml") 
   return{"output":output_src,"image":input_src ,"grid_size":grid_size,"margin":margin,"separation":separation,"message":"","success":True}
     
if __name__=="__main__":
   data=get_InputOutput()
   if(data["success"]==False):
       raise SystemExit(data["message"])
   Build_XML(data["output"],data["image"],data["grid_size"],data["margin"],data["separation"])