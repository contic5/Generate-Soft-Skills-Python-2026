# Generate Soft Skills Python 2026
## About
This program takes multiple question lists for different soft skills and turns each list into its own Spectrum Works Research Template, Outline Template and Presentation Template.

## Soft Skills Generator
The Soft Skills Generator uses Python's Microsoft Word library to add soft skills questions to pre-designed Microsoft Word templates. Questions are found from stored text files. There are 2 Microsoft Word Templates, 1 Research Template and 1 Outline Template. From just a list of questions, this program produces a Research Template and an Outline Template and copies over the Presentation Template. 

After going through a soft skill, its questions are stored in a separate folder called stored_questions. To check if new template files need to be made, the stored questions are compared with the original questions. If there are differences, then program makes new template files.

## AI Questions Generator
The AI Question Generator uses ChatGPT and Google Gemini structured outputs to generate a set of questions for a soft skill. The generator saves the generated questions in a file named after the soft skill.

The generator only generates questions if there are no questions for that soft skill. Otherwise, it informs the user that questions for that soft skill already exist.

## Benefits
Previously, making changes to templates would take a long time, since changes would need to be made in each Soft Skill file manually. This program makes changes across all Soft Skill files automatically.

For example, typos can be fixed across 40 documents at a time and the number of required videos can be reduced instantly.

This program allows me to make students assignments more effective.