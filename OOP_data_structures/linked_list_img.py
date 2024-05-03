from IPython.display import Image, display
from graphviz import Source
import os
temp ="""digraph Class {
   node [margin="0.01"];
   label="Class atributes";
  rankdir="LR"
  subgraph cluster_box1{
      node [shape="box",fontcolor="white"];
      edge [color="white"];
      label=""
      "1"->"2"
      rankdir="LR"
  }
  subgraph cluster_box2{
      node [shape="box",fontcolor="white"];
      edge [color="white"];
      label=""
      "3"->"4"
      rankdir="LR"
  }
  subgraph cluster_box4{
      node [shape="box",fontcolor="white"];
      edge [color="white"];
      label=""
      "5"->"6"
      rankdir="LR"
  }
  begin->"1"
  "2"->"3"
  "4"->"5"
  "6"->None
}"""
filename="linked_list1.gv"
s = Source(temp, filename=filename, format="png")
s.save
img_path=filename+".png"
command="dot -Tpng {} -o {}".format(filename,img_path)
os.system(command)
## ipython
display(Image(img_path))
