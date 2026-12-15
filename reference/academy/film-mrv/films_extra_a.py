"""MyRealtyVault campus · Agent lessons added 12/14/26 after the R32 re-shoot. Captures in capa/. MLS results are film-set listings (MLS_FAKE=1), never real MLS data."""
PATH='Agent path'; CAP='capa'; PREFIX=''
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
FILMS={
'a_mls':dict(module='Module 3 · Buyers',title='Search the MLS for your buyer',file='Lesson_Search_the_MLS_for_your_buyer',m=3,beats=[
  B('mls_bp','Tap Search the MLS',"On a buyer's profile, under Matches, tap Search the MLS.",['mls'],click='mls',shot2='mls0'),
  B('mls0','It starts from the search brief',"The search starts from your buyer's search brief: budget, beds, and baths. Change anything you like, or tap Reset to profile.",['seed','bmin','bmax','beds','baths']),
  B('mls1','Areas and must-haves, then Search',"Add areas, must-haves, and dealbreakers, and tap Search.",['areas','must','go'],click='go',shot2='mls2'),
  B('mls2','Homes that fit',"Each result shows the price, beds, baths, size, the MLS number, and the brokerage that listed it.",['r1','court']),
  B('mls2','Tap Suggest',"Tap Suggest to add a home to your buyer's matches. Nothing goes to your buyer until you send the list.",['suggest']),
  B('mls3','Save the criteria',"Happy with the search? Tap Save these criteria to the buyer's profile, and it is ready for next time.",['save']),
]),
}
