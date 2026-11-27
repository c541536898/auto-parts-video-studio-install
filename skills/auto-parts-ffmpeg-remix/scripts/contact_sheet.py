import argparse,subprocess,json
from pathlib import Path
EXT={'.mp4','.mov','.mkv','.webm','.m4v'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--output',required=True);p.add_argument('--samples',type=int,default=6);a=p.parse_args();dest=Path(a.output);dest.mkdir(parents=True,exist_ok=True)
 for f in sorted(Path(a.input).iterdir()):
  if f.suffix.lower() not in EXT or not f.is_file():continue
  r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(f)],capture_output=True,text=True)
  if r.returncode:continue
  try: duration=float(r.stdout.strip())
  except ValueError:continue
  sub=dest/f.stem;sub.mkdir(exist_ok=True)
  for i in range(a.samples):
   t=max(0.0,duration*(i+0.5)/a.samples)
   subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',str(t),'-i',str(f),'-frames:v','1','-vf','scale=480:-2',str(sub/f'frame_{i+1:02d}.jpg')],check=True)
  print(f'Frames: {f.name} -> {sub}')
if __name__=='__main__':main()
