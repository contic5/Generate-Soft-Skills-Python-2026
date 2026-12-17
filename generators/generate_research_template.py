from docx import Document
from docx.shared import Inches

class ResearchTemplate:
    def __init__(self,topic,total_pictures,total_videos,questions,folder_name):
        self.topic=topic
        self.total_pictures=total_pictures
        self.total_videos=total_videos
        self.questions=questions
        self.folder_name=folder_name
    
    def add_list_style(self,research_document,list_paragraphs):
        num_id_list_number_new=self.generate_new_list_style(research_document)
        for i in range(len(list_paragraphs)):
            numPr = list_paragraphs[i]._element.pPr._add_numPr()
            numPr._add_numId().val = num_id_list_number_new

    def add_list_paragraph(self,research_document,list_paragraphs,text):
        list_paragraphs.append(research_document.add_paragraph(text,style="List Number"))

    def generate_new_list_style(self,document):
        #prepare the numberings to have a new numbering, which points to the same abstract numbering, 
        #the style "List Number" also points to but has start override set
        styles = document.styles
        #get numId to which style 'List Number' links
        num_id_list_number = -1
        for style in styles:
            if (style.name == 'List Number'):
                num_id_list_number = style._element.pPr.numPr.numId.val
        #add new numbering linking to same abstractNumId but has startOverride 
        #and get new numId
        num_id_list_number_new = -1
        if (num_id_list_number > -1):        
            ct_numbering = document.part.numbering_part.numbering_definitions._numbering
            ct_num = ct_numbering.num_having_numId(num_id_list_number)
            abstractNumId = ct_num.abstractNumId.val
            ct_num = ct_numbering.add_num(abstractNumId)
            num_id_list_number_new = ct_num.numId
            startOverride = ct_num.add_lvlOverride(0)._add_startOverride()
            startOverride.val = 1
        return num_id_list_number_new

    def generate_research_documents(self):
        #Initial Setup
        
        research_document = Document()
        research_document.add_heading(f'{self.topic} - Research Document', 0)
        research_document.add_heading(f'Today you are going to do some research on {self.topic}!', 1)

        self.write_research(research_document)
        self.write_pictures(research_document)
        self.write_videos(research_document)

        '''
        num_id_list_number_new=self.generate_new_list_style(research_document)
        list_paragraphs=[]
        self.add_list_paragraph(research_document,list_paragraphs,"Question")
        self.add_list_paragraph(research_document,list_paragraphs,"Answer")
        self.add_list_paragraph(research_document,list_paragraphs,"Picture")
        self.add_list_style(list_paragraphs,num_id_list_number_new)
        '''
        
        research_document.save(f'{self.folder_name}/1 - {self.topic} Research Template.docx')

    def write_research(self,research_document):
            #Part 1 Research
            research_document.add_heading(f'Part 1 - Research',2)
            research_document.add_paragraph("Please go online and look up answers to the questions below. Include a link to the website your information came from. Do not just use the AI summary. Try to put the information in your own words. ")
    
            table = research_document.add_table(rows=1, cols=3)
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Question'
            hdr_cells[1].text = 'Answer'
            hdr_cells[2].text = 'Website Link'
            for i in range(len(self.questions)):
                row_cells = table.add_row().cells
                row_cells[0].text = self.questions[i]
        
    def write_pictures(self,research_document):
        #Part 2 Pictures
        research_document.add_heading(f'Part 2 - Pictures',2)
        p = research_document.add_paragraph(f'Research and find {self.total_pictures} pictures related to {self.topic}. Click on the picture and copy and paste it into the table below. Attach the link to the website you used below.')
        table = research_document.add_table(rows=1+self.total_pictures, cols=2)
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'Pictures'
        hdr_cells[1].text = 'Website'
    
    def write_videos(self,research_document):
        #Part 3 Videos
        research_document.add_heading(f'Part 3 - Videos',2)
        research_document.add_paragraph(f'Watch the video, and copy and paste the video link into the table below. Then write why you liked or disliked it. ')

        research_document.add_paragraph(f'Please go to youtube.com and look for 3 YouTube videos about tips on {self.topic} or the importance of {self.topic}. Videos should be around 1-5 minutes long.')

        table = research_document.add_table(rows=1, cols=3)
        table.style = 'Table Grid'
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'Video Link'
        hdr_cells[1].text='Did you like the video? (Yes/No)'
        hdr_cells[2].text = 'Why'
        for i in range(self.total_videos):
            row_cells = table.add_row().cells
            row_cells[0].text = f"{i+1}."

