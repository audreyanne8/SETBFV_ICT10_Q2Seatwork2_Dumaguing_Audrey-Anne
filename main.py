from pyscript import document, display

def compute_performance(event):
        # Clear output when button is clicked again
        document.querySelector("#output").innerHTML = ""
        
        # Get all input values
        first_name = document.getElementById("firstName").value
        last_name = document.getElementById("lastName").value
        grade_section = document.getElementById("gradeSection").value
        student_id = document.getElementById("studentID").value  
        total_days = float(document.getElementById("totalDays").value)
        days_present = float(document.getElementById("daysPresent").value)      
        drill1 = float(document.getElementById("drill1").value)
        drill2 = float(document.getElementById("drill2").value)
        seatwork1 = float(document.getElementById("seatwork1").value)
        seatwork2 = float(document.getElementById("seatwork2").value)
        skills_test = float(document.getElementById("skillsTest").value) 
        

        # Check if all fields are filled
        if not first_name or not last_name or not grade_section or not student_id:
            display("fill in all student information now!!!!!", target="output")
            return
        
        if not total_days or not days_present:
            display("fill in all student information now!!!!", target="output")
            return
        
        if not drill1 or not drill2 or not seatwork1 or not seatwork2 or not skills_test:
            display("fill in all student information now!!!!", target="output")
            return

        
        assessments = [drill1, drill2, seatwork1, seatwork2, skills_test]
        weights = (0.01, 0.01, 0.15, 0.15, 0.20)
        rating_weights = (0.1, 0.90)
        
        #  attendance percentage
        attendance_percentage = (days_present / (total_days + (total_days == 0))) * (total_days != 0)
        attendance_percentage = attendance_percentage * 100
        
        # Caculate weighted assessment score
        weighted_assessment_score = (
            assessments[0] * weights[0] +
            assessments[1] * weights[1] +
            assessments[2] * weights[2] +
            assessments[3] * weights[3] +
            assessments[4] * weights[4]
        )

        final_rating = attendance_percentage * rating_weights[0] + weighted_assessment_score * rating_weights[1]

        result = f"""
        STUDENT INFORMATION
        Name: {first_name} {last_name}
        Grade & Section: {grade_section} 
        Student ID: {student_id}

        ATTENDANCE 
        Total School Days: {int(total_days)}
        Days Present: {int(days_present)}
        Attendance Percentage: {attendance_percentage:.2f}%

        ASSESSMENT SCORES
        Drill 1: {assessments[0]:.2f}
        Drill 2: {assessments[1]:.2f}
        Seatwork 1: {assessments[2]:.2f}
        Seatwork 2: {assessments[3]:.2f}
        Skills Test: {assessments[4]:.2f}

        Quiz Average: {quiz_average:.2f}
        Weighted Assessment Score: {weighted_assessment_score:.2f}

        FINAL PERFORMANCE RATING: 
        {final_rating:.2f}
        """
                
        display(result, target="output")

