import argparse,json,subprocess
from pathlib import Path
EXT={'.mp4','.mov','.mkv','.webm','.m4v'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 src=Path(a.input); out=[]
 for f in sorted(src.iterdir() if src.exists() else []):
  if not f.is_file() or f.suffix.lower() not in EXT: continue
  r=subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)],capture_output=True,text=True)
  if r.returncode: out.append({'file':f.name,'error':r.stderr.strip()});continue
  d=json.loads(r.stdout); v=next((s for s in d.get('streams',[]) if s.get('codec_type')=='video'),{}); au=any(s.get('codec_type')=='audio' for s in d.get('streams',[]))
  out.append({'file':f.name,'duration':float(d.get('format',{}).get('duration',0)),'width':v.get('width'),'height':v.get('height'),'fps':v.get('avg_frame_rate'),'video_codec':v.get('codec_name'),'has_audio':au})
 dest=Path(a.output);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps({'files':out},ensure_ascii=False,indent=2),encoding='utf-8');print(f'Inventory: {len(out)} files -> {dest}')
if __name__=='__main__': main()
