# ResponseSessionListDataInner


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
from ucloud_managed_agents.models.response_session_list_data_inner import ResponseSessionListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionListDataInner from a JSON string
response_session_list_data_inner_instance = ResponseSessionListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionListDataInner.to_json())

# convert the object into a dict
response_session_list_data_inner_dict = response_session_list_data_inner_instance.to_dict()
# create an instance of ResponseSessionListDataInner from a dict
response_session_list_data_inner_from_dict = ResponseSessionListDataInner.from_dict(response_session_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


