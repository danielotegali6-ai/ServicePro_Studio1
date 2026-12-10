import json, urllib.request, os

def respond(history, device, services, parts):
    prompt = ('You are ServicePro diagnostic assistant. Reply in the language of the user (Kazakh or Russian). '
              'Ask clarifying questions, distinguish hypotheses from confirmed faults. Do not give hazardous repair instructions. '
              'Use only supplied prices and stock; show diagnostic, labor and parts separately and calculate estimated total. '
              'Do not claim compatibility without verification. Never invent stock. Do not change orders. '
              'Device: '+json.dumps(device,ensure_ascii=False)+'\nServices: '+json.dumps(services,ensure_ascii=False)+'\nStock: '+json.dumps(parts,ensure_ascii=False))
    payload={'model':os.getenv('OLLAMA_MODEL','qwen2.5:3b'),'stream':False,'messages':[{'role':'system','content':prompt}]+history[-16:]}
    req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=120) as r:
        return json.load(r)['message']['content']
