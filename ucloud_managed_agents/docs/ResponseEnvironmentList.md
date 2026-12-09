# ResponseEnvironmentList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseEnvironmentListDataInner]**](ResponseEnvironmentListDataInner.md) |  | 
**next_page** | **str** |  | 
**total_count** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_environment_list import ResponseEnvironmentList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseEnvironmentList from a JSON string
response_environment_list_instance = ResponseEnvironmentList.from_json(json)
# print the JSON string representation of the object
print(ResponseEnvironmentList.to_json())

# convert the object into a dict
response_environment_list_dict = response_environment_list_instance.to_dict()
# create an instance of ResponseEnvironmentList from a dict
response_environment_list_from_dict = ResponseEnvironmentList.from_dict(response_environment_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


