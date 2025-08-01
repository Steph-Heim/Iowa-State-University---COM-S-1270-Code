#Stephanie Heimbrecht, 7-16-25
#Lab #8 - calculates and stores several aspects of grade scores of college students, given different files containing the relevant information

def calculatingStuff(file1,file2):
    studFile= f'{file1}.txt'
    scoreFile=f"{file2}.txt"##open both files
    student_info={}
    stud_score={}
    with open(studFile, 'r') as SF:
        for line in SF:
            line=line.strip()
            if not line:
                continue
            student_id, student_name=line.split(",", 1)
            student_info[student_id.strip()] = student_name.strip()
    total_score_count=0
    scoreSum=0.0
    with open(scoreFile, 'r') as SC:
        header_skipped=False
        for line in SC:
            line=line.strip()
            if not line:
                continue
            if not header_skipped and "Student ID" in line and "Assignment" in line and "Score" in line:
                    header_skipped = True
                    continue
            try:
                student_id,assignment, score_str = line.split(',')
                student_id = student_id.strip()
                score = float(score_str.strip())
                assignment=assignment.strip()
            except ValueError:
                continue
            if student_id not in stud_score:
                stud_score[student_id] = []
            stud_score[student_id].append(score)
            total_score_count+= 1
            scoreSum += score
    outputLines=[]
    outputLines.append("Student ID,Name,Total Scores,Sum of All Scores,Score Average")
    for student_id, student_name in student_info.items():
        calcgradeslist = stud_score.get(student_id, [])
        indiv_total=sum(calcgradeslist)
        indiv_average=0.0
        if len(calcgradeslist)>0:
            indiv_average=indiv_total/len(calcgradeslist)
        num_assignments = len(calcgradeslist)
        if num_assignments == 0:
            continue 
        outputLines.append(f"{student_id},{student_name},{num_assignments},{indiv_total},{indiv_average}")
        
    newfile='grades.txt'##save to new file for each student
    with open(newfile, 'w') as g:
        g.write("\n".join(outputLines))
        print(f"Grade report saved to {newfile}")

def main():
    file1=str(input("Student file: "))
    file2=str(input("Scores file: "))
    calculatingStuff(file1,file2)

if __name__=="__main__":
    main()