"""MyRealtyVault campus · Wendy's requests, phone-size (recorded 2026-12-16 on the Harbor & Oak film set, TEST). Optional lessons.
Same format as films_agent2.py. Captures in capw/. Stand-in data only."""
PATH='Agent path'; CAP='capw'; PREFIX=''
M={2:'Module 2 · Clients',3:'Module 3 · Buyers',4:'Module 4 · Listings',6:'Module 6 · Closings and documents',7:'Module 7 · Marketing',8:'Module 8 · Your office',9:'Module 9 · Run a brokerage'}
def L(m,title,file,beats,**k): return dict(module=M[m],title=title,file='Lesson_'+file,beats=beats,m=m,**k)
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
FILMS={
'w_testi':L(2,'Ask a client for a testimonial','Ask_for_a_testimonial',[
  B('wt_card','Tap Testimonial',"On a client's card, tap Testimonial.",['chip'],click='chip',shot2='wt_open'),
  B('wt_open','Request a testimonial',"Tap Request a testimonial. It creates a private link for this client.",['req'],click='req',shot2='wt_link'),
  B('wt_link','Send the link',"Copy the link, or tap Text it or Email it to send it from your own phone. The card shows you are waiting on their words.",['link','copy','text','email','wait']),
  B('wt_client','What your client sees',"Your client opens the link with no login. They pick the stars, write a sentence or two, add their name, and tap Send it.",['head','stars','words','name','send']),
  B('wt_back','It lands on the card',"Their words and stars land on the client's card, under Testimonials.",['t']),
]),
'w_follow':L(2,'Set how often to follow up','Set_how_often_to_follow_up',[
  B('wc_card','Tap the pencil',"Each client has a follow-up rhythm. To change it, open the card and tap the pencil.",['edit'],click='edit',shot2='wf_edit'),
  B('wf_edit','Follow up every',"Find Follow up every. Left blank, the rhythm follows the temperature: this hot client is due every three days.",['fu','days','hint']),
  B('wf_seven','Type your own number',"Type your own number of days, and tap Save. Your Today screen reminds you to reach out when that many days pass.",['days']),
]),
'w_house':L(2,'Put a couple on one card','Put_a_couple_on_one_card',[
  B('wh_kind','One person, household, or business',"A card can be one person, a household, or a business or trust. Open the card, tap the pencil, and tap Household.",['one','house','biz'],click='house',shot2='wh_add'),
  B('wh_add','Add the second person',"Tap Add a person to this card. Type their name, email, and phone, and tap Add.",['name','email','add']),
  B('wh_added','One card, same file',"Both people share one card: the same emails, the same texts, and the same file. Each can have their own vault. Make primary chooses who messages are addressed to.",['note','p2','v','mk']),
]),
'w_merge':L(2,'Merge a duplicate client','Merge_a_duplicate_client',[
  B('wm_dups','Two cards, one person',"Sometimes one person ends up in your book twice. Open the card you want to keep, and tap the pencil.",['a','b']),
  B('wm_btn','Tap Merge',"Tap Merge.",['merge'],click='merge',shot2='wm_search'),
  B('wm_search','Find the duplicate',"Search for the duplicate by name, email, or phone, and tap it.",['q','hit'],click='hit',shot2='wm_pick'),
  B('wm_pick','Keep this card',"Check the names. Every text, note, form, and deal from both cards stays. A merge cannot be undone. Tap Merge, keep this card.",['what','go','other']),
  B('wm_one','One card remains',"One card remains, with the full history from both.",['row']),
]),
'w_reverse':L(4,'Reach the agents for your listing','Reach_the_agents_for_your_listing',[
  B('wr_list','Tap Agents on the listing',"Open a listing and tap Agents. You get two lists of agents to tell about this home.",['agents'],click='agents',shot2='wr_closed'),
  B('wr_closed','Sell homes like this',"The first list is buyer's agents who closed homes like this one nearby in the last twelve months. It comes from Stellar and refreshes every day.",['t1','why','r1','d1']),
  B('wr_rp','Reverse prospecting',"The second list is reverse prospecting. In Stellar, open the listing's Reverse Prospecting report. Paste the table here, or add screenshots, and tap Read the report.",['t2','how','paste','shots','read']),
  B('wr_rows','Every agent, read for you',"Every agent on the report is read for you: name, office, email, phone, and how many saved searches your listing matches. Add all to my agents saves them in your book.",['r1','m1','add']),
  B('wr_rows','Select, then email',"Tap Select all, or check the agents you want, and tap Email selected.",['all','email'],click='email',shot2='wr_mail'),
  B('wr_mail','One personal email each',"The message is written for you, and you can change any word. Each agent gets their own email with their first name, and replies come to you. If sending is not turned on yet, the screen says so, and your list and message stay ready.",['head','msg','first','off','send']),
]),
'w_year':L(8,'Your Year in Review','Your_Year_in_Review',[
  B('wy_reports','Open Your year',"In Office, tap Reports, then Your year.",['year'],click='year',shot2='wy_top'),
  B('wy_top','The last twelve months',"The top shows your last twelve months: closed deals, sold and bought, total volume, estimated commission, average price, and average days to close. Below is your closed volume month by month.",['deals','split','vol','gci','avg','days','chart']),
  B('wy_gci','Commission by quarter',"Next is estimated commission by quarter. It uses a set rate per side, so your actual splits will vary.",['q','note']),
  B('wy_pipe','Looking ahead',"Pipeline revenue value looks ahead: what is committed, what is in play, and what is listed with no offer yet.",['h','vol','proj','com','listed']),
  B('wy_lost','Lessons and receipts',"The ones that got away keeps your notes on deals you lost. Closed this year lists every closing behind the numbers.",['h','why','rec']),
]),
'w_import':L(2,'Import your whole book','Import_your_whole_book',[
  B('wi_clients','Tap Import',"To bring your whole book in at once, open Clients and tap Import.",['imp'],click='imp',shot2='wi_start'),
  B('wi_start','Export a CSV first',"First export your contacts as a C S V file from Google Contacts, Outlook, or your old C R M. Then tap Choose C S V file.",['how','pick'],click='pick',shot2='wi_map'),
  B('wi_map','Check the columns',"The columns match themselves up: first name, last name, email, phone. Fix any that guessed wrong by picking the right column.",['file','f1','f2','f3','f4']),
  B('wi_ready','Nothing gets dropped',"Columns with no match are carried into each person's notes. The count shows how many new contacts will be added, and who. Nothing is added until you tap Import.",['carry','n','who','go']),
]),
'w_agents':L(2,'Keep other agents in your book','Keep_other_agents_in_your_book',[
  B('wa_book','Tap Agents',"Other agents and referral partners live in your book too. In Your book, tap Agents.",['ag'],click='ag',shot2='wa_list'),
  B('wa_list','Your agents',"Each agent shows their office. Tap one to open their card.",['row','sub'],click='row',shot2='wa_card'),
  B('wa_card','Deals together',"An agent's card works like a client's: email, text, call, and notes. Deals together keeps your history with them. Choose what happened, and tap Log deal.",['chip','deals','log']),
  B('wa_edit','Make any card an agent',"To turn any card into an agent, tap the pencil, tap Realtor or referral partner, and save.",['rp']),
]),
'w_land':L(3,'Buyers for land or a rental','Buyers_for_land_or_a_rental',[
  B('wl_deals','Start a buyer',"Not every buyer wants a house. In Deals, tap Start a buyer.",['start'],click='start',shot2='wl_types'),
  B('wl_types','Choose what they want',"Add their name. Under Looking for, choose a home type, Land or lot, or Rental for a lease.",['h','land','rent']),
  B('wl_land','Land: set the acres',"For land, tap Land or lot, and set the smallest lot in acres and the top of the budget.",['lot','max']),
  B('wl_create','Areas and must-haves',"Add the areas and any must-haves, and tap Create buyer profile.",['areas','must','go'],click='go',shot2='wl_profile'),
  B('wl_profile','Search and watch',"The profile opens. Tap Search the M L S to find matches, or suggest one by hand. Their saved search is watched for new listings. For a rental, the number is the monthly rent.",['mls','sug','watch']),
]),
'w_sky':L(8,'Connect SkySlope','Connect_SkySlope',[
  B('wk_prof','Open Connections',"If your office uses SkySlope, connect it once. In Office, open Profile, then Connections.",['conn'],click='conn',shot2='wk_sky0'),
  B('wk_sky0','Tap Connect it',"Find Using SkySlope, and tap Connect it.",['line','go'],click='go',shot2='wk_sky1'),
  B('wk_sky1','Paste your two keys',"In SkySlope, tap your name, then My Account, then Integrations, and generate a new key. Paste both halves here and tap Connect. They go straight to a locked vault and never show again.",['how','key','sec','go']),
  B('wk_sky2','Your files come across',"Your SkySlope files come across. The note tells you how many were merged with deals you already have, how many were imported as new, and how many need your eye. Tap Sync now any time.",['ok','note','sync']),
  B('wk_sky3','Needs your eye',"When the sync is not sure about a file, it leaves it for you. Say it is the same deal as one of yours, import it as a new deal, or skip it.",['eye','file','same','imp','skip']),
]),
'w_outlook':L(8,'Send from your own Outlook','Send_from_your_own_Outlook',[
  B('wk_prof','Open Connections',"You can send client emails from your own Outlook mailbox. In Office, open Profile, then Connections.",['conn'],click='conn',shot2='wo_off'),
  B('wo_off','Connect your mailbox',"Under Send from your Outlook, tap Connect your mailbox, and sign in to Microsoft once.",['h','why','go']),
  B('wo_on','Connected',"When it is connected, the screen shows your address. Emails you send to one client leave from your own mailbox, show in your Sent folder, and replies thread like any conversation.",['h','ok','off']),
  B('wo_mail','Every email says how it sends',"When you write a client an email, the line at the bottom tells you it sends from your Outlook. Marketing campaigns keep sending through MyRealtyVault, so your mailbox stays protected.",['pipe','send']),
]),
'w_deadlines':L(6,'Pull deadlines from a contract','Pull_deadlines_from_a_contract',[
  B('we_list','Tap Deadlines',"When a contract is signed, let the vault read the dates for you. Open the deal and tap Deadlines.",['dl'],click='dl',shot2='we_empty'),
  B('we_doc','Pick the contract',"Pick the contract from the deal's documents, or upload the P D F right here. Then tap Read contract, find deadlines.",['doc','read'],click='read',shot2='we_found'),
  B('we_found','Check every date',"It lists each deadline it found, with the date and the words from the contract it came from. You are the authority: fix any name or date, and uncheck anything you do not want.",['warn','c1','d1','q1','conf']),
  B('we_found','Save checked deadlines',"Tap Save checked deadlines.",['save'],click='save',shot2='we_saved'),
  B('we_saved','On your calendar',"The deadlines are saved on the deal and on your Calendar with their due dates. Check one off when it is done, or tap Add a deadline myself for one the contract does not spell out.",['r1','r2','r3','r4','mine']),
]),
'w_handoff':L(9,'When an agent leaves: hand off their book','Hand_off_an_agents_book',[
  B('wd_roster','Tap the agent',"When an agent leaves your office, their clients should not leave with them. In Your office, tap the agent on the roster.",['row'],click='row',shot2='wd_open'),
  B('wd_open','Tap Deactivate',"You see their listings, deals under contract, leads, and how many contacts they hold. Tap Deactivate.",['detail','off'],click='off',shot2='wd_hand'),
  B('wd_hand','Hand off the book first',"Before the seat goes dark, the book has to land somewhere. Choose who takes their contacts, listings, deals, and open tasks.",['panel','to']),
  B('wd_hand','Hand off and deactivate',"Tap Hand off and deactivate. Their login ends right away, history keeps their name on every record, and the seat is free for your next agent.",['go','note','keep']),
]),
'w_voice':L(8,'Run your day by voice','Run_your_day_by_voice',[
  B('wv_today','Tap the mic',"Your assistant is one tap away on every screen. Tap the mic.",['mic'],click='mic',shot2='wv_listen'),
  B('wv_listen','Talk, or type',"It starts listening right away. Just talk, and it sends when you stop. In a quiet room, type the same words in the box below.",['state','hint','type']),
  B('wv_q1','Ask a question',"Ask it anything about your day, such as: what do I need to do today?",['type'],shot2='wv_a1'),
  B('wv_a1','It answers from your book',"It answers from your own book, out loud and on screen: who needs you, and why.",['ans']),
  B('wv_q2','Give it a job',"Give it a job the same way. Add a note for a client, create a task, or draft an email or a text.",['type'],shot2='wv_confirm'),
  B('wv_confirm','It reads it back first',"Before it changes anything, it reads the job back. Say yes or tap Do it. If it heard you wrong, just say it again.",['read','fix','go','no']),
  B('wv_note','Done, and in their History',"The client's card opens, and the note is saved in their History as a voice note.",['h','n','body']),
]),
}
