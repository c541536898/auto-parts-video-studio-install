#!/usr/bin/env python3
"""Portable media metadata inspection. Does not classify product or decide PASS automatically."""
import json, subprocess, sys, pathlib, shutil

def inspect(p):
    proc=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)],capture_output=True,text=True,check=True)
    obj=json.loads(proc.stdout)
    vids=[s for s in obj.get('streams',[]) if s.get('codec_type')=='video']
    aud=[s for s in obj.get('streams',[]) if s.get('codec_type')=='audio']
    v=vids[0] if vids else {}
    return dict(file=p.name,seconds=round(float(obj.get('format',{}).get('duration','0')),2),width=v.get('width'),height=v.get('height'),fps=v.get('avg_frame_rate'),audio=bool(aud))

def main():
    if len(sys.argv)<2: print('Usage: python inspect_media.py <video-file-or-folder> [output.json]');return 2
    if not shutil.which('ffprobe'): print('Missing ffprobe; install FFmpeg or use editor inspection.');return 3
    p=pathlib.Path(sys.argv[1]); files=sorted(q for q in (p.iterdir() if p.is_dir() else [p]) if q.suffix.lower() in ('.mp4','.mov','.mkv','.webm','.avi'))
    result=[]
    for q in files:
        try: result.append(inspect(q))
        except Exception as e: result.append(dict(file=q.name,error=str(e)))
    output=json.dumps(result,ensure_ascii=False,indent=2)
    if len(sys.argv)>2: pathlib.Path(sys.argv[2]).write_text(output,encoding='utf-8')
    print(output)
    print('NOTE: Metadata alone cannot confirm product visibility or material sufficiency. Manual visual review is required.',file=sys.stderr)
    return 0
if __name__=='__main__': sys.exit(main())
