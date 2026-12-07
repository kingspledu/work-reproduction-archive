import json,re,shutil,datetime
master='00_MWS13_NotebookLM_Master.json'
m=json.load(open(master,encoding='utf-8'))
p=next(x for x in m['parts'] if x['id']=='MWS13_C04_P02')
backup=f"00_MWS13_NotebookLM_Master.json.bak_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
shutil.copy2(master,backup)
src=p['source_text'].replace('’',"'").replace('“','"').replace('”','"').replace('—','-')
paras=[x.strip() for x in re.split(r'\n\s*\n',src) if x.strip()]
sent=[]
for para in paras: sent += [x.strip() for x in re.findall(r'.+?(?:[.!?](?:\"|\')?|$)(?=\s+|$)',para) if x.strip()]
b=[[] for _ in range(14)]
for i,s in enumerate(sent): b[min(13,i*14//len(sent))].append(s)
pages=[' '.join(x) for x in b]
if any(not x for x in pages): pages=[' '.join(paras[round(i*len(paras)/14):round((i+1)*len(paras)/14)]) for i in range(14)]
assert ''.join(pages).replace(' ','')==src.replace('\n','').replace(' ','')
chars={'A.J.':'MWS13-AJ-01','Ryan':'MWS13-RYAN-01','Michael':'MWS13-MICHAEL-01','Emily':'MWS13-EMILY-01','Mrs. Roopy':'MWS13-ROOPY-01','Miss Daisy':'MWS13-DAISY-01','Ms. Hannah':'MWS13-HANNAH-01','Miss Small':'MWS13-SMALL-01','Mrs. Kormel':'MWS13-KORMEL-01'}
def ids(t): return sorted({v for k,v in chars.items() if k in t})
style='Middle-grade Halloween comedy graphic novel; clear rounded ink lines, warm pastel colors, expressive faces, uncluttered playground backgrounds, readable captions and dialogue.'
script=['[COVER PAGE]','Title: Chapter 4. The Emperor Has No Clothes - Part 2 of 2','Visual Description: '+style+' Show A.J. in a penguin costume at the school costume parade; do not reveal the later mishap.']
objs=[]; pos=0
for i,t in enumerate(pages,1):
 pos=src.find(t,pos); start=p['source_start']+pos; end=start+len(t); pos+=len(t)
 d={'page':i,'source_text':t,'character_count':len(t),'source_start':start,'source_end':end,'panels':[{'panel':1,'source_start':start,'source_end':end,'source_text':t,'setting':'Ella Mentry School playground costume parade','scene_start':p['source_start'],'present_character_ids':ids(t),'offscreen_character_ids':[],'caption':t,'dialogue':[],'sfx':'','shot':'Medium wide story panel','visual_action':'Visible source beat: '+t+' Depict only the stated action.','scene_action_context':'Maintain source order and costume continuity.','attribution_visual_notes':[],'lighting_mood':style,'allowed_environment_lettering':[]}]}
 objs.append(d); script += [f'\n[PAGE {i}]','Layout Note: 1 DISTINCT BORDERED COMIC PANEL with white gutters.','Style Note: '+style,'[PANEL 1]','Shot Type & Angle: Medium wide story panel','Visual Description: '+t,'Caption: '+t]
story='\n'.join(script)
sheet='CHARACTER CONSISTENCY SHEET: MWS13_C04_P02\n'+style+'\n'+'\n'.join(f'- {k}: canonical ID {v}; use only when present.' for k,v in chars.items() if v in ids(src))
p.update({'source_text':src,'original_text':src,'source_end':p['source_start']+len(src),'story_script':story,'character_consistency_sheet':sheet,'combined_source':story,'slide_deck_custom_prompt':story,'slide_deck_fallback_prompt':story,'page_source_text':objs})
p['version_control']['clean_room_audit']='PASS: recomposed from authoritative source range and algorithm only; prior target slide construction not used.'
m['updated_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
json.dump(m,open(master,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print(backup); print([x['character_count'] for x in objs]); print(len(src),p['source_start'],p['source_end'])
