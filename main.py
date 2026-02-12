with open('inputs/resume.txt', 'r') as file: # Open the resume file in read mode
    resume_content = file.read()
#print(resume_content)

with open('inputs/job.txt', 'r') as file: # Open the job description file in read mode
    job_description = file.read()
#print(job_description)

compiled_resume = f"Resume:\n{resume_content}\nJob Description:\n{job_description}" # Combine the resume content and job description into a single string
#print(compiled_resume)

#with open('outputs/compiled_resume.txt', 'w') as file: # Open a new file in write mode to save the compiled resume
    #file.write(compiled_resume)
    #print(compiled_resume)

from datetime import datetime
import os

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") # Generate a timestamp in the format YYYYMMDDHHMMSS
filename = f"compiled_resume_{timestamp}.txt" # Create a filename for the compiled resume using the timestamp
path = os.path.join('outputs', filename) # Define the path to the compiled resume file

#if os.path.exists(path): # Check if the compiled resume file exists at the specified path
    #print("File path merged successfully.") # Check if the file path was merged successfully and print a message
#else:   
    #print("File path merging failed.") # Print a message if the file path merging failed

with open(path, 'w', encoding='utf-8') as file: # Open the compiled resume file in write mode with UTF-8 encoding
    file.write(compiled_resume) # Write the compiled resume content to the file

    print(f"Compiled resume saved successfully at {path}") # Print a message confirming that the compiled resume was saved successfully




