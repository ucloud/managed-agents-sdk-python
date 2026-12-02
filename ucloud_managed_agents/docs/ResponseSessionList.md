# ResponseSessionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseSessionListDataInner]**](ResponseSessionListDataInner.md) |  | 
**next_page** | **str** |  | 
**total_count** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_list import ResponseSessionList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionList from a JSON string
response_session_list_instance = ResponseSessionList.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionList.to_json())

# convert the object into a dict
response_session_list_dict = response_session_list_instance.to_dict()
# create an instance of ResponseSessionList from a dict
response_session_list_from_dict = ResponseSessionList.from_dict(response_session_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


