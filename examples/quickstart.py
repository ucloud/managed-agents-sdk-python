"""Generated SDK quickstart: persist write keys/results before sending; resume a persisted input.
Install the preview checkout/wheel first. Set MANAGED_AGENTS_API_URL / MANAGED_AGENTS_API_KEY.
"""
import json
import os
import sys
import time
import uuid
from pathlib import Path
from ucloud_managed_agents import Client
from ucloud_managed_agents.lifecycle import Turn
from ucloud_managed_agents.exceptions import ApiException

client=Client(api_key=os.environ['MANAGED_AGENTS_API_KEY'],base_url=os.environ['MANAGED_AGENTS_API_URL'])
STATE_FILE=Path(os.environ.get('MANAGED_AGENTS_STATE','.managed-agents-quickstart.json'))
state=json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {'keys':{},'results':{}}
def save(): STATE_FILE.write_text(json.dumps(state,indent=1))
def key(label):
    if label not in state['keys']: state['keys'][label]=f'{label}-{uuid.uuid4()}';save()
    return state['keys'][label]
def create(op,body,label): return client.submit(op,body,idempotency_key=key(label))
def answer_function(turn,use):
    if use.id not in state['results']:
        # Replace this side-effect-free stand-in with your own idempotent customer system.
        state['results'][use.id]={'text':'threshold=12','sent':False};save()
    result=state['results'][use.id]
    try: turn.submit_function_result(use.id,result['text'],idempotency_key=key('result-'+use.id))
    except ApiException as err:
        code=json.loads(err.body)['error']['code']
        if code not in ('TOOL_RESULT_CONFLICT','TOOL_CALL_CLOSED'): raise
        print(f'call {use.id}: {code}; reconcile your system',file=sys.stderr)
    result['sent']=True;save()

def main(csv_path):
    models=client.models.list_models().data;environments=client.environments.list_environments().data
    if not models or not environments: raise RuntimeError('no model or environment configured')
    agent=create('createAgent',{'name':'asset-analyst','model':{'id':os.environ.get('MANAGED_AGENTS_MODEL',models[0].id)},
        'system':'Analyse the mounted CSV under /workspace/inputs, ask get_risk_rules for the threshold, write /workspace/output/report.md.',
        'tools':[{'type':'mvpp_toolset_v2'},{'type':'custom','name':'get_risk_rules','description':'Confirmed risk rules from the customer system','input_schema':{'type':'object','properties':{'scope':{'type':'string'}},'required':['scope']}}]},'agent')
    path=Path(csv_path);upload=client.files.upload_file(file=(path.name,path.read_bytes()),idempotency_key=key('upload'))
    session=create('createSession',{'agent':{'type':'agent','id':agent.id,'version':agent.version},'environment_id':environments[0].id,
        'resources':[{'type':'file','file_id':upload.id,'mount_path':'/assets.csv'}]},'session')
    if 'input' in state: turn=Turn(client,session.id,state['input'])
    else:
        turn=client.start_turn(session.id,'please analyse the assets',idempotency_key=key('message'))
        state['input']=turn.input_id;save()
    while True:
        result=turn.wait(timeout=float(os.environ.get('MANAGED_AGENTS_TIMEOUT_S','300')))
        if result.status!='requires_action': break
        for action in result.pending_actions:
            if action.type=='function': answer_function(turn,action)
            else: print('approval required:',action.name,file=sys.stderr);return 3
    print('outcome',result.status,result.error.code if result.error else '')
    if result.status!='completed': return 1
    reports=[file for file in turn.files(wait=30) if file.filename=='report.md' and file.downloadable]
    if len(reports)!=1: raise RuntimeError('report missing')
    target=Path(os.environ.get('MANAGED_AGENTS_OUT','downloads'))/reports[0].id/'report.md';target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('wb') as file: client.download_file(reports[0].id,file)
    print('report',target.read_text().strip().replace('\n',' | '))
    client.submit('sendEvent',{'events':[{'type':'user.close'}]},id=session.id,idempotency_key=key('close'))
    deadline=time.monotonic()+180
    while client.sessions.get_session(session.id).status!='closed':
        if time.monotonic()>deadline: raise TimeoutError('Session did not close')
        time.sleep(.1)
    print('close closed []');client.close();return 0
if __name__=='__main__':sys.exit(main(sys.argv[1]))
