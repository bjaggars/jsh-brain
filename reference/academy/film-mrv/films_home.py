"""MyRealtyVault campus · Homeowner path. Same format as films.py (see there). Captures in caph/.
Filmed as the film-set homeowner Jordan Avery on TEST, with no agent attached (the agentless homeowner)."""
PATH='Homeowner path'; CAP='caph'; PREFIX='Home_'
M=['','Module 1 · Your vault','Module 2 · Buying a home','Module 3 · Your documents','Module 4 · Selling and owning','Module 5 · Help, and your agent']
def L(m,title,file,beats,**k): return dict(module=M[m],title=title,file='Lesson_'+file,beats=beats,m=m,outro=('Your turn','Now try it in your vault','Then take the quick check to complete the lesson.'),**k)
def T(shot,cap,vo,pts=(),**k): return dict(talk=True,shot=shot,cap=cap,vo=vo,pts=list(pts),**k)
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
FILMS={
'h_tour':L(1,'Find your way around your vault','Find_your_way_around_your_vault',[
  B('home','This is your vault',"This is your vault. It keeps your homes, your search, and your documents in one place, and it is yours for life.",['title'],cam='top'),
  B('home','Pick your focus',"Tell it what you are doing right now: buying, selling, or looking after the home you own. The page changes to match.",['focus','selling','myhome']),
  B('home','Where you are',"The top card says where you are, in plain words, with one button for the next thing to do.",['where','open']),
  B('home2','Every tool is one tap away',"Scroll down for your tools: home search, documents, calculators, and more.",['search','docs','afford','mort']),
  B('home3','Guides and help',"Further down are a neighborhood check, a plain guide to how buying works, Ask MRV, your calendar, and a place to add your agent.",['hood','how','askmrv','cal','agent']),
  B('home','The bar at the bottom',"The bar at the bottom is always there: Home, Homes, Ask MRV, Documents, and More.",['nav_home','nav_homes','ask','nav_docs','more'],cam='bottom'),
  B('more','More holds the rest',"Tap More for your calendar, your profile, How To, and Sign out.",['profile','howto','signout']),
]),
'h_afford':L(2,'Work out what you can afford','Work_out_what_you_can_afford',[
  B('home2','Start with a number',"Buying starts with a number. From your vault, tap How much can I afford.",['afford'],click='afford',shot2='afford'),
  B('afford','Income, debts, and savings',"Enter your household income for the year, your monthly debt payments, and the cash you have for a down payment.",['income','debt','cash']),
  B('afford','A price you will be comfortable with',"It gives you a price and a monthly payment that keep your housing costs comfortable, not just the most a lender would approve.",[],cam=(0,330,443)),
  B('home2','Then check the true monthly cost',"Next, open the Mortgage calculator.",['mort'],click='mort',shot2='mort'),
  B('mort','Price, down payment, rate',"Enter a home price. Adjust the down payment, the rate, and the loan length if you need to.",['price'],cam='top'),
  B('mort','What you would pay each month',"It adds property tax and insurance, and shows what you would really pay each month.",[],cam='bottom'),
]),
'h_search':L(2,'Search for homes and save the ones you like','Search_and_save_homes',[
  B('home2','Open Home search',"From your vault, tap Home search.",['search'],click='search',shot2='search'),
  B('search','Say what you are looking for',"Enter your price range, beds and baths, where you want to live, and your must-haves.",['low','high','beds','baths','where','must']),
  B('search2','Pick a site and start',"Pick Zillow, Realtor dot com, or Redfin, and tap Start my search. The site opens with your filters already set.",['zillow','realtor','redfin','start']),
  B('search2','Save a home with its link',"When you find a home you like, copy its link, come back, and tap Already have a home's link.",['paste']),
  B('saved','Your saved homes',"Every home you save lands here, with its price and details.",['card1','card2']),
  B('rate','Rate it and add a note',"Rate each one: love it, like, maybe, or not for me. Add a note about what you liked and what bothered you.",['note']),
  B('saved','Your notes stay with the home',"Your rating and your note stay with the home. If you work with an agent, they will see exactly what you love, and why.",['card2']),
]),
'h_hood':L(2,'Check a neighborhood','Check_a_neighborhood',[
  B('home3','Open Check a neighborhood',"From your vault, tap Check a neighborhood.",['hood'],click='hood',shot2='hood'),
  B('hood','Check any address',"Before you fall for a house, check the address. Type it in and tap Check it.",['addr','go'],click='go',shot2='hood2'),
  B('hood2','Flood zone and insurance',"You get the flood zone, and what that means for insurance.",[],cam=(0,530,443)),
  B('hood3','Public schools nearby',"You see the public schools nearby, and how far away each one is.",[],cam=(0,140,443)),
  B('hood3','Buying rules in your state',"And you get your state's buying rules in plain words, so you know what to ask before you make an offer.",[],cam='bottom'),
  B('hood2','Save it with your take',"Rate the home or add a note, and it is saved with the rest of your homes.",[],cam=(0,300,443)),
]),
'h_docs':L(3,'Keep your documents in your vault','Keep_your_documents_in_your_vault',[
  B('home2','Open Documents',"From your vault, tap Documents. It is also on the bar at the bottom of every screen.",['docs'],click='docs',shot2='docs'),
  B('docs','Folders keep it tidy',"Your documents are sorted into folders, like insurance, income, and bank statements. You can add your own folder too.",['all','newf'],cam='top'),
  B('docs','Tap Add a document',"To add one, tap Add a document.",['add'],click='add',shot2='doc_add'),
  B('doc_add','Take a photo or choose a file',"Take a photo of the paper, or choose a file from your phone.",['photo','choose']),
  B('doc_add','Name it and pick a folder',"Say what it is, and pick the folder it belongs in.",['what','folder']),
  B('doc_add','Save to my vault',"Tap Save to my vault. It is private to you until you choose to share it.",['save'],click='save',shot2='doc_saved'),
  B('doc_saved','It is in your vault',"The document is in its folder, marked Private. From here you can move it, share it, or delete it.",['row']),
]),
'h_lender':L(3,'Send documents to anyone who needs them','Send_documents_to_anyone_who_needs_them',[
  B('sd_docs','Find the document and tap Share',"Your lender, your title company, your insurance agent. Sooner or later, someone needs one of your documents. In Documents, find it and tap Share.",['row','share'],click='share',shot2='sd_menu'),
  B('sd_menu','Choose who it is for',"Choose who it is for: your agent, your lender or bank, the title company, your insurance agent, or someone else.",['agent','lender','title','ins','other']),
  B('sd_menu','Tap the title company',"This policy is for the closing, so tap With the title company.",['title'],click='title',shot2='sd_sheet'),
  B('sd_sheet','Say who gets it',"Enter their name and their email.",['name','email']),
  B('sd_sheet','Choose how long the link lasts',"Choose how long the link lasts. You can stop it sooner, at any time.",['days','until']),
  B('sd_sheet','Send secure link',"Add a note if you like, then tap Send secure link.",['note','send'],click='send',shot2='sd_after'),
  B('sd_after','Your document never leaves your vault',"Your document is not emailed as an attachment. It stays in your vault, and they get a read-only link to it. They can open it and save a copy, and they cannot change anything.",['row']),
  B('sd_links','See who has it, and stop it',"Tap More, then Share documents, to see every link you have sent, and whether it has been opened. Stop a link, and it stops working right away.",['who']),
]),
'h_sell':L(4,'Thinking of selling','Thinking_of_selling',[
  B('home','Switch your focus to Selling',"If you are thinking of selling, tap Selling at the top of your vault.",['selling'],click='selling',shot2='sell'),
  B('sell','Where you are, for selling',"Your vault switches to selling. The top card says where you are, with one button for the next thing to do.",['where']),
  B('sell2','Know your number before you list',"The selling tools start with what your home is worth, and a free price opinion from a local agent.",['worth','opinion']),
  B('sell2','What will I walk away with?',"Tap What will I walk away with.",['walk'],click='walk',shot2='walk'),
  B('walk','Price, commission, payoff',"Enter the sale price, the commission, and what you still owe on your mortgage.",['price','comm','payoff']),
  B('walk2','What you keep',"It takes off commission, transfer tax, title costs, and your payoff, and shows what you walk away with. Lines marked estimate are rough figures, not a quote.",['est','note']),
  B('sell2','Offers, repairs, disclosures',"You can also compare offers side by side, get your home ready, and see what your state requires you to disclose.",['offers','ready','disc']),
]),
'h_own':L(4,'Your home and its records','Your_home_and_its_records',[
  B('home','Switch your focus to My home',"Already own your home? Tap My home at the top of your vault.",['myhome'],click='myhome',shot2='own'),
  B('own','Everything about your home',"Your vault switches to the home you own. The top card says where you are, and what needs doing this season.",['where']),
  B('own2','Open the home you own',"Tap The home you own to see your home on file, or to add one.",['myhome'],click='myhome',shot2='myhome2'),
  B('myhome2','Your home is on file',"Your home is on file, with its address, when you bought it, and what you paid. Keep its closing papers, insurance, warranties, and tax bills together in Documents.",['addr']),
  B('own2','Taxes, insurance, maintenance',"Your home's tools cover property taxes and homestead, insurance and warranties, and home maintenance.",['tax','ins','maint']),
  B('tax','Property taxes in plain words',"Property taxes explains exemptions you may be missing, how much your bill can rise, and when it is due.",[],cam=(0,330,443)),
  B('maint','A simple care schedule',"Home maintenance gives you a simple schedule: every few months, every season, and every year.",[],cam=(0,330,443)),
]),
'h_ask':L(5,'Ask MRV','Ask_MRV',[
  B('home','Tap Ask MRV',"Ask MRV is your virtual agent. Tap the round button in the middle of the bar, on any screen.",['ask'],click='ask',shot2='ask',cam='bottom'),
  B('ask','Ask anything',"Ask anything about buying, selling, or owning. Type your own question, or tap one of the starters.",['q1','q2']),
  B('ask','It knows your search and your homes',"Let's ask which saved home it would go with, and why.",['q2'],click='q2',shot2='ask2'),
  B('ask2','An answer about your homes',"The answer is about your homes. It used the rating and the note you saved, and it tells you what it would do, and why.",[],cam=(0,130,443)),
  B('ask3','And what to do next',"Then it suggests your next steps.",[],cam=(0,330,443)),
  B('ask','Stuck? Tell the team',"The buttons at the bottom show you how to do something, report a problem, or reach the MyRealtyVault team.",['how','report','team']),
]),
'h_cal':L(5,'Keep your dates on My calendar','Keep_your_dates_on_My_calendar',[
  B('home3','Open My calendar',"From your vault, tap My calendar. It is also under More.",['cal'],click='cal',shot2='cal'),
  B('cal','Tap Add to my calendar',"To add your own plans, tap Add to my calendar.",['add'],click='add',shot2='cal1'),
  B('cal1','What, when, and where',"Choose what it is, like a home tour. Add a title, the day, the time, and the address.",['kind','what','date','time','addr']),
  B('cal1','Save',"Tap Save.",['save'],click='save',shot2='cal2'),
  B('cal2','It is on your calendar',"It is on your calendar. When your agent books a showing, or a deadline is set, it lands here too.",['row']),
  B('cal','On your phone too',"Tap Add to my phone's calendar to see everything alongside the rest of your life.",['phone']),
]),
'h_agent':L(5,'Add your agent','Add_your_agent',[
  B('home3','Open Add your agent',"Working with an agent? From your vault, tap Add your agent.",['agent'],click='agent',shot2='agent'),
  B('agent','Their name, email, and phone',"Enter their name, email, and phone.",['name','email','phone']),
  B('agent','You choose what they see',"You choose what they see: your saved homes and notes, your search, and the documents you mark as shared.",['c1','c2','c3']),
  B('agent','Tap Add my agent',"Tap Add my agent. If they are on MyRealtyVault, they get your request right away. If not, they are invited, free.",['note','add']),
  B('saved','They see what you love, and why',"From then on, your agent sees the homes you rated and the notes you wrote, so they know what you are looking for.",['card2']),
]),
}
def I(m,title,beats): return dict(kind='intro',module=M[m],title=title,file=f'Module{m}_Intro',beats=beats,m=m,outro=('Up next',"Let's go step by step",'Each lesson shows one job, tap by tap.'))
FILMS.update({
'h_intro1':I(1,'Your vault',[
  T('home','One place for your home life',"Welcome to MyRealtyVault. Your vault keeps every home, every search, and every document in one place, for life.",['Buying, selling, or owning','Free, with or without an agent']),
  T('home2','Every tool, one tap away',"In this module you will find your way around: your focus, the card that says where you are, your tools, and the bar at the bottom.",['Where you are, in plain words','Home, Homes, Ask MRV, Documents, More']),
]),
'h_intro2':I(2,'Buying a home',[
  T('afford','Know your number first',"This module is about buying. You start by working out what you can comfortably afford.",['A comfortable price, not the lender’s maximum','The true monthly cost']),
  T('rate_done','Search, save, decide',"Then you search for homes, save the ones you like, and rate them with your own notes.",['Search on the sites you already use','Love it, like, maybe, not for me']),
  T('hood3','Check before you fall for it',"And you check any address for its flood zone, insurance, nearby public schools, and your state's buying rules.",['Flood zone and insurance','Public schools nearby']),
]),
'h_intro3':I(3,'Your documents',[
  T('doc_saved','Private until you share',"This module is about your documents. Pay stubs, statements, contracts: they stay private until you choose to share.",['Snap a photo or choose a file','Folders keep it tidy']),
  T('sd_menu','Send them to anyone, securely',"You will send anyone who needs them, your lender, your title company, or your insurance agent, exactly the documents they ask for, in one secure link that expires.",['Lender, title, insurance, your agent','See when it is opened','Stop a link any time']),
]),
'h_intro4':I(4,'Selling and owning',[
  T('walk','Selling: know what you keep',"This module covers selling, and looking after the home you own. If you sell, you will see what you walk away with.",['Price, commission, payoff','Compare offers side by side']),
  T('myhome2','Owning: your home’s records',"If you own, you will add your home and keep its records together.",['Closing papers, insurance, warranties','Property taxes and homestead','A simple maintenance schedule']),
]),
'h_intro5':I(5,'Help, and your agent',[
  T('ask2','A virtual agent in your pocket',"The last module is about help. Ask MRV knows your search and your homes, and tells you what it would do.",['Ask anything, any time']),
  T('agent','Bring your agent in when you are ready',"And when you work with an agent, you choose exactly what they see.",['Your saved homes and notes','Your search','Only the documents you mark shared']),
  T('cal2','Every date in one place',"You will also keep your tours and deadlines on one calendar.",['Your plans, and your agent’s showings']),
]),
'h_overview':dict(kind='overview',module='Start here',title='MyRealtyVault for homeowners',sub='Your homes, your search, your documents. One vault, for life.',file='Overview',m=0,
  outro=('MyRealtyVault','Every home. Every deal. One vault.','Start with Module 1: your vault.'),beats=[
  T('home','Your vault, for life',"MyRealtyVault is your vault for everything about your home. Buying, selling, or owning, it is free to use, with or without an agent.",['Buying','Selling','Owning'],kicker='MyRealtyVault · Homeowner path'),
  T('home2','It shows you where you are',"The top of your vault says where you are in plain words, with one button for the next thing to do. Guides explain how buying, selling, and owning work.",['Where you are, and what is next','How buying, selling and owning work'],kicker='Your vault'),
  T('afford','Know your number',"If you are buying, start by knowing what you can comfortably afford, and what a home really costs each month.",['What can I afford?','Mortgage calculator'],kicker='Buying'),
  T('rate_done','Save the homes you love',"Search on the sites you already use, save the homes you like, and rate them with your own notes.",['Rate and add notes','Check any neighborhood'],kicker='Buying'),
  T('sd_menu','Send documents to anyone who needs them',"When someone needs your documents, send them straight from your vault. Your lender, your title company, your insurance company, your agent, or anyone else.",['Lender, title, insurance, your agent','Only the documents you choose'],kicker='Documents'),
  T('sd_links','A secure space for your documents',"Your vault is a secure space. Your documents are never emailed around as attachments. They stay in your vault, and each person gets a read-only link that expires, and that you can turn off at any time.",['Never sent as email attachments','Read-only links that expire','Stop a link any time'],kicker='Security'),
  T('walk','Selling or owning',"If you are selling, see what you would walk away with. If you own, keep your home's records, taxes, and upkeep in one place.",['What will I walk away with?','Your home and its records'],kicker='Selling and owning'),
  T('ask2','Help whenever you want it',"And whenever you have a question, ask MRV. It knows your search and your homes.",['Your virtual agent','Add your own agent any time'],kicker='Help'),
]),
'h_wrap':dict(kind='wrap',module='Homeowner path complete',title='Your vault is ready',file='Path_WrapUp',m=6,
  outro=('Congratulations!','You have finished the Homeowner path','Your vault is yours for life. Open it whenever you need it.'),beats=[
  T('home','Congratulations!',"Congratulations! You have finished the MyRealtyVault Homeowner path.",['Your vault, and where you are','Buying with a clear number','Documents, sent securely','Selling and owning'],kicker='Homeowner path complete',confetti=True),
  T('home','Your next step is waiting',"Open your vault, read where you are, and tap the button on the top card. Your vault will be here for every home that follows.",['Open your vault','Tap the button on the top card'],kicker='What to do now',confetti=True),
]),
})
