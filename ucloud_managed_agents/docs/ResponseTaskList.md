# ResponseTaskList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseTaskListDataInner]**](ResponseTaskListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_task_list import ResponseTaskList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTaskList from a JSON string
response_task_list_instance = ResponseTaskList.from_json(json)
# print the JSON string representation of the object
print(ResponseTaskList.to_json())

# convert the object into a dict
response_task_list_dict = response_task_list_instance.to_dict()
# create an instance of ResponseTaskList from a dict
response_task_list_from_dict = ResponseTaskList.from_dict(response_task_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


