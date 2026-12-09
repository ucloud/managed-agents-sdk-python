# ResponseSession


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**status** | **str** |  | 
**stop_reason** | [**ResponseSessionListDataInnerStopReason**](ResponseSessionListDataInnerStopReason.md) |  | 
**agent** | [**ResponseSessionListDataInnerAgent**](ResponseSessionListDataInnerAgent.md) |  | 
**environment_id** | **str** |  | 
**title** | **str** |  | 
**resources** | [**List[ResponseSessionListDataInnerResourcesInner]**](ResponseSessionListDataInnerResourcesInner.md) |  | 
**vault_ids** | **List[str]** |  | 
**created_by** | **str** |  | 
**created_at** | **str** |  | 
**updated_at** | **str** |  | 
**expires_at** | **str** |  | 
**archived_at** | **str** |  | 
**archived_by** | **str** |  | 
**environment** | [**ResponseSessionListDataInnerEnvironment**](ResponseSessionListDataInnerEnvironment.md) |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.response_session import ResponseSession

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSession from a JSON string
response_session_instance = ResponseSession.from_json(json)
# print the JSON string representation of the object
print(ResponseSession.to_json())

# convert the object into a dict
response_session_dict = response_session_instance.to_dict()
# create an instance of ResponseSession from a dict
response_session_from_dict = ResponseSession.from_dict(response_session_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


