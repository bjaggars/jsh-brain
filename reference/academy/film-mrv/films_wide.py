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
'k_workflow':L('Build a workflow that sends by itself','Build_a_workflow',[
  B('kw_list','Emails that send themselves',"A workflow is a set of emails that send themselves when something happens. Open Marketing, then Workflows, and click New workflow.",['hint','new'],click='new',shot2='kw_name'),
  B('kw_name','Name it',"Name it for what it does, and click Create.",['name','create'],click='create',shot2='kw_blank'),
  B('kw_blank','Three building pieces',"A workflow has three pieces: a trigger that starts it, emails, and waits between them. The line at the top tells you what is still missing.",['need','trig','email','wait']),
  B('kw_trig','Pick the trigger',"Click Add a trigger and pick what starts it: a new client is added, a client's stage changes, someone joins a group, or someone fills in a form. Here it starts when a client becomes Active. Click Add trigger.",['when','which','add'],click='add',shot2='kw_trig2'),
  B('kw_wait','Add a wait',"Click Add a wait to pause before the next step. Set the hours or days, and click Save.",['step']),
  B('kw_em','Add an email',"Click Add an email. Have it written for you, start from a template, or start blank.",['write','tpl','blank'],click='write',shot2='kw_write'),
  B('kw_write','Describe the email',"Describe the email in a sentence or two, and click Compose it.",['desc','go'],click='go',shot2='kw_made'),
  B('kw_made','Check it, then Publish',"The email is written in your brand. Click Edit design to change it, or Send me a test to see it in your own inbox. The workflow stays a draft, and nothing sends, until you click Publish.",['step','edit','test','draft','pub']),
]),
'k_groups':L('Groups: choose who gets your emails','Groups_and_audiences',[
  B('kg_aud','Groups are your audiences',"On a campaign's Choose audience step, your groups are listed. Some are hand-picked. Some are automatic. Every sign-up form gets its own group too.",['groups','send','out']),
  B('kg_aud','Click New group',"To make your own, click New group.",['new'],click='new',shot2='kg_pick'),
  B('kg_pick','Pick the people yourself',"Name the group. With I'll pick the people, search your book and check each person you want.",['name','pick','search','row','n']),
  B('kg_rule','Or let a rule fill it',"Or choose Automatic, by a rule. Pick kind, stage, or temperature, and the value. The group keeps itself up to date as your clients change. Click Create group.",['auto','kind','val','note','create']),
  B('kg_made','Send to the group',"The new group joins the list. Click Send to, and the count at the top shows how many people will receive the email.",['g','count','next']),
  B('kg_imp','Bring a list from anywhere',"Coming from Flodesk or another tool? Export your list as a C S V file and click Import a list. People already in your book are recognized, never duplicated.",['imp','how','file']),
]),

'k_templates':L('Save a design and use it again','Save_a_design_and_use_it_again',[
  B('kt_camp','Save a look you love',"When a campaign looks the way you want, scroll down its page to My templates and click Save as my template.",['hint','save'],click='save',shot2='kt_name'),
  B('kt_name','Name it and save',"Name it, and click Save it. In a brokerage office, a checkbox here also shares it with everyone in your office.",['name','save']),
  B('kt_new','Start a new campaign',"Next time, click New campaign and choose My templates as the design.",['mine'],click='mine',shot2='kt_shelf'),
  B('kt_shelf','Pick your saved look',"Pick your saved look and choose a listing. The headline, photo, and facts follow the new listing. Then click Create.",['tpl','pick','create']),
  B('kt_camp','Or duplicate a campaign',"Duplicate campaign does the same from one campaign: every styling choice stays, and the photo, address, and facts come from the listing you pick.",['again','dup']),
]),

'k_brand':L('Your brand: card, logo, look, and signature','Your_brand',[
  B('kb_side','Open Profile',"Your brand is set once, in Profile.",['prof'],click='prof',shot2='kb_prof'),
  B('kb_prof','Two places to know',"Your card holds your name, contact details, logo, and links. Look and logo sets your colors. On the right is how clients see you.",['card','look','see']),
  B('kb_card','Your card',"On Your card, fill in your agency name, your name, public email, phone, and website. Add your Google review link and social links: they show at the bottom of every marketing email.",['agency','name','email','phone','web','review','social']),
  B('kb_sig','Signature and logo',"Further down, write your email signature and click Save signature. It goes under every email you send a client, and it is yours alone. Upload your logo, and click Save profile.",['sig','save','savep']),
  B('kb_look','Look and logo',"In Look and logo, choose white or dark, pick one accent color, and upload your brokerage logo. Your clients' vaults follow the same look. Click Save profile.",['white','dark','blue','green','gold','violet','brok','save']),
]),
'k_social':L('Post a listing on Facebook and Instagram','Post_on_social_media',[
  B('ks_off','Connect your Page once',"To post from MyRealtyVault, connect your Facebook Page once. In Marketing, open Emails, and click Connect your Page.",['line','go'],click='go',shot2='ks_primer'),
  B('ks_primer','Three quick questions',"Facebook asks three things. Pick your business Page. Tick your Instagram account, or posts go to Facebook only. Then save on the review screen.",['h','p1','p2','p3']),
  B('ks_on','Connected',"When it is connected, the page shows which Page you post as.",['as']),
  B('ks_camp','Open a campaign, click Social',"Every campaign has an email and a social post. Open a campaign and click Social.",['soc'],click='soc',shot2='ks_post'),
  B('ks_post','The post makes itself',"The social post is designed from the listing and drawn for you, in your brand. The headline follows the campaign: just listed, open house, new price, under contract, or just sold.",['post']),
  B('ks_post','Choose channels and post',"Check Facebook, Instagram, or both. Add a caption if you want one, and click Post now. Download saves the picture to post anywhere else.",['panel','fb','ig','cap','go']),
]),

'k_import':L('Bring in a design from Flodesk','Bring_in_a_design',[
  B('ki_emails','Click Import a design',"Have an email you love in Flodesk or another tool? Bring it with you. In Marketing, open Emails, and click Import a design.",['imp'],click='imp',shot2='ki_how'),
  B('ki_how','Bring it however you have it',"Bring it as a P D F, a saved email, or screenshots. Or paste the email's link: in Flodesk, open the email, find View in browser, and copy that address.",['how','cap','link']),
  B('ki_fill','Name it and choose its shelf',"Choose your file, name the design, and pick the shelf it belongs on. Then click Rebuild it as my template.",['file','name','shelf','go'],click='go',shot2='ki_done'),
  B('ki_done','Rebuilt as your own',"The studio rebuilds it as your own design and saves it to My templates. The words and layout carry over, and every line stays editable.",['done','prev']),
  B('ki_done','Photos and brand are yours',"Photos in the original become yours to add from your library. Your fonts, colors, and sign-off dress it when you click Start a campaign with it.",['note','go']),
]),
}
