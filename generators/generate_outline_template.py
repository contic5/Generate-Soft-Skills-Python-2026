from docx import Document
from docx.shared import Inches

letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"

class OutlineTemplate:
    def __init__(self,topic,total_pictures,total_videos,questions,folder_name):
        self.topic=topic
        self.total_pictures=total_pictures
        self.total_videos=total_videos
        self.questions=questions
        self.folder_name=folder_name

    def add_list_style(self,outline_document,list_paragraphs):
        num_id_list_number_new=self.generate_new_list_style(outline_document)
        for i in range(len(list_paragraphs)):
            numPr = list_paragraphs[i]._element.pPr._add_numPr()
            numPr._add_numId().val = num_id_list_number_new

    def add_list_paragraph(self,outline_document,list_paragraphs,text):
        list_paragraphs.append(outline_document.add_paragraph(text,style="List Number"))
    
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

    def generate_outline_documents(self):
        outline_document = Document()
        outline_document.add_heading(f'{self.topic}', 0)
        outline_document.add_heading("Outline",1)

        outline_document.add_paragraph("Now that you completed your research, it's time to organize it!")

        outline_document.add_paragraph("You will need 2 ocuments open: the Research document you filled out already, and this Outline Template.  Replace the text below with the correct information, links, and photos from the Research Template.")
        
        self.add_first_slides(outline_document)
        self.add_final_slides(outline_document)
        outline_document.save(f'{self.folder_name}/2 - {self.topic} Outline Template.docx')

    def add_first_slides(self,outline_document):
        outline_document.add_heading("Slide 1",2)
        
        list_paragraphs=[]
        self.add_list_paragraph(outline_document,list_paragraphs,"Title")
        self.add_list_paragraph(outline_document,list_paragraphs,"By: Your Name")
        self.add_list_style(outline_document,list_paragraphs)

        for i in range(1,6):
            outline_document.add_heading(f"Slide {i+1}",2)
            list_paragraphs=[]
            self.add_list_paragraph(outline_document,list_paragraphs,f"Question {i}")
            self.add_list_paragraph(outline_document,list_paragraphs,"Answer")
            self.add_list_paragraph(outline_document,list_paragraphs,"Picture")
            self.add_list_style(outline_document,list_paragraphs)
        
    def add_final_slides(self,outline_document):
        outline_document.add_heading("Slide 7",2)
        list_paragraphs=[]
        self.add_list_paragraph(outline_document,list_paragraphs,"Video Title")
        self.add_list_paragraph(outline_document,list_paragraphs,"Put 1 Video Link")
        self.add_list_style(outline_document,list_paragraphs)

        outline_document.add_heading("Slide 8",2)
        list_paragraphs=[]
        self.add_list_paragraph(outline_document,list_paragraphs,"Does anyone have any questions?")
        self.add_list_paragraph(outline_document,list_paragraphs,"Picture")
        self.add_list_style(outline_document,list_paragraphs)

        outline_document.add_heading("Slide 9",2)
        list_paragraphs=[]
        self.add_list_paragraph(outline_document,list_paragraphs,"References")
        for i in range(1,6):
            self.add_list_paragraph(outline_document,list_paragraphs,f"Website {i}")
        for i in range(1,7):
            self.add_list_paragraph(outline_document,list_paragraphs,f"Picture {i}")

        self.add_list_style(outline_document,list_paragraphs)