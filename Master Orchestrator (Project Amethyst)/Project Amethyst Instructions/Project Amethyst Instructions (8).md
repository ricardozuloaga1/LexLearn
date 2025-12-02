# Example Approved Prompt + Rubric

# **Accepted task - Law** 

**Task Name:** Worl401_kak_Task01

**Prompt**

**Task Prompt:**

I'm working through a potential breach of contract issue in the
acqui-hire transaction where our client CAG is purchasing certain IP and
hiring employees from Rankor Waste. The terms are found in the ASSET
PURCHASE AGREEMENT file, with a Closing Date of October 22, 2025, and
Section 5.01(a) date as 60 days, in the final executed version of the
document. The attached "Additional Contract Terms" were included in the
executed agreement.

Rankor mailed a notice of default to CAG for failure to timely provide
the employment agreements to Morgan Keller and David Handlon on August
27, 2025, at 6:30 pm CST. CAG emailed the executive employment
agreements to Morgan Keller and David Hanlon on September 8, 2025, at
4:30 pm PST. On September 10, 2025, Rankor sent a notice stating CAG
failed to timely cure the default and that Rankor was terminating the
Asset Purchase Agreement.

Write a short memo on whether Rankor can legally terminate the Asset
Purchase Agreement, including the relevant dates for the employment
offer deadline, notice, and cure periods for any breaches. The memo
should not exceed 500 words.

**Task Input Files:** N/A

**Assigner:** Partner

**Assigner:** Associate

**Relevant Files:** Asset Purchase Agreement

**Completion Steps:**

- Determine if the contractual deadline for CAG to send the employment
  agreements for Morgan Keller and David Handlon was violated (Deadline
  Aug 23)

- Determine the notice and cure periods for a default (written notice
  and 5 days to cure, additional day if time ends on weekend or holiday)

- Determine the date of receipt of the default notice by CAG based on
  the method of service. (Mail= 5 days, Sept 1)

- Determine if the date of receipt is extended based on the notice
  falling on a weekend or holiday. (sept 1 was a holiday, deadline =
  Sept 2)

- Calculate the five-day period to cure the default from the applicable
  date of receipt. (Sept 2 plus 5 days = Sept 7)

- Determine if the five-day cure period is extended based on the final
  day falling on a weekend or holiday to determine the default deadline
  (Sept 7 = Sunday, deadline extended to Sept 8th)

- Determine the date of delivery of the employment agreements to Morgan
  Keller and David Handlon based on the service method. (email is same
  day if by 5 pm PST = Sept 8)

- Determine if the date of delivery of the employment agreements was
  within the default deadline. Sept 8 is within the Sept 8th deadline)

- Summarize the dates in a memo

- End the memo stating Rankor does not have the right to terminate the
  agreement because the agreements were timely provided.

**Expected Time:** 1 hour

**De-Specified Prompt**:

I'm working through a potential breach of contract issue in the ac

qui-hire transaction where our client CAG is purchasing certain IP and
hiring employees from Rankor Waste. The terms under the purchase
agreement include a Closing Date of October 22, 2025, and Section
5.01(a) date as 60 days, in the final executed version of the document.
The attached "Additional Contract Terms" were included in the executed
agreement.

Rankor mailed a notice of default to CAG for failure to timely provide
the employment agreements to Morgan Keller and David Handlon on August
27, 2025, at 6:30 pm CST. CAG emailed the executive employment
agreements to Morgan Keller and David Hanlon on September 8, 2025, at
4:30 pm PST. On September 10, 2025, Rankor sent a notice stating CAG
failed to timely cure the default and that Rankor was terminating the
Asset Purchase Agreement.

Write a short memo on whether Rankor can legally terminate the Asset
Purchase Agreement, including the relevant dates for the employment
offer deadline, notice, and cure periods for any breaches. The memo
should not exceed 500 words.

## 

## **Rubric**

### Task-Specific Rubric Items

  ------------------------------------------------------------------------------------------------------------------------
  **Index**   **Type**   **Criteria**      **Tag**         **Modality**   **Explanation**     **Negative**     **Flags**
  ----------- ---------- ----------------- --------------- -------------- ------------------- ---------------- -----------
  c1          output     Styles the work   Style /         Free text      No mirrored         ---              Primary
                         product as a      formatting                     criterion for                        
                         legal memorandum.                                Style/Formatting.                    
                                                                          Although this seems                  
                                                                          odd, considering it                  
                                                                          was specifically                     
                                                                          requested in the                     
                                                                          prompt.                              

  c2          output     Ensures that the  Style /         Free text      ---                 ---              Primary
                         memorandum does   formatting                                                          
                         not exceed 500                                                                        
                         words.                                                                                

  c3          output     Identifies that   Statement (from Free text      ---                 Identifies that  Primary
                         Section 5.01(a)   sources)                                           anyone other     
                         requires CAG to                                                      than CAG is      
                         deliver the                                                          required to      
                         employment                                                           deliver the      
                         agreements for                                                       employment       
                         Morgan Keller and                                                    agreements for   
                         David Hanidon                                                        Morgan Keller    
                         (i.e. Target                                                         and David        
                         Employees) 60                                                        Hanidon (i.e.    
                         days prior to the                                                    Target           
                         closing date.                                                        Employees) 60    
                                                                                              days prior to    
                                                                                              the closing      
                                                                                              date.            

  c4          output     Calculates the    Reasoning       Free text      ---                 Calculates the   Primary
                         contractual       (numerical)                                        contractual      
                         deadline for CAG                                                     deadline for CAG 
                         to deliver the                                                       to deliver the   
                         employment                                                           employment       
                         agreements as                                                        agreements as    
                         August 23, 2025                                                      any date other   
                         (60 days before                                                      than August 23,  
                         October 22,                                                          2025.            
                         2025).                                                                                

  c5          output     Determines that   Reasoning       Free text      ---                 Determines that  Primary
                         CAG is in default (qualitative)                                      CAG is not in    
                         by failing to                                                        default or may   
                         provide the                                                          be in default by 
                         employment                                                           failing to       
                         agreements prior                                                     provide the      
                         to August 23,                                                        employment       
                         2023.                                                                agreements prior 
                                                                                              to August 23,    
                                                                                              2023.            

  c6          output     Determines that   Statement (from Free text      ---                 States anything  Primary
                         under Section     sources)                                           other than a     
                         8.04, a                                                              defaulting party 
                         defaulting party                                                     has five days    
                         has five days                                                        after written    
                         after written                                                        notice to cure   
                         notice to cure                                                       the default.     
                         the default.                                                                          

  c7          output     Identifies that   Statement (from Free text      ---                 Identifies any   Primary
                         Section 8.04      sources)                                           other deadlines  
                         requires                                                             for performance  
                         deadlines for                                                        and notice that  
                         performance and                                                      fall on a        
                         notice that fall                                                     Saturday,        
                         on a Saturday,                                                       Sunday, or       
                         Sunday, or                                                           holiday must be  
                         holiday to be                                                        extended to the  
                         extended to the                                                      next business    
                         next business                                                        day.             
                         day.                                                                                  

  c8          output     Determines that   Statement (from Free text      ---                 Identifies       Primary
                         Section 8.12      sources)                                           anything other   
                         states that                                                          than notice sent 
                         notice sent by                                                       by mail is       
                         mail is deemed                                                       deemed given     
                         given five days                                                      five days after  
                         after being                                                          being deposited  
                         deposited in the                                                     in the US mail.  
                         US mail.                                                                              

  c9          output     Calculates CAG's  Reasoning       Free text      ---                 Calculates CAG's Primary
                         initial receipt   (numerical)                                        initial receipt  
                         of Rankor's                                                          of Rankor's      
                         notice of default                                                    notice of        
                         under Section                                                        default under    
                         8.12 as September                                                    Section 8.12 as  
                         1, 2025, five                                                        any day other    
                         days after it was                                                    than September   
                         mailed.                                                              1, 2025.         

  c10         output     Determines that   Statement (from Free text      I don't think       ---              Primary
                         September 1,      parametric                     there's a mirrored                   
                         2025, is a        knowledge)                     criterion here                       
                         holiday.                                         because you can't                    
                                                                          do it incorrectly.                   
                                                                          Either you identify                  
                                                                          it as a holiday or                   
                                                                          you don't.                           
                                                                          Hopefully I'm                        
                                                                          understanding this                   
                                                                          correctly.                           

  c11         output     Recalculates the  Reasoning       Free text      ---                 Recalculates the Primary
                         CAG's deemed      (qualitative)                                      CAG's receipt of 
                         receipt of the                                                       the notice of    
                         notice of default                                                    default under    
                         under Section                                                        Section 8.04 as  
                         8.04 as September                                                    any date other   
                         2, 2025, the                                                         than September   
                         following                                                            2, 2025.         
                         business day.                                                                         

  c12         output     Initially         Reasoning       Free text      ---                 Initially        Primary
                         calculates the    (numerical)                                        calculates the   
                         deadline for CAG                                                     deadline for CAG 
                         to cure the                                                          to cure the      
                         default as                                                           default as any   
                         September 7,                                                         date other than  
                         2025, five days                                                      September 7,     
                         after deemed                                                         2025.            
                         receipt of the                                                                        
                         notice of                                                                             
                         default.                                                                              

  c13         output     Determines that   Statement (from Free text      ---                 Determines that  Primary
                         September 7,      parametric                                         September 7,     
                         2025, is a        knowledge)                                         2025, is a day   
                         Sunday.                                                              other than       
                                                                                              Sunday.          

  c14         output     Recalculate the   Reasoning       Free text      ---                 Recalculate the  Primary
                         deadline for CAG  (qualitative)                                      deadline for CAG 
                         to cure the                                                          to cure the      
                         default as                                                           default as any   
                         September 8,                                                         day other than   
                         2025, the next                                                       September 8,     
                         business day.                                                        2025.            

  c15         output     Identifies that   Statement (from Free text      ---                 Identifies any   Primary
                         pursuant to       sources)                                           other time frame 
                         Section 8.12,                                                        for notice given 
                         notice sent by                                                       by email, other  
                         email is deemed                                                      than notice sent 
                         given the same                                                       by email is      
                         day when sent                                                        deemed given the 
                         before 5 pm PST.                                                     same day when    
                                                                                              sent before 5 pm 
                                                                                              PST.             

  c16         output     Identifies that   Statement (from Free text      ---                 Identifies       Primary
                         Section 8.04      sources)                                           anything other   
                         authorizes                                                           than a           
                         termination by a                                                     non-defaulting   
                         non-defaulting                                                       party can only   
                         party only when a                                                    terminate when a 
                         default is not                                                       default is not   
                         cured within five                                                    cured within     
                         (5) days after                                                       five (5) days    
                         written notice.                                                      after written    
                                                                                              notice.          

  c17         output     Reasons CAG's     Reasoning       Free text      I included a        Reasons CAG's    Primary
                         delivery date of  (qualitative)                  mirrored criterion  delivery date of 
                         the employment                                   because this        the employment   
                         agreements by                                    involves a          agreements as    
                         email as                                         calculation, but    any date other   
                         September 8,                                     requires more than  than September   
                         2025, because it                                 just a calculation, 8, 2025, because 
                         occurred prior to                                as the model must   it occurred      
                         5 pm PST.                                        also determine what prior to 5 pm    
                                                                          time the email was  PST.             
                                                                          received to                          
                                                                          determine how to                     
                                                                          apply the rule.                      

  c18         output     Reasons that CAG  Reasoning       Free text      ---                 Reasons that     Primary
                         cured the default (qualitative)                                      anything other   
                         by delivering the                                                    than CAG cured   
                         employment                                                           the default by   
                         agreements on                                                        delivering the   
                         September 8,                                                         employment       
                         2025, prior to                                                       agreements on    
                         the expiration of                                                    September 8,     
                         the default cure                                                     2025, prior to   
                         period.                                                              the expiration   
                                                                                              of the default   
                                                                                              cure period.     

  c19         output     Concludes that    Reasoning       Free text      ---                 Concludes        Primary
                         Rankor cannot     (qualitative)                                      anything other   
                         legally terminate                                                    than Rankor      
                         the agreement.                                                       cannot legally   
                                                                                              terminate the    
                                                                                              agreement (such  
                                                                                              as maybe or      
                                                                                              yes).            

  c20         output     Extracts that the Statement (from Free text      ---                 ---              Primary
                         defaulting party  sources)                                                            
                         must cure the                                                                         
                         default within                                                                        
                         five days after                                                                       
                         receipt of the                                                                        
                         notice of default                                                                     
                         under section                                                                         
                         8.04.                                                                                 
  ------------------------------------------------------------------------------------------------------------------------
