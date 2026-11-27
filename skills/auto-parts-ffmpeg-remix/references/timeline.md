# JSON timeline contract
```
{
  "title": "Brake pad comparison",
  "clips": [
    {"source_file":"clip1.mp4","source_in":1.0,"source_out":4.0,"caption":"Brake Pads"}
  ]
}
```
All clips in order. Times in seconds, source_out > source_in. Total must be within 15–20 s. Filename must be a basename inside input/raw; no arbitrary absolute paths. Captions are metadata; the starter render script DOES NOT overlay them. To produce visual captions, Codex must explicitly implement and QA subtitles. Never mistake `caption` metadata for burned-in text.

`rights_id` is not required. Legacy rights_id fields are ignored by the renderer.


## Clean speech only
The starter renderer outputs silent video. Keep it silent if there is no usable speech.
If needed, prepare a locally reviewed clean speech file aligned to the final timeline from 0 s, with silence between utterances. Never feed a mixed original track. After captions are applied, mux it into a new file without re-encoding the picture:
```sh
ffmpeg -n -i output/picture.mp4 -i output/reviewed-speech.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -af apad -shortest -movflags +faststart output/final.mp4
```
Use distinct input/output names. Compare final duration with the picture, decode it fully, and watch and listen for natural speech and residual non-speech. Do not certify the result based on the command alone. If required speech cannot be made clear without audible interference, request a clean recording or use another allowed source.
