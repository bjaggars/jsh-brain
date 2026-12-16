"""MyRealtyVault campus · computer-size lessons (Marketing studio). Render with WIDE=1 FILMS=films_wide. Captures in capk/ (1280x880).
Founder 12/15: Wendy's requests, stand-in data, optional lessons. NEVER press "Yes — send it" on the film set."""
PATH='Agent path'; CAP='capk'; PREFIX=''
M7='Module 7 · Marketing'
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
def L(title,file,beats): return dict(module=M7,title=title,file='Lesson_'+file,beats=beats,m=7,outro=('Your turn','Now try it on your computer','Then take the quick check to complete the lesson.'))
FILMS={
'k_campaign':L('Create a marketing campaign, start to finish','Create_a_marketing_campaign',[
  B('kc_mkt','Design on your computer',"Campaigns are designed on your computer. Open Marketing, then Emails.",['side','emails'],click='emails',shot2='kc_emails'),
  B('kc_emails','Click New campaign',"Click New campaign.",['new'],click='new',shot2='kc_new'),
  B('kc_new','Start with the moment',"Start with the moment: just listed, open house, price reduced, a newsletter, or something else in your own words. The studio does the rest.",['m1','m2','m3','m4']),
  B('kc_design','Pick the design',"Pick the design. Curated template is the polished design for this moment. A I custom composes one from your notes.",['cur','ai','sig','clean']),
  B('kc_pick','Choose the listing',"Choose the listing. Its photo, price, and details are pulled in for you.",['pick'],click='pick',shot2='kc_ready'),
  B('kc_ready','Create the campaign',"Give it a name if you like, and click Create. It takes about half a minute.",['create'],click='create',shot2='kc_made'),
  B('kc_made','Your email, in your brand',"The email is built in your brand. Check it at Desktop and Phone size. The steps across the top show where you are.",['c1','crumbs','c3','c4','desk','phone']),
  B('kc_made','The message',"Change the subject line and the inbox preview here.",['msg','subj']),
  B('kc_made2','Revise by describing',"To change the design, describe what you want and click Recompose, or click Edit design to change it yourself. When you are happy, click Mark ready to send.",['revise','recompose','ready']),
  B('kc_aud','Choose who gets it',"Choose who gets it. Click Send to on a group, leave a group out, or add people one by one.",['g1','send1','out1','people']),
  B('kc_aud2','See the count, then Next',"The count shows how many people will receive it. Click Next: Send.",['count','next'],click='next',shot2='kc_send'),
  B('kc_send','Send now, or later',"Choose Now or Later. Nothing goes out until you click Yes, send it. Send a test to yourself first if you want to see it in your own inbox.",['now','later','yes','test']),
]),

'k_editor':L('Edit a design in the block editor','Edit_a_design_in_the_block_editor',[
  B('kc_made','Click Edit design',"On a campaign, click Edit design to change it yourself.",['edit'],click='edit',shot2='ke_open'),
  B('ke_open','The email is made of blocks',"The email is made of blocks: logo, eyebrow line, headline, photo, button, and sign-off. The outline on the right lists them in order.",['outline','o1','o3','o5']),
  B('ke_open','Click text to retype it',"Click any text on the email to retype it in place. Drag the grip on the left edge to move a block.",['tips']),
  B('ke_head','Font, size, and color',"Select a block, like the headline, and change its font, weight, size, color, and spacing. Suggest offers alternatives.",['font','bigger','smaller','color','suggest']),
  B('ke_head','Move, duplicate, or delete',"The buttons on the block move it up or down, duplicate it, or delete it.",['up','dup','del']),
  B('ke_add','Add a block',"Click Add a block for a text box, a photo or graphic, two columns, a headline, a button, and more. It lands below the block you selected.",['add','t1','t2','t3','t4']),
  B('ke_save','Save design',"Click Save design, then Done editing. Undo takes back your last change, and Save and send me a test puts it in your own inbox.",['undo','save','done']),
]),
}
