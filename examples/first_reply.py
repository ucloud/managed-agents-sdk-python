import os
from uuid import uuid4

from ucloud_managed_agents import Client


def main():
    client = Client(api_key=os.environ["MANAGED_AGENTS_API_KEY"], base_url=os.environ["MANAGED_AGENTS_API_URL"])
    models = client.models.list_models().data
    environments = client.environments.list_environments().data
    if not models or not environments:
        raise SystemExit("当前账号需要至少一个可用模型和一个已配置的环境。")

    agent = client.submit('createAgent', {
        'name':'sdk-first-reply', 'model':{'id':models[0].id},
        'system':'你是一个简洁的中文助手。', 'tools':[],
    }, idempotency_key=str(uuid4()))
    session = client.submit('createSession', {
        'agent':{'type':'agent','id':agent.id,'version':agent.version},
        'environment_id':environments[0].id,
    }, idempotency_key=str(uuid4()))
    print(f"Agent {agent.id} v{agent.version} | Session {session.id}", flush=True)

    turn = client.start_turn(session.id, "请用一句话介绍你自己。", idempotency_key=str(uuid4()))
    print(f"输入事件 {turn.input_id}", flush=True)
    result = turn.wait(timeout=120)
    client.close()

    if result.status != "completed" or not result.answer:
        raise SystemExit(f"未收到文本回复（{result.status}），错误信息 {result.error}")
    print(result.answer)


if __name__ == "__main__":
    main()
