#!/usr/bin/env python3
"""Estimate English readability and highlight dense passages."""
import argparse,json,re,sys
from pathlib import Path
WORD_RE=re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")

def syllable_count(word):
    word=re.sub(r"[^a-z]","",word.lower())
    if not word: return 0
    groups=len(re.findall(r"[aeiouy]+",word))
    if word.endswith("e") and not word.endswith(("le","ye")) and groups>1: groups-=1
    if word.endswith("le") and len(word)>2 and word[-3] not in "aeiouy": groups+=1
    return max(1,groups)

def analyze_text(text):
    words=WORD_RE.findall(text)
    if not words: raise ValueError("text contains no English words")
    sentences=[s for s in re.split(r"(?<=[.!?])\s+",text.strip()) if WORD_RE.search(s)]
    count=max(1,len(sentences)); syllables=sum(syllable_count(w) for w in words)
    wps=len(words)/count; spw=syllables/len(words)
    return {"words":len(words),"sentences":count,"syllables":syllables,
      "average_words_per_sentence":round(wps,2),
      "flesch_reading_ease":round(206.835-1.015*wps-84.6*spw,2),
      "flesch_kincaid_grade":round(0.39*wps+11.8*spw-15.59,2),
      "long_words":sorted({w.lower() for w in words if len(w)>=10}),
      "long_sentences":[s.strip() for s in sentences if len(WORD_RE.findall(s))>25]}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?"); p.add_argument("--json",action="store_true"); a=p.parse_args()
    try: content=Path(a.file).read_text(encoding="utf-8") if a.file else sys.stdin.read(); result=analyze_text(content)
    except (OSError,ValueError) as e: p.error(str(e))
    if a.json: print(json.dumps(result,indent=2))
    else:
        for k,v in result.items(): print(f"{k.replace('_',' ').title()}: {v}")
if __name__=="__main__": main()
