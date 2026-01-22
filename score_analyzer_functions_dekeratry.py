
def score_analyzer(score):   
    if score>=90:
        return "A"
        #he/she would get a B
    elif score>=80:
        return "B"
    #he/she would get a C
    elif score>=70:
        return "C"
    #he/she would get a F
    else:
        return "F"


def student_record(name,numberGrade,letterGrade):
    return [name,numberGrade,letterGrade]
