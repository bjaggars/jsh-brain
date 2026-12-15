"""MyRealtyVault campus · lessons added 12/14/26 after the R32 re-shoot. Same format as films_home.py. Captures in capc/."""
PATH='Homeowner path'; CAP='capc'; PREFIX='Home_'
M6='Module 6 · Working with your agent'; OUT=('Your turn','Now try it in your vault','Then take the quick check to complete the lesson.')
def T(shot,cap,vo,pts=(),**k): return dict(talk=True,shot=shot,cap=cap,vo=vo,pts=list(pts),**k)
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
FILMS={
'h_signin':dict(module='Module 5 · Help, and your agent',title='Sign in, and sign out',file='Lesson_Sign_in_and_sign_out',m=5,outro=('Your turn','Now try it in your vault','Then take the quick check to complete the lesson.'),beats=[
  B('si0','Sign in to your vault',"To open your vault, enter your email and your password, and tap Sign in.",['email','pw','go']),
  B('si1','No password? Get a link',"No password yet? Enter your email, then tap Email me a sign-in link. A link arrives by email, and one tap signs you in.",['msg']),
  B('si2','If it does not match',"If it says the email and password don't match, check them and try again, or tap Forgot password to set a new one.",['msg','forgot']),
  B('so_more','Sign out is under More',"To sign out, tap More, then Sign out. It signs out the device you are holding. Your other devices stay signed in.",['signout']),
  B('so_prof','Sign out everywhere',"Lost a phone, or used a computer that isn't yours? Open Profile and tap Sign out everywhere. It ends your sign-in on every device, and you sign in again afterwards.",['everywhere']),
]),

'c_home':dict(module=M6,title='See what is coming up',file='Lesson_See_what_is_coming_up',m=6,outro=OUT,beats=[
  B('c_home','Your vault, with your agent',"When you work with an agent, your vault shows the search or the sale you share with them.",['search']),
  B('c_home','Coming up',"The top card leads with what is coming up in the next week: your next showing, appointment, or deadline.",['coming','what']),
  B('c_more','Open My calendar',"For the full list, tap More, then My calendar.",['cal'],click='cal',shot2='c_cal'),
  B('c_cal','Your agent books it, you see it',"When your agent books a showing, it lands here, with the day and the time.",['day','row']),
  B('c_cal','On your phone too',"Tap Add to my phone's calendar to keep these dates beside the rest of your life.",['phone']),
]),
'c_docs':dict(module=M6,title='Documents you share with your agent',file='Lesson_Documents_you_share_with_your_agent',m=6,outro=OUT,beats=[
  B('c_docs','Files from your agent',"A file your agent adds to your vault says from your agent, and Shared with your agent. Your own files stay private until you share them.",['row']),
  B('c_links','Links your agent sent',"If your agent sends someone a link to one of your documents, like the title company, it is listed under Links your agent sent.",['links','lead']),
  B('c_links','Who has it',"You see who got it, whether they have opened it, and when the link ends.",['who']),
  B('c_links','Stop any link',"It is your document. Tap Stop, and that link stops working right away. Your agent sees that you stopped it.",['stop']),
]),
'c_sale':dict(module=M6,title='Follow your sale',file='Lesson_Follow_your_sale',m=6,outro=OUT,beats=[
  B('s_home','Your sale is under way',"When your agent lists your home, your vault says your sale is under way. Tap Open my sale, or My sale on the bar at the bottom.",['where','open','nav']),
  B('s_top','Your home as the world sees it',"The top shows your list price, days on market, views this week, and showings. Your agent keeps it current.",['price','dom','views','show']),
  B('s_act','What is happening',"Showings, open houses, and offers land here as they happen.",['showings','offers']),
  B('s_net','Net proceeds',"Net proceeds takes commission, transfer tax, title, and other closing costs off the price, so you see what is left before any mortgage payoff.",['comm','tax','title','total']),
  B('s_net','Estimates, until your agent types them',"Lines marked estimate are rough figures for your state, not a quote. They stay estimates until your agent types the real numbers.",['note']),
  B('s_team','Your team',"At the bottom is your team: your agent, with one tap to call or email, and the lender or title company they recommend.",['ava']),
]),
'c_intro':dict(kind='intro',module=M6,title='Working with your agent',file='Module6_Intro',m=6,outro=('Up next',"Let's go step by step",'Each lesson shows one job, tap by tap.'),beats=[
  T('c_home','One vault, shared with your agent',"This module is for when you work with an agent. Your vault shows what is coming up, without a phone call.",['Your next showing, appointment or deadline','On your calendar automatically']),
  T('c_links','You stay in control of your documents',"You will see every link your agent sends of your documents, and stop any of them.",['Who got it, opened or not','Stop any link']),
  T('s_net','Follow your sale',"And if you are selling, you will follow your sale, and see what you are likely to walk away with.",['Price, views and showings','Net proceeds, with estimates marked']),
]),
}
