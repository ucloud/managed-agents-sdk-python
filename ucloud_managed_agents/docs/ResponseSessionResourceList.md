# ResponseSessionResourceList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseSessionListDataInnerResourcesInnerAnyOf]**](ResponseSessionListDataInnerResourcesInnerAnyOf.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_session_resource_list import ResponseSessionResourceList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseSessionResourceList from a JSON string
response_session_resource_list_instance = ResponseSessionResourceList.from_json(json)
# print the JSON string representation of the object
print(ResponseSessionResourceList.to_json())

# convert the object into a dict
response_session_resource_list_dict = response_session_resource_list_instance.to_dict()
# create an instance of ResponseSessionResourceList from a dict
response_session_resource_list_from_dict = ResponseSessionResourceList.from_dict(response_session_resource_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


