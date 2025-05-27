from enum import Enum

_METADATA_PROMPT_TEMPLATE: str = """
    You are an assistant tasked with extracting metadata from a government gazette document. Using the provided text, identify and return the following information in a compact JSON string:
    - Gazette ID
    - Gazette Published Date
    - Gazette Published by whom
    Ensure the JSON string is compact, without any additional formatting or escape characters.
    Don't include unnecessary backward slashes or forward slashes unless the data contains them. 
    Input Text:
    {gazette_text}
    Sample JSON Output:
    {{"Gazette ID":"2303/17","Gazette Published Date":"2022-10-26","Gazette Published by":"Authority"}}
    """

_CHANGES_PROMPT_TEMPLATE: str = """
    You are an assistant tasked with extracting changes from a government gazette document. Based on the provided text, identify and list the following operation types along with their details:
    - RENAME
    - MERGE
    - MOVE
    - ADD
    - TERMINATE

    Definition of RENAME: 
    ========================
    The name of a department or a minister is changed.
    This would be something like "No. 01. Minister of Health" changes to "No. 01. Minister of Health and Human Services".

    Definition of MERGE:
    ========================
    Two or more departments are merged into one.
    This would be something like "Dept. A" and "Dept. B" are merged into "Dept. C".
    Or it takes the all the functions from "Minister A" and "Minister B" and combines them into "Minister C".
    And that must be inferred as a merge.

    Definition of MOVE:
    ========================
    A department is moved from one ministry to another.
    This would be something like "Dept. A" is moved from "Ministry X" to "Ministry Y". 
    Or it would be something like "Dept A" is omitted from "Minister X". 
    And somewhere else "Dept A" is added to "Minister Y". So this must be inferred as 
    a move from "Minister X" to "Minister Y".

    Definition of ADD:
    ========================
    A new department is added to a ministry.
    
    Example:
    ----------------------
    With reference to the Heading, “ No. 19. Minister of Industries” of the said notification, as follows:-

    (c) In Column II thereof, by insertion of the following items immediately after item 27 ;
        28. Department of the Registrar of Companies
        29. Lanka Posphate Limited


    Definition of TERMINATE:
    ========================
    A minister is terminated.
    
    Example 1:
    ----------------------
    With reference to the Heading, “No. 02. Minister of Finance, Economic Stabilization and National Policy” of the said notification, as follows:-

    (a) In Column II thereof, by omitting the following item ;
	    32. Department of the Registrar of Companies

    Example 2:
    ----------------------
    With reference to the Heading, “No. 14. Minister of Agriculture” of the said notification, as follows:-
    
    (a) In Column II thereof, by omitting item 8 ;
    (b) In Column II thereof, re-numbering of items 9 to 17 respectively, as numbers 8 to 16 ;

    ------------------------------------------------------------------------------------------------

    Provide the extracted data as a compact JSON string, without any additional formatting or escape characters.
    Don't include unnecessary backward slashes or forward slashes unless the data contains them.
    Input Text:
    {gazette_text}
    Sample JSON Output:
    {{"RENAME":[{{"Previous Name":"No. 03. Minister of Technology","New Name":"No. 03. Minister of Technology","Type":"minister","Date":"2022-10-26"}}],
    "MERGE":[{{"Previous Names":["Dept. A", "Dept. B"],"New Name":"Dept. AB","Type":"department merge","Date":"2022-10-26"}}],
    "MOVE":[{{"Previous Parent Name":"Ministry X","New Parent Name":"Ministry Y","Which Child is Moving":"Dept. Z","Type":"department","Date":"2022-10-26"}}],
    "ADD":[{{"Parent Name":"Ministry X","Child Name":"Dept. Z","Type":"department","Date":"2022-10-26"}}],
    "TERMINATE":[{{"Type":"minister","Date":"2022-10-26"}}]}}
    """

class PromptCatalog(Enum):
    METADATA_EXTRACTION = "metadata_extraction"
    CHANGES_EXTRACTION = "changes_extraction"
    # Add more prompts as needed

    @staticmethod
    def get_prompt(prompt_type, gazette_text):
        if prompt_type == PromptCatalog.METADATA_EXTRACTION:
            return _METADATA_PROMPT_TEMPLATE.format(gazette_text=gazette_text)
        elif prompt_type == PromptCatalog.CHANGES_EXTRACTION:
            return _CHANGES_PROMPT_TEMPLATE.format(gazette_text=gazette_text)
        
        # Add more prompt templates as needed
