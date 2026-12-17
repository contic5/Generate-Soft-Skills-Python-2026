from generators.generate_outline_template import OutlineTemplate
from generators.generate_research_template import ResearchTemplate

import os
import shutil
import filecmp
from pick import pick

options = ["Yes", "No"]
title = "Do you want to regenerate all files:"
force_regenerate_input, index = pick(options, title, indicator="=>")

list_number=0

#Forces every research and outline template to change.
force_regenerate=force_regenerate_input=="Yes"


'''EDIT SECTION'''

def generate_templates(question_file,question_folder):
    total_pictures=5
    total_videos=5

    topic=question_file
    topic=topic.replace(".txt","")
    topic=topic.replace("_"," ")
    topic=topic.title()

    presentation_file_name="3 - Presentation Template.pptx"

    test_version=question_file
    test_version=test_version.replace("_"," ")
    if not topic.upper() in test_version.upper():
        print(topic,test_version)
        print("WARNING: NAME AND TOPIC DO NOT MATCH")
        confirmation=input("Are you sure you want to proceed? Enter y for yes. ")
        if "y" in confirmation:
            print("Proceeding")
        else:
            return

    '''END OF EDIT SECTION'''
    questions=[]
    with open(f"{question_folder}/{question_file}","r") as f:
        lines=f.readlines()
        for i in range(len(lines)):
            line=lines[i]
            line=line.strip()
            line=line.replace("\n","")
            questions.append(line)
    
    start_folder="Python_Generated"
    topic=topic.replace("-"," ")
    topic=topic.replace("_"," ")
    topic_plusgenerated=f"({start_folder}) {topic}"
    print(f"Overwriting {start_folder}/{topic_plusgenerated}")

    if os.path.exists(f"{start_folder}/{topic_plusgenerated}"):
        shutil.rmtree(f"{start_folder}/{topic_plusgenerated}")
    os.mkdir(f"{start_folder}/{topic_plusgenerated}")
    #Copy presentation file to each folder
    shutil.copy(presentation_file_name,f"{start_folder}/{topic_plusgenerated}")

    folder_name=f"{start_folder}/{topic_plusgenerated}"
    print(f"Generating {folder_name} Research Template")
    research=ResearchTemplate(topic,total_pictures,total_videos,questions,folder_name)
    research.generate_research_documents()

    folder_name=f"{start_folder}/{topic_plusgenerated}"
    print(f"Generating {folder_name} Outline Template")
    outline=OutlineTemplate(topic,total_pictures,total_videos,questions,folder_name)
    outline.generate_outline_documents()

    print(f"{topic} Soft Skills Generation Completed",end="\n\n")


def main():
    #If the file_names are too long, there are issues with finding the files
    dirs=["questions/original_topics","questions/new_topics","ai_generated_questions"]
    for dir in dirs:
        for question_file in os.listdir(dir):
            start_location=f"{dir}/{question_file}"
            end_location=f"stored_questions/{question_file}"
            generating=False

            #If there is not an end file, update the soft skills research
            if not os.path.exists(end_location):
                generating=True

            #If the questions have been modified, update the soft skills research
            elif not filecmp.cmp(start_location,end_location,shallow=False):
                generating=True

            #Regenerate EVERYTHING if force_regenerate is true
            if force_regenerate:
                generating=True

            if generating:
                print(question_file)
                generate_templates(question_file,dir)
                #Copy the file in the questions folder to the stored questions folder.
                shutil.copy(f"{start_location}",end_location)
                
    print("Soft Skills Assignment Generation Complete")
    print('Find all new Presentations in "Python_Generated" folder.')
    os.startfile(f"{os.getcwd()}/Python_Generated")

if __name__=="__main__":
    main()