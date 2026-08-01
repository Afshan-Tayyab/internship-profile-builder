

#PHASE 1
# # ==========================================
#        INTERNSHIP PROFILE BUILDER
# ==========================================

project_title = "INTERNSHIP PROFILE BUILDER"

purpose = "This application helps you create a professional internship profile."

instruction = "You will enter your personal, academic, and technical details to build your profile."

print("=" * 50)
print(project_title)
print("=" * 50)
print()
print(purpose)
print()
print(instruction)
print()
print("=" * 50)

#PHASE2


# ============================
#      PERSONAL DETAILS
# ============================

print("\nPlease enter your personal details.\n")

name = input("Enter your full name   : ")
age = input("Enter your age         : ")
college = input("Enter your college    : ")

print("\n========================================")
print("   PERSONAL DETAILS SAVED SUCCESSFULLY")
print("========================================")

print(f"Name    : {name}")
print(f"Age     : {age}")
print(f"College : {college}")

print("========================================")




# PHASE 3
#====================================
# ACADEMIC DETAILS
#====================================

print("\nPlease enter your academic details.\n")

Branch = input("Enter your branch of study    :")
year = input("Enter your year of study         :")
semester = input("Enter your current semester   :")
cgpa = input("Enter your current cgpa            :")


print("\n========================================")
print("   ACADEMIC DETAILS SAVED SUCCESSFULLY!  ")
print("========================================")

print(f"Branch   : {Branch}")
print(f"year   : {year}")
print(f"semester : {semester}")
print(f"CGPA     : {cgpa}")


print("========================================")


# PHASE 4 
# TECHNICAL SKILLS 

# ====================================
# PHASE 4 - TECHNICAL SKILLS
# ====================================

print("\nPlease enter your Technical Skills.\n")

skill1 = input("Enter your Skill 1 : ").lower()
skill2 = input("Enter your Skill 2 : ").lower()
skill3 = input("Enter your Skill 3 : ").lower()
skill4 = input("Enter your Skill 4 : ").lower()
skill5 = input("Enter your Skill 5 : ").lower()

skills = [skill1, skill2, skill3, skill4, skill5]

print("\n========================================")
print(" TECHNICAL SKILLS SAVED SUCCESSFULLY! ")
print("========================================")

print("Your Technical Skills:")

print("1.", skills[0])
print("2.", skills[1])
print("3.", skills[2])
print("4.", skills[3])
print("5.", skills[4])

print("========================================")


#PHASE-5

print("\n========================================")
print("          PROJECT DETAILS                 ")   
print("===========================================")

print("\nPlease enter your project details.\n")

project1_name=input("Enter Project 1 Name:")
project1_technology=input("Enter Technology Used:")
project1_description=input("Enter Short Description:")

#project-2

project2_name=input("Enter Project 2 Name:")
project2_technology=input("Enter Technology Used:")
project2_description=input("Enter Short Description:")


projects = [
    project1_name,
    project2_name
]

print("\n========================================")
print(" PROJECT DETAILS SAVED SUCCESSFULLY! ")
print("========================================")

print("Project 1")
print("----------------------------------------")

print(f"Name        : {project1_name}")
print(f"Technology  : {project1_technology}")
print(f"Description : {project1_description}")

print("----------------------------------------")

print("Project 2")
print("----------------------------------------")

print(f"Name        : {project2_name}")
print(f"Technology  : {project2_technology}")
print(f"Description : {project2_description}")


print("========================================")

# ====================================
# PHASE 6 - CERTIFICATIONS
# ====================================

print("\n========================================")
print("          CERTIFICATIONS")
print("========================================")

print("\nPlease enter your certifications.\n")

certificate1 = input("Enter Certification 1 : ")
certificate2 = input("Enter Certification 2 : ")
certificate3 = input("Enter Certification 3 : ")

certifications = [certificate1, certificate2, certificate3]

print("\n========================================")
print(" CERTIFICATIONS SAVED SUCCESSFULLY! ")
print("========================================")

print("Your Certifications:")
print("1.", certifications[0])
print("2.", certifications[1])
print("3.", certifications[2])

print("========================================")

preferred_role = input("Enter your Preferred Role        : ")
preferred_location = input("Enter your Preferred Location    : ")
internship_mode = input("Enter Internship Mode            : ")
available_from = input("Available From                   : ")
duration_months = input("Duration (in months)             : ")

print("\n========================================")
print("INTERNSHIP PREFERENCES SAVED SUCCESSFULLY!")
print("========================================")
print("Preferred Role      :", preferred_role)
print("Preferred Location  :", preferred_location)
print("Internship Mode     :", internship_mode)
print("Available From      :", available_from)
print("Duration (Months)   :", duration_months)
print("========================================")



# ====================================
# PHASE 8 - CAREER OBJECTIVE
# ====================================

print("\n========================================")
print("        CAREER OBJECTIVE")
print("========================================")

career_objective = input("Enter your Career Objective:\n")

print("\n========================================")
print("CAREER OBJECTIVE SAVED SUCCESSFULLY!")
print("========================================")

print("Career Objective:")
print(career_objective)

print("========================================")



# ====================================
# PHASE 9 - BUILD FINAL PROFILE
# ====================================

profile = {
    "Name": name,
    "Age": age,
    "College": college,

    "Branch": Branch,
    "Year": year,
    "Semester": semester,
    "CGPA": cgpa,

    "Skills": skills,

    "Projects": projects,

    "Certifications": certifications,

    "Preferred Role": preferred_role,
    "Preferred Location": preferred_location,
    "Internship Mode": internship_mode,
    "Available From": available_from,
    "Duration": duration_months,

    "Career Objective": career_objective
}

print("\n========================================")
print("PROFILE CREATED SUCCESSFULLY!")
print("========================================")



# ====================================
# PHASE 10 - COMPLETE PROFILE
# ====================================

print("\n========================================")
print("      INTERNSHIP PROFILE SUMMARY")
print("========================================")

print("Name                 :", profile["Name"])
print("Age                  :", profile["Age"])
print("College              :", profile["College"])

print("\nAcademic Details")
print("----------------------------")
print("Branch               :", profile["Branch"])
print("Year                 :", profile["Year"])
print("Semester             :", profile["Semester"])
print("CGPA                 :", profile["CGPA"])

print("\nTechnical Skills")
print("----------------------------")
print(profile["Skills"])

print("\nProjects")
print("----------------------------")
print(profile["Projects"])

print("\nCertifications")
print("----------------------------")
print(profile["Certifications"])

print("\nInternship Preferences")
print("----------------------------")
print("Preferred Role       :", profile["Preferred Role"])
print("Preferred Location   :", profile["Preferred Location"])
print("Internship Mode      :", profile["Internship Mode"])
print("Available From       :", profile["Available From"])
print("Duration             :", profile["Duration"])

print("\nCareer Objective")
print("----------------------------")
print(profile["Career Objective"])

print("\n========================================")
print("THANK YOU FOR USING")
print("INTERNSHIP PROFILE BUILDER")
print("========================================")




# ====================================
# PHASE 11 - AI CAREER ADVISOR
# ====================================

print("\n========================================")
print("         AI CAREER ADVISOR")
print("========================================")

print("\nAnalyzing your profile...\n")


if "python" in skills and "html" in skills and "css" in skills:
    role = "Python Full Stack Developer Intern"

elif "python" in skills and "sql" in skills:
    role = "Python Backend Developer Intern"

elif "html" in skills and "css" in skills and "javascript" in skills:
    role = "Frontend Developer Intern"

elif "python" in skills:
    role = "Python Developer Intern"

elif "sql" in skills:
    role = "Database Intern"

else:
    role = "Software Engineering Intern"

print("========================================")
print("AI RECOMMENDATION")
print("========================================")
print(f"Recommended Role : {role}")

print("\nSuggested Next Skills")

if role == "Python Full Stack Developer Intern":
    print("- Django")
    print("- JavaScript")
    print("- React")

elif role == "Python Backend Developer Intern":
    print("- Django")
    print("- REST API")
    print("- Docker")

elif role == "Python Developer Intern":
    print("- SQL")
    print("- Git")
    print("- Flask")

elif role == "Frontend Developer Intern":
    print("- React")
    print("- Bootstrap")
    print("- Git")

elif role == "Database Intern":
    print("- MySQL")
    print("- PostgreSQL")
    print("- Database Design")

else:
    print("- DSA")
    print("- GitHub")
    print("- Problem Solving")

print("\nAI Analysis Completed Successfully!")
print("========================================")




# ====================================
# PHASE 12 - RESUME SCORE
# ====================================

print("\n========================================")
print("           RESUME SCORE")
print("========================================")

score = 0

# CGPA Score
try:
    cgpa_value = float(cgpa)

    if cgpa_value >= 9:
        score += 25
    elif cgpa_value >= 8:
        score += 20
    elif cgpa_value >= 7:
        score += 15
    else:
        score += 10

except:
    score += 0


# Skills Score
score += len(skills) * 5


# Projects Score
score += len(projects) * 10


# Certifications Score
score += len(certifications) * 5


print(f"Your Resume Score : {score}/100")

print("\nResume Analysis")

if score >= 85:
    print("Excellent! Your profile is internship ready.")

elif score >= 70:
    print("Good profile. Keep building projects and practicing DSA.")

elif score >= 50:
    print("Average profile. Improve your skills and projects.")

else:
    print("You should improve your profile before applying.")

print("========================================")




# ====================================
# PHASE 13 - SKILL GAP ANALYZER
# ====================================

print("\n========================================")
print("        SKILL GAP ANALYZER")
print("========================================")

required_skills = []

if role == "Python Full Stack Developer Intern":
    required_skills = [
        "python",
        "html",
        "css",
        "javascript",
        "django",
        "sql",
        "git"
    ]

elif role == "Python Backend Developer Intern":
    required_skills = [
        "python",
        "django",
        "fastapi",
        "sql",
        "git",
        "rest api"
    ]

elif role == "Frontend Developer Intern":
    required_skills = [
        "html",
        "css",
        "javascript",
        "bootstrap",
        "git"
    ]

elif role == "Python Developer Intern":
    required_skills = [
        "python",
        "sql",
        "git"
    ]

elif role == "Database Intern":
    required_skills = [
        "sql",
        "postgresql",
        "database design"
    ]

else:
    required_skills = [
        "python",
        "git",
        "dsa"
    ]

missing_skills = []

for skill in required_skills:
    if skill not in skills:
        missing_skills.append(skill)

print(f"\nRecommended Role : {role}")

if len(missing_skills) == 0:
    print("\nExcellent! You already have all the required skills.")
else:
    print("\nSkills You Should Learn Next:")

    for skill in missing_skills:
        print("-", skill.title())

print("\nKeep learning consistently and update your profile regularly.")

print("========================================")




# ====================================
# PHASE 14 - INTERNSHIP ELIGIBILITY CHECKER
# ====================================

print("\n========================================")
print("    INTERNSHIP ELIGIBILITY CHECKER")
print("========================================")

eligible = True
reasons = []

# Check CGPA
try:
    cgpa_value = float(cgpa)

    if cgpa_value < 6.5:
        eligible = False
        reasons.append("CGPA should be at least 6.5")

except:
    eligible = False
    reasons.append("Invalid CGPA")

# Check Skills
if len(skills) < 3:
    eligible = False
    reasons.append("At least 3 technical skills are recommended")

# Check Projects
if len(projects) < 2:
    eligible = False
    reasons.append("Complete at least 2 projects")

# Check Certifications
if len(certifications) < 1:
    eligible = False
    reasons.append("Add at least 1 certification")

print("\nEligibility Result")
print("------------------------------")

if eligible:
    print("Congratulations!")
    print("You are eligible to apply for internships.")
else:
    print("You are not fully ready for internships yet.")
    print("\nAreas to Improve:")

    for reason in reasons:
        print("-", reason)

print("\nBest Practices Before Applying")
print("------------------------------")
print("- Keep your GitHub updated")
print("- Solve LeetCode problems regularly")
print("- Participate in hackathons")
print("- Improve DSA and Aptitude")
print("- Build real-world projects")
print("- Update your resume and LinkedIn profile")

print("\n========================================")
print("Eligibility Check Completed Successfully!")
print("========================================")