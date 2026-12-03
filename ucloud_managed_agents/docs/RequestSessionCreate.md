# RequestSessionCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | [**RequestSessionCreateAgent**](RequestSessionCreateAgent.md) |  | 
**environment_id** | **str** |  | 
**title** | **str** |  | [optional] 
**resources** | [**List[RequestSessionCreateResourcesInner]**](RequestSessionCreateResourcesInner.md) |  | [optional] 
**vault_ids** | **List[str]** |  | [optional] 
**model** | [**RequestAgentCreateModel**](RequestAgentCreateModel.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_session_create import RequestSessionCreate

# TODO update the JSON string below
json = "{}"
# create an instance of RequestSessionCreate from a JSON string
request_session_create_instance = RequestSessionCreate.from_json(json)
# print the JSON string representation of the object
print(RequestSessionCreate.to_json())

# convert the object into a dict
request_session_create_dict = request_session_create_instance.to_dict()
# create an instance of RequestSessionCreate from a dict
request_session_create_from_dict = RequestSessionCreate.from_dict(request_session_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


