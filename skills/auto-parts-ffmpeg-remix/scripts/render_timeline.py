import argparse,json,subprocess,tempfile,math
from pathlib import Path

def fail(msg):raise SystemExit('BLOCK: '+msg)
def main():
 p=argparse.ArgumentParser();p.add_argument('--timeline',required=True);p.add_argument('--rights',help='Deprecated compatibility argument; ignored. No rights manifest is required.');p.add_argument('--input-dir',required=True);p.add_argument('--output',required=True);p.add_argument('--target-platform',required=True,choices=['tiktok','facebook']);p.add_argument('--mode',required=True,choices=['organic','paid_ad']);a=p.parse_args()
 tl=json.loads(Path(a.timeline).read_text(encoding='utf-8'));clips=tl.get('clips',[])
 if not clips:fail('Empty timeline')
 duration=sum(float(c['source_out'])-float(c['source_in']) for c in clips)
 if not 15<=duration<=20:fail(f'Timeline duration {duration:.2f}s is outside 15–20s')
 raw=Path(a.input_dir).resolve();output=Path(a.output);output.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='auto_parts_remix_') as td:
  temp=Path(td);normalized=[]
  for i,c in enumerate(clips):
   filename=c['source_file'];f=raw/filename
   if filename!=Path(filename).name or not f.is_file() or f.resolve().parent!=raw:fail(f'Invalid source file {filename}')
   start=float(c['source_in']);end=float(c['source_out']);
   if not math.isfinite(start) or not math.isfinite(end) or start<0 or end<=start:fail('Invalid clip times')
   out=temp/f'shot_{i:03}.mp4';normalized.append(out)
   cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(start),'-i',str(f),'-t',str(end-start),'-an','-vf','scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p','-c:v','libx264','-crf','20','-preset','veryfast','-video_track_timescale','30000',str(out)]
   subprocess.run(cmd,check=True)
  lst=temp/'list.txt';lst.write_text(''.join("file '"+p.name+"'\n" for p in normalized),encoding='utf-8')
  joined=temp/'joined.mp4'
  subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(lst),'-an','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(joined)],cwd=str(temp),check=True)
  output.write_bytes(joined.read_bytes())
 print(f'Rendered (silent, no subtitles): {output}; planned duration={duration:.2f}s. Run QA and inspect visually.')
if __name__=='__main__':main()
