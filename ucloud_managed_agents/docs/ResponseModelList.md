# ResponseModelList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ResponseModelListDataInner]**](ResponseModelListDataInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_model_list import ResponseModelList

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseModelList from a JSON string
response_model_list_instance = ResponseModelList.from_json(json)
# print the JSON string representation of the object
print(ResponseModelList.to_json())

# convert the object into a dict
response_model_list_dict = response_model_list_instance.to_dict()
# create an instance of ResponseModelList from a dict
response_model_list_from_dict = ResponseModelList.from_dict(response_model_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


