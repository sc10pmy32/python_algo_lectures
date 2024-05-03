## развлекаемся с диаграммами
from IPython.display import Image, display
import os
from pathlib import Path
path=str(Path.cwd().joinpath(Path('goat.py')))
#command='pyreverse -ASmy -o png {} -p {}'.format(path,"Goat")
command='pyreverse -ASmy -c Goat -o png {}'.format(path)

os.system(command)

display(Image("Goat.png"))

from graphviz import Source
temp ="""digraph Class {
   node [margin="0.01"];
   label="Class atributes";
   
   {
    node [shape="none",style="invisible",width=0.01];
    edge [color="white"];
    "1";
    "3";
  }
  subgraph cluster_goat{
      node [shape="box", style="filled", fillcolor="", fontcolor="black", fontsize="12"];
       label = "class Goat";
       legs;
  }
  legs_obj[shape=plain,label="[1,2,3,4]"]
  legs_obj_new[shape=plain,label="[1,2,3,4,5]"]
  subgraph cluster_marusya{
       node [shape="box", style="filled", fillcolor="", fontcolor="black", fontsize="12"];
       label = "Goat";
       weight;
       height;
       { rank="same"; "1"}
   }
   subgraph cluster_notka{
       node [shape="box", style="filled", fillcolor="", fontcolor="black", fontsize="12"];
        label = "Goat";
        weight2;
        height2;
        { rank="same"; "3"}
   }
   "notka"->"3"->legs
   "marusya"->"1"->legs
    legs->legs_obj
    legs->legs_obj_new[label="notka.legs.append(5)"]
    weight->40
    weight2->42
    height->60
    height2->65
    
}
"""
"""
from PIL import Image
img=Image.open("prefix_pi.jpg")
img.show()"""

filename="class_goat_atributes.gv"
## ipython
s = Source(temp, filename=filename, format="png")
s.save
img_path=filename+".png"
command="dot -Tpng {} -o {}".format(filename,img_path)
os.system(command)
display(Image(img_path))
##console
## ipython
    
