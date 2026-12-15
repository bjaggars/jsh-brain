"""MyRealtyVault campus · lessons added 12/14/26 after the R32 re-shoot. Same format as films_home.py. Captures in capc/."""
PATH='Homeowner path'; CAP='capc'; PREFIX='Home_'
def B(shot,cap,vo,hl=(),**k): return dict(shot=shot,cap=cap,vo=vo,hl=list(hl),**k)
FILMS={
'h_signin':dict(module='Module 5 · Help, and your agent',title='Sign in, and sign out',file='Lesson_Sign_in_and_sign_out',m=5,outro=('Your turn','Now try it in your vault','Then take the quick check to complete the lesson.'),beats=[
  B('si0','Sign in to your vault',"To open your vault, enter your email and your password, and tap Sign in.",['email','pw','go']),
  B('si1','No password? Get a link',"No password yet? Enter your email, then tap Email me a sign-in link. A link arrives by email, and one tap signs you in.",['msg']),
  B('si2','If it does not match',"If it says the email and password don't match, check them and try again, or tap Forgot password to set a new one.",['msg','forgot']),
  B('so_more','Sign out is under More',"To sign out, tap More, then Sign out. It signs out the device you are holding. Your other devices stay signed in.",['signout']),
  B('so_prof','Sign out everywhere',"Lost a phone, or used a computer that isn't yours? Open Profile and tap Sign out everywhere. It ends your sign-in on every device, and you sign in again afterwards.",['everywhere']),
]),
}
