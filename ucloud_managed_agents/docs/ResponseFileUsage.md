# ResponseFileUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**key_id** | **str** |  | 
**used_bytes** | **int** |  | 
**file_count** | **int** |  | 
**limit_bytes** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.response_file_usage import ResponseFileUsage

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseFileUsage from a JSON string
response_file_usage_instance = ResponseFileUsage.from_json(json)
# print the JSON string representation of the object
print(ResponseFileUsage.to_json())

# convert the object into a dict
response_file_usage_dict = response_file_usage_instance.to_dict()
# create an instance of ResponseFileUsage from a dict
response_file_usage_from_dict = ResponseFileUsage.from_dict(response_file_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


