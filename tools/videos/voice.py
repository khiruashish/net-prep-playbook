"""Speaks every line of the given units with the open Kokoro voice and keeps each line as a small file.
Usage: voice.py WORK_FOLDER part parts unit unit ...   (WORK_FOLDER holds model.onnx and voices/)"""
import hashlib, json, os, re, sys
import numpy as np, onnxruntime as ort, espeakng_loader, kokoro_onnx, soundfile as sf
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
import script
W, part, parts, units = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), list(map(int, sys.argv[4:]))
NAME, SPEED = 'bf_emma', .95
V = json.load(open(os.path.join(os.path.dirname(kokoro_onnx.__file__), 'config.json')))['vocab']
B = EspeakBackend('en-gb', preserve_punctuation=True, with_stress=True, language_switch='remove-flags')
o = ort.SessionOptions(); o.intra_op_num_threads = 1
S = ort.InferenceSession(W + '/model.onnx', o, providers=['CPUExecutionProvider'])
VO = np.fromfile(f'{W}/voices/{NAME}.bin', dtype=np.float32).reshape(-1, 1, 256)
def ids(t): return [V[c] for c in re.sub('ʃ([ˈˌ]?eɪ)(?![a-zɪ])', r'\1', B.phonemize([t])[0]).strip().replace('r', 'ɹ') if c in V]
def trim(a):
    x = np.where(np.abs(a) > .008)[0]
    return a[max(0, x[0] - 700):x[-1] + 1600] if len(x) else a
def say(t):
    i = ids(t)
    if len(i) > 380:
        p = re.split(r'(?<=[.?!;:]) ', t); m = max(1, len(p) // 2)
        if len(p) > 1: return np.concatenate([say(' '.join(p[:m])), np.zeros(4800, np.float32), say(' '.join(p[m:]))])
    i = i[:508]
    return trim(S.run(None, {'input_ids': np.array([[0, *i, 0]], dtype=np.int64), 'style': VO[len(i)], 'speed': np.array([SPEED], dtype=np.float32)})[0].squeeze())
os.makedirs(W + '/audio', exist_ok=True)
for n in units:
    for k, s in enumerate(script.unit(n)['segs']):
        f = f"{W}/audio/{hashlib.sha1((NAME + str(SPEED) + script.sound(s['say'])).encode()).hexdigest()}.wav"
        if k % parts == part and not os.path.exists(f): sf.write(f + '.tmp.wav', say(script.sound(s['say'])), 24000); os.replace(f + '.tmp.wav', f)
    print('unit', n, 'part', part, 'done', flush=True)
