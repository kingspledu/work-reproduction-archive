import json,sys,re
from pathlib import Path
m=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
p=next(x for x in m["parts"] if x["id"]=="MWS13_C04_P02")
pages=p["page_source_text"]
assert [x["page"] for x in pages]==list(range(1,15)), "page sequence"
assert re.findall(r"^\[PAGE (\d+)\]",p["story_script"],re.M)==[str(x) for x in range(1,15)], "script pages"
assert p["story_script"].count("[COVER PAGE]")==1, "cover count"
assert "".join(x["source_text"] for x in pages)==p["source_text"], "exact source reconstruction, including whitespace"
for x in pages:
 assert x["character_count"]==len(x["source_text"]), "count"
 a=x["source_start"]-p["source_start"]; b=x["source_end"]-p["source_start"]
 assert p["source_text"][a:b]==x["source_text"], "offset mismatch"
for a,b in zip(pages,pages[1:]): assert a["source_end"]==b["source_start"], "continuity"
assert pages[0]["source_start"]==p["source_start"]
assert pages[-1]["source_end"]==p["source_end"]
for k in ["character_consistency_sheet","combined_source","slide_deck_custom_prompt","slide_deck_fallback_prompt"]: assert p.get(k), k
print("Structural checks passed. Authoritative-source, speaker, visual continuity and clean-room audits still require independent review.")
