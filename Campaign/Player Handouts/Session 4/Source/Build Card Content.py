import json, re
from pathlib import Path
root=Path('/home/michaellofink/Documents/Erbium Industries LLC')
out=root/'Campaign/Player Handouts/Session 4'
out.mkdir(exist_ok=True)
for d in ['Cricut','Cricut/Individual Cards','Source']:(out/d).mkdir(exist_ok=True)

def sf_trait(name):
 bg,edge=('#7A4D00','#FFD88A') if name in ('Homebrew','Uncommon') else ('#2E4969','#A3E1E6')
 style=f'background-color:{bg};color:#FFFFFF;display:inline-block;margin:0 -5px;padding:0 3px;border:1px solid {edge};box-shadow:0 0 0 2px {edge};text-transform:uppercase;font-variant:normal;'
 return f'p2e_trait | common | <span style="{style}">{name}</span>'

def card(title, kind, color, traits, lines, count=1, font='11'):
 return dict(count=count,title=title,card_type='',contents=['subtitle | '+kind,'p2e_start_trait_section']+[sf_trait(t) for t in traits]+['p2e_end_trait_section']+lines,tags=['Session 4','Homebrew',kind],reward_category=kind,color_front=color,color_back=color,icon_front='',icon_back='',title_size='11',card_font_size=font,auto_fit_font_size=False)

def t(s):return 'text | '+s
def p(k,v):return f'property | {k} | {v}'
def sec(s):return 'section | '+s
tele=[
card('Telepath Dedication','Feat 2 • Ponderer', '#563a69',['Uncommon','Archetype','Dedication','Occult'],[
t('<i>A part of the solution to UNITY.</i>'),
t('Gain <b>limited telepathy 30 feet</b>. An existing range of at least 30 feet increases by 30 feet; a shorter range becomes 30 feet. Retain broader language access from existing telepathy.'),
t('Become trained in <b>Occultism</b>, or another skill if already trained. Choose Intelligence, Wisdom, or Charisma as your telepath attribute. Gain <b>Share Impression</b> and the Telepath DC progression.'),
'p2e_ruler',t('<b>Special: Bonus award.</b> You can select another dedication without first taking two additional Telepath feats.'),
t('<b>Further Telepath feats:</b> use normal class-feat selections unless the GM awards another bonus feat.')]),
card('Share Impression','Telepath action • 1 action','#563a69',['Concentrate','Linguistic','Mental','Occult'],[
p('Range','Your telepathy range'),p('Target','1 willing, visible creature sharing a language'),
'p2e_ruler',t('Send a remembered sensory impression lasting up to <b>6 seconds</b>. The target experiences it as a recollection while remaining aware of its surroundings.'),
t('Alternatively, invite the target to send an impression as part of your action.'),
t('The sender can omit or invent details. Resolve deception using <b>Lie</b>: Deception against the recipient\'s Perception DC.'),
p('Targeting','Line of effect required; mental immunity applies.')]),
card('Telepath Reference','Dedication companion','#563a69',['Occult','Homebrew'],[
p('Telepath DC','10 + level + proficiency bonus + chosen attribute modifier'),
p('Proficiency','Trained +2; expert +4 at level 9; master +6 at level 17'),
t('At level 2 with Charisma +4, your telepath DC is <b>18</b>.'),
'p2e_ruler',t('<b>Limited telepathy:</b> exchange deliberate messages within range using a shared language. You must be aware of the recipient and know its location, with line of effect. Use the timing of ordinary speech. Auditory actions still require sound.'),
t('A willing participant can leave a link freely. Mental immunity applies to mental abilities. Ongoing effects use counteract rank <b>half your level, rounded up</b>, and your telepath DC.'),
t('<b>Award:</b> entry prerequisites and restrictions on receiving this bonus dedication are waived. Restrictions from other archetypes still govern later selections.')])]
rewards=[
card('Open Book','Skill reward','#27605b',['Homebrew','Skill'],[
p('Prerequisite','Trained in Diplomacy'),
t('Gain a <b>+1 circumstance bonus</b> to Diplomacy checks to <b>Make an Impression</b> or <b>Request</b> when you voluntarily disclose a personal motive relevant to the interaction before making the check.')]),
card('Familiar Fault','Skill reward','#27605b',['Homebrew','Skill'],[
p('Prerequisite','Trained in Crafting'),
t('When you <b>Repair</b> an item you have successfully Repaired before, the activity takes <b>1 minute</b>. Use the normal tools, check, and results.')]),
card('Steady Handoff','Skill reward','#27605b',['Homebrew','Skill'],[
p('Prerequisite','Trained in Athletics'),
t('Gain a <b>+1 circumstance bonus</b> to Athletics checks to <b>Aid</b> when you physically support another creature, such as bracing them or holding their climbing line.'),
t('Prepare to Aid and spend your reaction as usual.')]),
card('Working Acquaintance','Skill reward','#27605b',['Homebrew','Skill'],[
p('Prerequisite','Trained in Society'),
t('After spending <b>10 minutes</b> helping someone with their work, gain a <b>+1 circumstance bonus</b> to Diplomacy checks to <b>Gather Information</b> from that person or their coworkers for the rest of the day.')]),
card('Known Ground','Skill reward','#27605b',['Homebrew','Skill'],[
p('Prerequisite','Trained in Survival'),
t('Gain a <b>+1 circumstance bonus</b> to Survival checks to <b>Sense Direction</b> or <b>Track</b> along a route you have personally traveled before.')])]
# Separate communication rules from the DC and award details at sleeve size.
reference=tele[2]
further=[x for x in tele[0]['contents'] if x.startswith('text | <b>Further Telepath feats:')]
tele[0]['contents']=[x for x in tele[0]['contents'] if x not in further]
reference['contents']+=further
tele[0]['card_font_size']='10'
tele[1]['card_font_size']='10'
communication=reference['contents'][8:11]
# Select the paragraphs by content so the companion cards remain maintainable.
comm=[x for x in reference['contents'] if x.startswith('text | <b>Limited telepathy:') or x.startswith('text | A willing participant')]
reference['contents']=[x for x in reference['contents'] if x not in comm]
reference['title']='Telepath DC and Award'
tele.append(card('Telepath Communication','Dedication companion','#563a69',['Occult','Homebrew'],comm))
loans=[
card('Overdrive Coupler','Item 2 • Loan','#8a4e25',['Homebrew','Tech'],[
p('Usage','1 weapon upgrade slot; Bulk L'),p('Fits','A tech ranged weapon or a powered melee weapon'),p('Cartridge','3 charges; Bulk L: □ □ □'),
p('Activate','Free action on your turn; once per round'),p('Trigger','Your Strike with this weapon hits, before damage is rolled.'),
t('Spend <b>1 charge</b> to add <b>1d4 damage</b> to that Strike. Choose one of the Strike\'s damage types for this additional damage.'),
t('<b>Replace cartridge:</b> spend <b>1 action</b> (manipulate) to swap in a cartridge you are holding.'),
t('<b>Install/remove:</b> 10 minutes, repair kit, one free hand. Return to the hunting crew after the expedition.')],count=2),
card('Grounding Wrap','Item 1 • Consumable','#8a4e25',['Homebrew','Consumable','Tech'],[
p('Usage','Worn; Bulk L; fit over clothing or armor'),p('Preparation','1 minute to fit; uses no upgrade slot'),p('Activate','1 action (manipulate); one free hand'),
t('Pull the tab to activate the wrap. Gain <b>electricity resistance 3 for 1 minute</b>. The wrap is consumed when the duration ends.'),
t('The conductive layer spreads the charge through a sacrificial backing. Scorched foil and a darkened indicator show when the wrap has been used.')],count=4)]
loans[0]['card_font_size']='10'
icons={'Telepath Dedication': 'brain', 'Share Impression': 'brain', 'Telepath DC and Award': 'brain', 'Telepath Communication': 'conversation', 'Open Book': 'open-book', 'Familiar Fault': 'auto-repair', 'Steady Handoff': 'hand', 'Working Acquaintance': 'conversation', 'Known Ground': 'compass', 'Overdrive Coupler': 'lightning-arc', 'Grounding Wrap': 'bolt-shield'}
actions={'Share Impression': 'p2e-1-action', 'Overdrive Coupler': 'p2e-free-action', 'Grounding Wrap': 'p2e-1-action'}
for c in tele+rewards+loans:
 c['icon_front']=actions.get(c['title'],icons[c['title']]);c['icon_back']=icons[c['title']];c['icon_back_container']='rounded-square'
 c['contents']=[x.replace('subtitle | Skill reward','subtitle | Reward Feat') for x in c['contents']]
 if c['reward_category']=='Skill reward':
  c['reward_category']='Reward Feat';c['tags']=[x.replace('Skill reward','Reward Feat') for x in c['tags']]
for name,cards in [('Ponderer Telepath',tele),('Minor Reward Feats',rewards),('Fresh-Breath Loans',loans),('Session 4 Cards',tele+rewards+loans)]:
 (out/(name+'.json')).write_text(json.dumps(cards,ensure_ascii=False,indent=2)+'\n')
settings=dict(card_size='63mm,88mm',card_width='63mm',card_height='88mm',card_arrangement='doublesided',page_size='215.9mm,279.4mm',page_width='215.9mm',page_height='279.4mm',page_rows='3',page_columns='3',back_bleed_width='0mm',back_bleed_height='0mm',rounded_corners=True,crop_marks=False,card_spacing='2mm',default_auto_fit_font_size=False)
(out/'Source/Card Settings.json').write_text(json.dumps(settings,indent=2)+'\n')
# Player-facing text source, generated from the same content as the deck.
text=['---','type: handout','audience: player','status: playtest','---','# Session 4 Cards','', 'Card size: **63 × 88 mm**. Ponderer\'s dedication is his planned level-2 award. Reward feats and equipment are available for the GM to award during play.','']
for c in tele+rewards+loans:
 text+=['## '+c['title'],'', '**'+c['reward_category']+'**','']
 for x in c['contents']:
  if x.startswith('text | '): text+=[x[7:],'']
  elif x.startswith('property | '):
   _,k,v=x.split(' | ',2);text+=['**'+k+':** '+v+'  ']
  elif x=='p2e_ruler':text+=['','---','']
 text+=['','---','']
s='\n'.join(text).replace('<b>','**').replace('</b>','**').replace('<i>','*').replace('</i>','*')
(out/'Session 4 Card Text.md').write_text(s)
print('Wrote 11 unique cards, 15 print copies, JSON decks and text source.')
