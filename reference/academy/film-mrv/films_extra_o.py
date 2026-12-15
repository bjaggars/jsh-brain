"""MyRealtyVault campus · Agent path Module 9, Run a brokerage (added 12/14/26). Filmed on the made-up TEST office Magnolia Park Realty, signed in as its broker Nina Calloway. Captures in capo/."""
PATH='Agent path'; CAP='capo'; PREFIX=''
M9='Module 9 · Run a brokerage'
def T(shot,cap,vo,pts=(),**k): return dict(talk=True,shot=shot,cap=cap,vo=vo,pts=list(pts),**k)
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
def L(title,file,beats): return dict(module=M9,title=title,file='Lesson_'+file,beats=beats,m=9)
FILMS={
'o_start':L('Start your brokerage','Start_your_brokerage',[
  B('o_needs','Run a brokerage?',"If agents work under you, turn your workspace into an office. Open Needs you, and tap Run a brokerage.",['run'],click='run',shot2='o_start'),
  B('o_start','Name it, and start',"Type your brokerage name, and tap Start your brokerage. You get a roster, shared templates, and office-wide reporting.",['name','go'],click='go',shot2='o_setup'),
  B('o_setup','Five setup steps',"Setup has five steps, and your name is already done. Skip anything: the defaults are safe, and you can change them in Office at any time.",['done','skip']),
  B('o_setup','Set your office standards',"Office standards decide when a deal is flagged for you: deadlines coming up, agreements ending, leads nobody has touched, and agents gone quiet.",['std','keep']),
  B('o_setup2','Templates and sharing',"Choose whether agents can save their own email designs, and whether they can share them to the office.",['pt','share']),
  B('o_setup2','Then invite your agents',"The last step is to invite your agents. Tap Go to Add agent.",['invite','go']),
]),
'o_agents':L('Add your agents','Add_your_agents',[
  B('o_office','Open Brokerage office',"In Office, tap Brokerage office.",['bo'],click='bo',shot2='o_panel'),
  B('o_panel','Open Your office',"Tap Your office. It holds your agents, seats, and invites.",['office'],click='office',shot2='o_roster'),
  B('o_roster','Seats',"The top shows how many seats are taken. Tap Add agent.",['seats','add'],click='add',shot2='o_add'),
  B('o_add','Name, email, and role',"Enter the agent's name and email. Choose Agent, or Admin for someone who should see the whole office. Then tap Send invite.",['name','email','role','send'],click='send',shot2='o_added'),
  B('o_added','An invite takes a seat',"The invite goes out by email, and the seat count goes up right away. An invited agent holds a seat even before they sign in.",['seats']),
  B('o_list','Your roster',"The roster lists everyone, with their status. Invited means they have not signed in yet.",['jenna','inv','taken']),
]),
'o_office':L('Read your office','Read_your_office',[
  B('o_added','The office at a glance',"Your office opens with five numbers: active listings, deals under contract, closed this year, leads in the last thirty days, and what needs the broker.",['t1','t2','t3','t4','t5']) ,
  B('o_prod','Production by agent',"Production by agent shows each agent's listings, pending and closed deals, volume, and touches. Tap an agent's name to see only theirs, or download it.",['head','whole','csv']),
  B('o_needsb','Needs the broker',"Needs the broker lists what is waiting on you this week, by the standards you set. Tap Tune to change them.",['watch','tune']),
  B('o_reports','Open a report',"At the bottom, open a report: production, pipeline, activity, or deadlines.",['r1','r2','r3','r4']),
]),
'intro9':dict(kind='intro',module=M9,title='Run a brokerage',file='Module9_Intro',m=9,outro=('Up next',"Let's go step by step",'Each lesson shows one job, tap by tap.'),beats=[
  T('o_start','From one agent to an office',"This module is for brokers. If agents work under you, your workspace becomes an office in one step.",['Name it, and start','Safe defaults; skip anything']),
  T('o_list','Seats and invites',"You will add your agents, and see who has signed in.",['An invite takes a seat','Agent, or Admin']),
  T('o_prod','See the whole office',"And you will read the office: production by agent, your pipeline, and what needs the broker.",['Five numbers at the top','Reports you can download']),
]),
}
