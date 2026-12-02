# ErrorErrorLimit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**max** | **float** |  | 
**actual** | **float** |  | 
**path** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.error_error_limit import ErrorErrorLimit

# TODO update the JSON string below
json = "{}"
# create an instance of ErrorErrorLimit from a JSON string
error_error_limit_instance = ErrorErrorLimit.from_json(json)
# print the JSON string representation of the object
print(ErrorErrorLimit.to_json())

# convert the object into a dict
error_error_limit_dict = error_error_limit_instance.to_dict()
# create an instance of ErrorErrorLimit from a dict
error_error_limit_from_dict = ErrorErrorLimit.from_dict(error_error_limit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


