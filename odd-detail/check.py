"""Transcribes the finished video so the words can be compared with script.json."""
import sys,os,subprocess,soundfile as sf,sherpa_onnx as s
B=sys.argv[1]+'/build/'; m=os.path.dirname(os.path.abspath(__file__))+'/models/sherpa-onnx-whisper-base.en/base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',tokens=m+'tokens.txt')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',B+'video.mp4','-vn','-ac','1','-ar','16000',B+'chk.wav'],check=True)
a,sr=sf.read(B+'chk.wav',dtype='float32')
for i in range(0,len(a),20*sr):
    st=r.create_stream();st.accept_waveform(sr,a[i:i+20*sr]);r.decode_stream(st);print(st.result.text)
