# a second line under the titles that did not have one. his own lines are never in here
import re
J={
'You survived the run':'You counted them. You are a runner now. I do not make the rules.',
'That was everything':'There is nothing left. Go outside.',
'It is 4:71':'It has always been 4:71.',
'It will not come off':'Neither will the respect.',
'10,000,000 calories':'Tomorrow is a salad.',
'You found the golden basketball!':'It was on a roof. At a school. For years.',
'Back you go.':'Somebody heard that.',
'Count to five':'Everybody else is counting to four.',
'The Milky Way':'Poncho has eaten some of it.',
'You helped him up.':'',
'Water break':'It counts as stretching.',
'Big ball':'Bigger ball. Same problems.',
'Moon ball':'It will be down in a minute.',
'Tiny ball':'Good luck.',
'Deal again':'Nobody saw that hand.',
'Nobody can ever know':'Everybody already knows.',
'Everyone gets a tank':'This was not thought through.',
'More cars':'There were already enough cars.',
'Snow':'In Texas. Nobody is going to work.',
'Turn it up':'The neighbors know every word.',
'Fast now':'Your heart can type.',
'Movie night':'Somebody is asleep already.',
'5, 6, 7, 8':'Nobody ever explains 1 through 4.',
'Through the roof':'Osvaldo did say.',
'Somebody is using that':'They have been in there a while.',
'Great talk':'Nobody said anything. It was perfect.',
'That costs $30':'You have opinions, not $30.',
'Four people is the most':'It is a house, not a festival.',
'Too late to knock':'It is only a visit if they are awake.',
'It is full':'Of what is none of your business.',
'That does not fit there':'You can hold it there. It still does not fit.',
'You did nothing, perfectly':'It is harder than it looks.',
'That is a lot of crying':'Nimbus feels nothing.',
'Get the lights on your way out':'You only have to do it once.',
'You won':'The Chairman is already changing the rules.',
'Come up!':'It is open. It is always open.',
'Dinner and a movie':'The movie is whatever finishes loading.',
'Turn the lights off':'',
}
def go(s):
    n=0
    for k,v in J.items():
        if not v: continue
        a=k.replace("'","\\'")
        for x in ("ban('%s','',"%a,"ban('%s')"%a):
            c=s.count(x)
            if c: s=s.replace(x,"ban('%s','%s'%s"%(a,v,',' if x.endswith(',') else ')'));n+=c;break
        else: print('no joke home:',k)
    print('jokes',n);return s
