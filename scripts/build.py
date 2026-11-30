"""Build index.html by inserting the synthetic dataset into the HTML template.
Usage:  python scripts/build.py
"""
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl=open(os.path.join(root,"src","template.html"),encoding="utf-8").read()
data=open(os.path.join(root,"data","synthetic_graduates.json"),encoding="utf-8").read()
assert tpl.count("__DATA__")==1, "template must contain exactly one __DATA__ placeholder"
open(os.path.join(root,"index.html"),"w",encoding="utf-8").write(tpl.replace("__DATA__",data))
print("Wrote index.html")
