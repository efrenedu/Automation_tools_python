import re
import ast
import json
import argparse
from pathlib import Path
import os

Alias_list={}

#Convert the Data 
def Convert_Data(filename,offset_lines,output_folder):
   
   lineas=[]
   if(os.path.exists(filename)==False):
      print(f"File {filename} not found")
      return
      
   #Get the Data of Python  Script Dirty Code
   with open(filename,"r",encoding="utf-8") as f:
     lineas=f.readlines()
   count_widgets=[]
   count_panels=0
   data_files=[]
   ln_number=0
   
   for ln in lineas:
      ln_number+=1
      if(ln_number<offset_lines):
         continue
      ln=ln.strip()
      if("def init_" in ln):
         #get the Function Name as Panel Id and Args of Function Panel
         count_panels+=1
         match_name=re.search(r"def init_(\w+)",ln)
         type_def=match_name.group(1) if match_name else ""
         count_widgets.append(0)
         data_files.append({"Pantalla_Name":type_def,"Widgets":[] })
         Alias_list.clear()
      else:
         if(ln.startswith("#")):
            #Ignore Comments of Code
            continue
           
         if("sub_panel" in ln):
            #Tratament for Intern Frames Widgets 
            ln_split=ln.split("=")
            alias=""
            if(len(ln_split)>1):
              alias=ln_split[0].strip()
            if(count_panels<=0):
               continue            
            count_widgets[count_panels-1]+=1
            match_args=re.search(r"\((.*)\)",ln)
            raw_args=match_args.group(1) if match_args else ""
            raw_args.strip()
            args=raw_args.split(",")
            extra_args=[]
            master="None"
            if(args[4].startswith("self")==False):
              master=args[4]
           
            extra_args=args[5:]
            pos_data={
              "column":int(args[0]),
              "columnspan":"None",
              "column_weight": 1,
              "row":int(args[1]),
              "row_weight": 1,
              "padx":int(args[2]),
              "pady":int(args[3]),
              "porcent_parent": {
                 "Width": 0.8,
                 "Height": 0.8
              },
              "propagate": "True",
              "sticky":"ew"
            }
            widget={"Type":"CTkFrame","Propiedades":{},"Posicion":{}} 
            widget["Posicion"]=pos_data
            widget["Propiedades"]=get_extraArgs(extra_args,"frame")
            if(master!="None"):
               master=get_id_fromAlias(master)
            widget["Propiedades"]["Master"]=master
            Alias_list[alias]=widget["Propiedades"]["Id"]
            data_files[count_panels-1]["Widgets"].append(widget)
  
         elif("vent.add_" in ln):
           #Tratament for General Widgets of Panel
           if(count_panels<=0):
              continue
           count_widgets[count_panels-1]+=1  
           match_type=re.search(r"self.vent\.add_(\w+)",ln)
           short_type=match_type.group(1) if match_type else "Componente"
           type_ctk=f"CTk{short_type.capitalize()}"
           match_args=re.search(r"\((.*)\)",ln)
           raw_args=match_args.group(1) if match_args else ""
           raw_args.strip()
           args=raw_args.split(",")
           extra_args=args[4:]
           pos_data={
              "column":int(args[0]),
              "row":int(args[1]),           
              "padx":int(args[2]),
              "pady":int(args[3]),
              "sticky":"ew"
           }
           if(type_ctk=="CTkLabel"):
              pos_data["columnspan"]="None"
              
              
           widget={"Type":type_ctk,"Propiedades":{},"Posicion":{}} 
           widget["Posicion"]=pos_data           
           widget["Propiedades"]=get_extraArgs(extra_args,short_type)
           widget["Propiedades"]["Panel_Id"]=data_files[count_panels-1]["Pantalla_Name"]
           master=widget["Propiedades"]["Master"]
           if(master!="None"):
               master=get_id_fromAlias(master)
           widget["Propiedades"]["Master"]=master    
           data_files[count_panels-1]["Widgets"].append(widget)
  
   #Generate a Json with Clean Data of Each Function of Script Related to a Panel Data
   for element in data_files:
      pnl_name=element["Pantalla_Name"]
      filename=f"{pnl_name}.json"
      path=filename
      if(os.path.exists(output_folder)==True and ("." in output_folder)==False):
         path=os.path.join(output_folder,filename)
      with open(path,"w",encoding="utf-8") as json_f:
         json.dump(element,json_f,indent=2,ensure_ascii=False)
   
   input("Exit?")
   
#Return Id of Parent Component if it Exist
def get_id_fromAlias(id):
   res=id
   for key in Alias_list:
      if(key==id):
         res=Alias_list[key]
         break               
   return res
   
   
#Convert the Extra Arg Content Values of CallBacks for Build Widgets in Clean Structured Json Format  
def get_extraArgs(args,type_id):
    res={"Master":"None","Panel_Id":""}
    combobox_data=[]
    table_data_Items=[]
    table_data_ColumnsIndexs=[]
    extra_args=[]
    alias_frames=[]
    offset=0
    args_str=",".join(args)
    
    if(type_id=="comboBox"):
       #Tratament for Combobix Component with a List of Items In Args
       if "[" in args[0] :
          
          match=re.search(r"\[(.*?)\]",args_str)
          if(match):
             contenido=match.group(1)
             format_str=contenido.replace("''","'")
             if(format_str.endswith(",")==False):
                format_str=f"{format_str},"
             combobox_data=ast.literal_eval(format_str)
       else:
          temp_val=args[0]
          combobox_data=[f"var_{temp_val}"]
       offset=len(combobox_data)
    elif(type_id=="table"):
       #tratament for Table Components with Two List in Args (Items and Indexs of Columns)
       if "[" in args[0] :
          
          match=re.search(r"\[(.*?)\]'?\s*,\s*'?\[(.*?)\]",args_str)
          if(match):
             content_items=match.group(1)
             content_indexs=match.group(2)
             format_content_items=content_items.replace("''","'")
             if(format_content_items.endswith(",")==False):
                format_content_items=f"{format_content_items},"
             format_content_indexs=content_indexs.replace("''","'")
             if(format_content_indexs.endswith(",")==False):
                format_content_indexs=f"{format_content_indexs},"
             table_data_Items=ast.literal_eval(format_content_items)
             table_data_ColumnsIndexs=ast.literal_eval(format_content_indexs)
             
       else:
          temp_val=args[0]
          table_data_Items=[f"var_{temp_val}"]
          table_data_ColumnsIndexs=["#0"]
       offset=len(table_data_Items)+len(table_data_ColumnsIndexs)
    elif (type_id=="ListBox"):
       #ignore First Argument in ListBox    
       offset=1
    
    #get each arg separated by ',' character as a clean List of Values
    clear_args_str=re.sub(r"'?\s*\[|\]\s*'?","",args_str)   
    temp_extra_args=clear_args_str.split(",")
    for i in range(offset,len(temp_extra_args)):
       val=temp_extra_args[i].strip()
       if(i==(len(combobox_data)) and type_id=="comboBox" and val==""):
           #Security Verification for Prevent Error On Combobox Arg Near to the Items List 
          continue
       val=val.replace('"',"")
       val=val.replace("'","")
       extra_args.append(val)
      
    #Save the Extra Arg on the Format Requerid for the Widget , ignore Irrelevants Args    
    if(type_id=="label"):
      res={
        "Text":extra_args[0],
        "Text_Color":[extra_args[2],extra_args[2]],
        "Fg_Color":"transparent",
        "Id":extra_args[5],
        "Ev":extra_args[6],
        "Panel_Id":"",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[3],"Size":extra_args[4],"Style":"normal"}
      
      }   
      #Optional Args
      if(len(extra_args)>=9):
         sub_list=extra_args[8:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
            elif(i==4):
               res["Font"]["Style"]=sub_list[i]           
    
    elif(type_id=="comboBox"):
        val_data=",".join(combobox_data)
        res={
           "Data":val_data,
           "Fg_Color":["white","white"],
           "Text_Color":["black","black"],
           "Hover_Color":["white","white"],
           "Corner_Radious":"8",
           "Id":extra_args[2],
           "Ev":extra_args[3],
           "Panel_Id":"",
           "Master":"None",
           "Initial_state":"True",
           "Intern_Position":{"Column":0,"Row":0},
           "Font":{"Name":extra_args[0],"Size":extra_args[1],"Style":"normal"},
           "Force_Width":"",
           "Text_Item":["black","black"],
           "Fg_Item":["white","white"],
           "Button_Color":["white","white"],
           "Button__Hover_Color":["white","white"],
           "Disabled_Color":["gray","gray"],
           "Disabled_TextColor":["gray","gray"],
           "Disabled_ButtonColor": ["gray","gray"]
        }
        if(len(extra_args)>=6):
         sub_list=extra_args[5:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
            elif(i==4):
               res["Force_Width"]=sub_list[i]           
    
    elif(type_id=="ListBox"):
        val_data=",".join(combobox_data)
        res={
           "Data":"",
           "Text_Color":extra_args[3],
           "Fg_Color":extra_args[2],
           "Selected_Color":extra_args[2],
           "Selected_Text_Color":extra_args[3],
           "Disabled_Color":"gray",
           "ScrollBar_Hover_Color":[extra_args[2],extra_args[2]],
           "ScrollBar_Color":[extra_args[2],extra_args[2]],
           "Heigth":extra_args[4],
           "Id":extra_args[5],
           "Ev":extra_args[6],
           "Panel_Id":"",
           "Master":"None",
           "Initial_state":"True",
           "Intern_Position":{"Column":0,"Row":0},
           "Font":{"Name":extra_args[0],"Size":extra_args[1],"Style":"normal"},
           "Force_Width":"",
        }
        if(len(extra_args)>=9):
         sub_list=extra_args[8:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    
    elif(type_id=="text_field" ):
       res={
        "Text_Color":[extra_args[1],extra_args[1]],
        "Text_Focus":[extra_args[1],extra_args[1]],
        "Fg_Color":[extra_args[0],extra_args[0]],
        "Fg_Focus":[extra_args[0],extra_args[0]],
        "Disabled_Color":["gray","gray"],
        "Disabled_TextColor":["gray","gray"],
        "Placeholder_Text_Color":["gray","gray"],
        "Id":extra_args[5],
        "Ev":extra_args[4],
        "Panel_Id":"",
        "Corner_Radious":"8",
        "Master":"None",
        "Placeholder_Text":"",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[2],"Size":extra_args[3],"Style":"normal"},
      
       }   
       if(len(extra_args)>=8):
         sub_list=extra_args[7:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])  
    elif(type_id=="pass_field"):
      
      res={
        
        "Text_Color":[extra_args[1],extra_args[1]],
        "Text_Focus":[extra_args[1],extra_args[1]],
        "Fg_Color":[extra_args[0],extra_args[0]],
        "Fg_Focus":[extra_args[0],extra_args[0]],
        "Placeholder_Text_Color":["gray","gray"],
        "Disabled_Color":["gray","gray"],
        "Disabled_TextColor":["gray","gray"],
        "Id":extra_args[4],
        "Panel_Id":"",
        "Corner_Radious":"8",
        "Master":"None",
        "Placeholder_Text":"",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[2],"Size":extra_args[3],"Style":"normal"},
      
      }   
      if(len(extra_args)>=7):
         sub_list=extra_args[6:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    elif(type_id=="button"):
      res={
        "Text":extra_args[0],
        "Image_Sources":"",
        "dimension_images":"",
        "Colors":{
           "Fg":[extra_args[3],extra_args[3]],
           "Text":[extra_args[4],extra_args[4]],
           "Hover":[extra_args[5],extra_args[5]],
           "Text_Hover":[extra_args[6],extra_args[6]],
           "Border":[extra_args[3],extra_args[3]]           
        },
        "Id":extra_args[11],
        "Ev":extra_args[12],
        "Panel_Id":"",
        "Corner_Radious":"8",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[10],"Size":extra_args[9],"Style":"normal"},
      
      }   
      if(len(extra_args)>=15):
         sub_list=extra_args[14:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    if(type_id=="radioButton"):
      cant_btns=int(extra_args[1])
      res={
        "Direction":extra_args[0],
        "Button_Count":extra_args[1],
        "Buttons_Texts":[],
        "Text_Color":[extra_args[2+cant_btns],extra_args[2+cant_btns]],
        "Fg_Color":["white","white"],
        "Border_Color":[extra_args[2+cant_btns],extra_args[2+cant_btns]],
        "Hover_Color":["white","white"],
        "Disabled_Color":["gray","gray"],
        "Disabled_TextColor":["gray","gray"],
        "Id":extra_args[5+cant_btns],
        "Ev":extra_args[6+cant_btns],
        "Panel_Id":"",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[4+cant_btns],"Size":extra_args[3+cant_btns],"Style":"normal"},
      
      }
      for i in range(2,2+cant_btns):
          res["Buttons_Texts"].append(extra_args[i])
          
      if(len(extra_args)>=9+cant_btns):
         sub_list=extra_args[(8+cant_btns):]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    if(type_id=="checkButton"):
      res={
        "Text":extra_args[0],
        "Text_Color":[extra_args[1],extra_args[1]],
        "Fg_Color":["white","white"],
        "Border_Color":[extra_args[1],extra_args[1]],
        "Hover_Color":["white","white"],
        "Check Mark_Color":["red","red"],
        "Id":extra_args[4],
        "Ev":extra_args[5],
        "Panel_Id":"",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Font":{"Name":extra_args[3],"Size":extra_args[2],"Style":"normal"},
      
      }
       
      if(len(extra_args)>=8):
         sub_list=extra_args[7:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    if(type_id=="image"):
      res={
        "Source":extra_args[0],
        "Width":extra_args[1],
        "Heigth":extra_args[2],
        "Interactuable":extra_args[3],
        "Fg_Color":"transparent",
        "Id":extra_args[4],
        "Ev":extra_args[5],
        "Panel_Id":"",
        "Corner_Radious":"0",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
       
      }
       
      if(len(extra_args)>=8):
         sub_list=extra_args[7:]
         for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=int(sub_list[i])
            elif(i==3):
               res["Intern_Position"]["Row"]=int(sub_list[i])
    if(type_id=="frame"):
      res={
        "Color":[extra_args[0],extra_args[0]],
        "Id":extra_args[1],
        "Ev":"None",
        "Corner_Radious":"12",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
        "Master":"None",
        "Initial_state":"True",
        "Scroll":"False",
        "Border_Color":[extra_args[0],extra_args[0]],
        "ScrollBar_Color":[extra_args[0],extra_args[0]],
        "ScrollBar_Hover_Color":[extra_args[0],extra_args[0]],
        
      }
      if(len(extra_args)>=4):
         res["Initial_state"]=extra_args[3]
    if(type_id=="table"):
      val_data_items=",".join(table_data_Items)
      val_data_columns=",".join(table_data_ColumnsIndexs)
       
      res={
        "data":val_data_items,
        "data_Ids":val_data_columns,
        "Width_Column":extra_args[0],
        "Heigth_Table":extra_args[1],
        "Colors":{
           "Bg":extra_args[2],
           "Fg":extra_args[3],
           "Bg_Select":extra_args[4],
           "Fg_Select":extra_args[5],
           "ScrollBar":[extra_args[2],extra_args[2]],
           "ScrollBar_Hover":[extra_args[2],extra_args[2]]
        },
        "Id":extra_args[6],
        "Ev":extra_args[7],
        "Panel_Id":"",
        "Master":"None",
        "Initial_state":"True",
        "Intern_Position":{"Column":0,"Row":0},
      }
      if(len(extra_args)>=10):
        sub_list=extra_args[9:]
        for i in range(0,len(sub_list)):
            if(i==0):
              res["Initial_state"]=sub_list[i]
            elif(i==1):
              res["Master"]=sub_list[i]
            elif(i==2):
               res["Intern_Position"]["Column"]=sub_list[i]
            elif(i==3):
               res["Intern_Position"]["Row"]=sub_list[i]
        
    return res    
    
#Get the Input and Output Data
def get_InputOutput():
   parser=argparse.ArgumentParser(description="Converter python Code to Json Organizated Data")
   parser.add_argument("input",nargs="*",help="Input Filename and Lines Offset")
   parser.add_argument("-i","--interactive",action="store_true",help="request args by console")
   parser.add_argument("-o","--output",default="",help="folder to store the result")
   args=parser.parse_args()
   input_dat=args.input
   input_src=None
   offset_lines=0
   input_file=""
   folder_src=args.output
   if(not input_dat):
      if(args.interactive):
         input_file=input("Enter the Input File (ej Filename.py)\n").strip()
         if(not input_file):
              return {"output":None,"file":"","offset":0,"message":"Filename Invalid","success":False}
         input_src=Path(input_file) 
         folder_src=input("Folder to Save the Result,Leave in Blank for use the Script Converter folder as result folder")
         lines=input("Lines Offset of Script\n")
         if(not lines):
              return {"output":None,"file":"","offset":0,"message":"Offset Invalid","success":False}
         try:
             offset_lines=int(lines)
         except:
            return {"output":None,"file":"","offset":0,"message":"Offset Invalid","success":False}
        
      else:
          parser.error("Indicate Filename and Lines offset or  use (--interactive)")
          
   else:
      if(len(input_dat)<=1):
            parser.error("The Filename and Lines Offset is Requerid")
      input_file=input_dat[0]     
      input_src=Path(input_file)
      try:
         offset_lines=int(input_dat[1])
      except:
         return {"output":None,"file":"","offset":0,"message":"Offset Invalid","success":False}
        
   if(input_src.suffix.lower()!=".py" and not input_src.exists()):
        input_src=Path(f"{input_file}.py") 
   return{"output":folder_src,"file":input_src ,"offset":offset_lines,"message":"","success":True}
   
if __name__ == '__main__':
   data=get_InputOutput()
   if(data["success"]==False):
      raise SystemExit(data["message"])
   Convert_Data(data["file"],data["offset"],data["output"])