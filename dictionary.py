records = {
    "name" : "sakshi",
    "age" : 23,
    "cgpa" : 9,
    "subjects" : {
        "maths" : 45,
        "science" : 54,
        "english" : 73,

    }

}
"""print(records)
print(records["subjects"])
print(records["subjects"]["english"])"""

print(records.keys())
print(records.values())
print(records.items())
print(records.get("subjects"))