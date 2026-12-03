import keyword
 
names = ["student_name", "_count", "total2", "Name", "2total", "my-var", "class", "roll no"]
for n in names:
    if n.isidentifier() and not keyword.iskeyword(n):
        print(f"{n!r:15} -> Valid identifier")
    else:
        print(f"{n!r:15} -> Invalid identifier")
 
# Valid identifiers used in code
student_name = "Amit"
_count = 5
total2 = 100
print(student_name, _count, total2)
