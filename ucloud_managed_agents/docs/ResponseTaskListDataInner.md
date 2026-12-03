# ResponseTaskListDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | 
**type** | **str** |  | 
**tool** | [**ResponseTaskListDataInnerTool**](ResponseTaskListDataInnerTool.md) |  | 
**input_event_id** | **str** |  | 
**command** | **str** |  | 
**mode** | **str** |  | 
**state** | **str** |  | 
**exit_code** | **int** |  | 
**time_limit_seconds** | **int** |  | 
**created_at** | **str** |  | 
**finished_at** | **str** |  | 
**cancel_requested_at** | **str** |  | 
**environment_state** | **str** |  | 
**output** | [**ResponseTaskListDataInnerOutput**](ResponseTaskListDataInnerOutput.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_task_list_data_inner import ResponseTaskListDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTaskListDataInner from a JSON string
response_task_list_data_inner_instance = ResponseTaskListDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseTaskListDataInner.to_json())

# convert the object into a dict
response_task_list_data_inner_dict = response_task_list_data_inner_instance.to_dict()
# create an instance of ResponseTaskListDataInner from a dict
response_task_list_data_inner_from_dict = ResponseTaskListDataInner.from_dict(response_task_list_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


