import json
import os
import math
import argparse
from pathlib import Path
import struct

PNG_Signature=b"\x89PNG\r\n\x1a\n"
BMP_Signature=b"BM"
modes={0:"GRAY",2:"RGB",3:"INDEXED",4:"GRAY_ALPHA",6:"RGBA"}
format_channels={2:("RGB",3),4:("GRAYA",2),6:("RGBA",4)}

#Build the Json Metada File
def Build_JSON(output,atlas_image,grid_size,margin,separation,row_arg,column_arg,base_name):
   width_atlas=0
   height_atlas=0
   depth_color=None
   header_Image=None
   format=None
   if(os.path.exists(atlas_image)==False):
      print("Image not Found")
      return
      
   #Read Data of Image   
   with open(atlas_image,"rb") as f:
      header_Image=f.read(26)
   
   if(header_Image[:8]==PNG_Signature and len(header_Image)>=26):
      #Png Image
      width,height,bit_depth,color_type=struct.unpack(">IIBB",header_Image[16:26])
      width_atlas=width
      height_atlas=height
      depth_color=bit_depth
      format=get_image_Format(depth_color,color_type)
   elif(header_Image[:2]==BMP_Signature and len(header_Image)>=26):
       #Bmp Image
       width,height=struct.unpack("<ii",header_Image[18:26])
       width_atlas=width
       height_atlas=height
       format="BMP"
   else:
      print("The Image Must be Bmp or Png")
      return

   #Calculate Columns and Rows
   row_count=int(math.floor(height_atlas/(grid_size+separation)))
   col_count=int(math.floor(width_atlas/(grid_size+separation)))
   atlas_basePath=os.path.basename(str(atlas_image))
   
   if(row_arg!=None):
      if(row_arg<=row_count):
          row_count=row_arg
   if(column_arg!=None):
      if(column_arg<=col_count):
          col_count=column_arg
          
   #Data of Json
   json_data={
          "frames":{},
          "meta":{
              "app":"JSON Metadata Builder",
              "version":"1.0",
              "image":atlas_basePath,
              "format":format,
              "size":{"w":width_atlas,"h":height_atlas},
              "scale":"1"
          
          }
   }
   
   #Build Sprites Data
   grid_str=str(grid_size)
   count_frames=0
   prefix_sprite="sprite"
   if(base_name!=None):
      prefix_sprite=base_name
   for i in range(0,row_count):
      for j in range(0, col_count):
        number_str=str(count_frames) if count_frames>=10 else "0"+str(count_frames)
       
        name=f"{prefix_sprite}_{number_str}.png"
        next_x=separation+((grid_size+separation)*j)
        next_y=separation+((grid_size+separation)*i)
        pivot_x=0.0
        pivot_y=0.0
        json_data["frames"][name]={
             "frame":{"x":next_x,"y":next_y,"w":grid_size,"h":grid_size},
             "rotated":False,
             "trimmed":False,
             "spriteSourceSize":{"x":0,"y":0,"w":grid_size,"h":grid_size},
             "sourceSize":{"w":grid_size,"h":grid_size},
             "pivot":{"x":pivot_x,"y":pivot_y}
             
        }
        count_frames+=1
   
   #write json   
   with open(output,"w",encoding="utf-8") as f:
         json.dump(json_data,f,indent=2)     
   print("Xml Build Succesfull \n")
   input("Exit?")

#get the Format of Image 
def get_image_Format(bit_depth,color_type):
    if(color_type==3):
        return f"INDEXED_{bit_depth}"
    elif(color_type==0 and bit_depth in(1,2,4,8,16)):
       return f"GRAY{bit_depth}"
    if(bit_depth!=8):
       return ""
    if(color_type in format_channels):
       entry=format_channels[color_type]
       prefix,count=entry
       return f"{prefix}{str(bit_depth)*count}"
    return ""
    
#Get the Input and Output Data
def get_InputOutput():
   parser=argparse.ArgumentParser(description="XML Metadata Atlas Sprite Builder")
   parser.add_argument("input",nargs="*",help="Image File , Grid Size , Sprites Separation and Margin Atlas")
   parser.add_argument("-i","--interactive",action="store_true",help="request args by console")
   parser.add_argument("-o","--output",default="",help="Output Xml FileName")
   parser.add_argument("--columns",type=int ,default=None,help="Columns to use for Build the Metada")
   parser.add_argument("--rows",type=int,default=None,help="Rows to use for Build the Metada")
   parser.add_argument("--prefix",type=str,default=None,help="Base Name for the Sprites")
   
   args=parser.parse_args()
   input_dat=args.input
   input_src=None
   grid_size=0
   margin=0
   separation=0
   column_count=args.columns
   row_count=args.rows
   prefix=args.prefix
   
   input_file=""
   output_file=args.output
   output_src=None
   
   if(not input_dat):
      if(args.interactive):
         input_file=input("Enter the Image File (ej atlas.png)\n").strip()
         if(not input_file):
               return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"Rows":None,"Columns":None,"prefix":None,"message":"Image Filename Invalid","success":False}
   
         input_src=Path(input_file) 
         output_file=input("Enter the Output FileName(ej atlas.xml),Leave in Blank for use Same Name as Image\n").strip()
         grid_size=input("Enter Grid Size in Pixels\n")
         margin=input("Enter Atlas Margin in Pixels\n")
         separation=input("Enter Sprites Separation in Pixels\n")
         row_count=input("Enter Number the Row to Use of Atlas,Leave in Blank for Calculate Value\n")
         column_count=input("Enter Number the Columns to Use of Atlas ,Leave in Blank for Calculate Value \n")
         prefix=input("Enter Base Name of Sprites, Leave in Blank for use Default Value \n")
         try:
             grid_size=int(grid_size)
             margin=int(margin)
             separation=int(separation)
         except:
             return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"Rows":None,"Columns":None,"prefix":None,"message":"Grid Size, Margin and Separation must be Numbers","success":False}
         if(row_count):
            row_count=int(row_count) if row_count.isdigit() else None
         else:
            row_count=None
         if(column_count):
            column_count=int(column_count) if column_count.isdigit() else None
         else:
            column_count=None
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
         return {"output":None,"image":None ,"grid_size":0,"margin":0,"separation":0,"Rows":None,"Columns":None,"prefix":None,"message":"Grid Size, Margin and Separation must be Numbers","success":False}
   
   if(prefix!=None):
      if(len(prefix)<=0):
         prefix=None
      
   if(input_src.suffix.lower()!=".png" and not input_src.exists()):
        input_src=Path(f"{input_file}.png") 
   if(not output_file):
       output_src=input_src.with_suffix(".json")    
   else:
       output_src=Path(output_file)  
       if(output_src.suffix.lower()!=".json"):
          output_src=Path(f"{output_file}.json") 
   return{"output":output_src,"image":input_src ,"grid_size":grid_size,"margin":margin,"separation":separation,"Rows":row_count,"Columns":column_count,"prefix":prefix,"message":"","success":True}
     
if __name__=="__main__":
   data=get_InputOutput()
   if(data["success"]==False):
       raise SystemExit(data["message"])
   Build_JSON(data["output"],data["image"],data["grid_size"],data["margin"],data["separation"],data["Rows"],data["Columns"],data["prefix"])