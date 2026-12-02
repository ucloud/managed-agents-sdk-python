# ResponseTaskListDataInnerOutput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bytes** | **int** |  | 
**tail** | **str** |  | 
**tail_truncated** | **bool** |  | 
**captured_at** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_task_list_data_inner_output import ResponseTaskListDataInnerOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTaskListDataInnerOutput from a JSON string
response_task_list_data_inner_output_instance = ResponseTaskListDataInnerOutput.from_json(json)
# print the JSON string representation of the object
print(ResponseTaskListDataInnerOutput.to_json())

# convert the object into a dict
response_task_list_data_inner_output_dict = response_task_list_data_inner_output_instance.to_dict()
# create an instance of ResponseTaskListDataInnerOutput from a dict
response_task_list_data_inner_output_from_dict = ResponseTaskListDataInnerOutput.from_dict(response_task_list_data_inner_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


