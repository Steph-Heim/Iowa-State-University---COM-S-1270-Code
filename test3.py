import os # Import os for file existence checks

def calculatingStuff(file1_name, file2_name):
    """
    Calculates various grade statistics from student and score files
    and saves the results to an output file.

    Args:
        file1_name (str): Base name of the file containing student IDs and names (e.g., "students").
        file2_name (str): Base name of the file containing student IDs and scores (e.g., "scores").
    """
    stud_file_path = f'{file1_name}.txt'
    score_file_path = f"{file2_name}.txt"

    student_info = {}  # Stores {student_id: student_name}
    stud_score = {}    # Stores {student_id: [score1, score2, ...]}
    unique_assignments = set() # To store unique assignment names

    # --- 1. Read student information from students.txt ---
    try:
        with open(stud_file_path, 'r') as SF:
            for line in SF:
                line = line.strip()
                if not line:
                    continue # Skip empty lines
                try:
                    student_id, student_name = line.split(',', 1)
                    student_info[student_id.strip()] = student_name.strip()
                except ValueError:
                    print(f"Warning: Skipping malformed line in {stud_file_path}: '{line}' (Expected 'ID,Name')")
    except FileNotFoundError:
        print(f"Error: Student file '{stud_file_path}' not found. Please ensure the file exists.")
        return # Exit the function if the file is not found
    except Exception as e:
        print(f"An unexpected error occurred while reading {stud_file_path}: {e}")
        return

    # --- 2. Read scores from scores.txt ---
    total_score_count = 0
    scoreSum = 0.0

    try:
        with open(score_file_path, 'r') as SC:
            # Skip header line if it exists (e.g., "Student ID, Assignment, Score")
            header_skipped = False
            for line in SC:
                line = line.strip()
                if not line:
                    continue # Skip empty lines
                
                # Skip the first line if it's the header
                if not header_skipped and "Student ID" in line and "Assignment" in line and "Score" in line:
                    header_skipped = True
                    continue

                try:
                    # Adjust split to handle "Student ID, Assignment, Score" format
                    parts = line.split(',')
                    if len(parts) < 3: # Ensure there are enough parts for ID, Assignment, and Score
                        print(f"Warning: Skipping malformed score line in {score_file_path}: '{line}' (Expected at least 'ID,Assignment,Score')")
                        continue

                    student_id = parts[0].strip()
                    assignment_name = parts[1].strip() # Get assignment name
                    score_str = parts[2].strip() # Take the third part as the score

                    score = float(score_str)

                    if student_id not in stud_score:
                        stud_score[student_id] = []
                    stud_score[student_id].append(score)
                    
                    unique_assignments.add(assignment_name) # Add assignment to set

                    total_score_count += 1
                    scoreSum += score
                except ValueError:
                    print(f"Warning: Skipping malformed score line in {score_file_path}: '{line}' (Score not a valid number)")
                except IndexError:
                    print(f"Warning: Skipping malformed score line in {score_file_path}: '{line}' (Not enough parts after splitting by comma)")
    except FileNotFoundError:
        print(f"Error: Scores file '{score_file_path}' not found. Please ensure the file exists.")
        return # Exit the function if the file is not found
    except Exception as e:
        print(f"An unexpected error occurred while reading {score_file_path}: {e}")
        return

    # --- 3. Calculate overall average score ---
    overall_avg_score = 0.0
    if total_score_count > 0:
        overall_avg_score = scoreSum / total_score_count

    # --- 4. Prepare data for output ---
    outputLines = []

    # Removed overall statistics and the "Individual Student Grade Report" header
    # If you want NO HEADER AT ALL, comment out the next line as well.
    outputLines.append("Student ID,Student Name,Number of Assignments,Total Score,Average Score")

    # Calculate and append individual student data
    for student_id, student_name in student_info.items():
        calcgradeslist = stud_score.get(student_id, []) # Get scores, or empty list if no scores
        indiv_total = sum(calcgradeslist)
        indiv_average = 0.0 # Default to 0.0 if no scores
        num_assignments_for_student = len(calcgradeslist) # Number of assignments for this student

        if num_assignments_for_student > 0:
            indiv_average = indiv_total / num_assignments_for_student
        else:
            pass # Keep 0.0 for students with no scores as per original logic

        # Updated output line to include number of assignments for the student
        outputLines.append(f"{student_id},{student_name},{num_assignments_for_student},{indiv_total:.2f},{indiv_average:.2f}") # Format to 2 decimal places

    # --- 5. Save all data to the new file ---
    new_file_name = 'gradesb.txt'
    try:
        with open(new_file_name, 'w') as g:
            g.write("\n".join(outputLines))
        print(f"\nGrade report successfully saved to '{new_file_name}'")
    except Exception as e:
        print(f"An error occurred while writing to {new_file_name}: {e}")

def main():
    # Prompt for file names
    file1 = input("Enter student file name (e.g., students): ")
    file2 = input("Enter scores file name (e.g., scores): ")
    calculatingStuff(file1, file2)

if __name__ == "__main__":
   

    main()

  