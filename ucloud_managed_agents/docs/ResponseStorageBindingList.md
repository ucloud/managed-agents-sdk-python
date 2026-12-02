# ResponseStorageBindingList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseStorageBindingListDataInner]**](ResponseStorageBindingListDataInner.md) |  | 
**next_page** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_storage_binding_list import ResponseStorageBindingList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseStorageBindingList from a JSON string
response_storage_binding_list_instance = ResponseStorageBindingList.from_json(json)
# print the JSON string representation of the object
print(ResponseStorageBindingList.to_json())

# convert the object into a dict
response_storage_binding_list_dict = response_storage_binding_list_instance.to_dict()
# create an instance of ResponseStorageBindingList from a dict
response_storage_binding_list_from_dict = ResponseStorageBindingList.from_dict(response_storage_binding_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


