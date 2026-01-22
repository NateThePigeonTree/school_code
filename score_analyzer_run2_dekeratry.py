import score_analyzer_functions_dekeratry

num_scores = int(input("How many grades do you want to enter?"))

for i in range(num_scores):
    name=input("What is your students name?")
    numberGrade=int(input("what is your number grade"))
    letterGrade=score_analyzer_functions_dekeratry.score_analyzer(numberGrade)
    print(score_analyzer_functions_dekeratry.student_record(name,numberGrade,letterGrade))