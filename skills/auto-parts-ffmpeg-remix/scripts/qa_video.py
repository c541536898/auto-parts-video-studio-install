import argparse,json,subprocess
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--output',required=True);a=p.parse_args()
 f=Path(a.input);result={'file':str(f),'exists':f.exists(),'checks':{},'notes':['Technical QA only: manual visual, product identification, audio/caption and ad-policy review still required.']}
 if f.exists():
  r=subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(f)],capture_output=True,text=True)
  if r.returncode:result['error']=r.stderr
  else:
   d=json.loads(r.stdout);v=next((s for s in d.get('streams',[]) if s.get('codec_type')=='video'),{});duration=float(d['format'].get('duration',0));result['duration']=duration;result['resolution']=[v.get('width'),v.get('height')];result['video_codec']=v.get('codec_name');result['checks']={'duration_15_20':15<=duration<=20.05,'resolution_1080x1920':v.get('width')==1080 and v.get('height')==1920,'codec_h264':v.get('codec_name')=='h264'}
 result['technical_pass']=result['exists'] and bool(result.get('checks')) and all(result['checks'].values());out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print('QA:', 'PASS' if result['technical_pass'] else 'FAIL', '->',out)
if __name__=='__main__':main()
