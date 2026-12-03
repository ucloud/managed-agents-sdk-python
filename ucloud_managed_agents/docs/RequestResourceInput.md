# RequestResourceInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**file_id** | **str** |  | 
**mount_path** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_resource_input import RequestResourceInput

# TODO update the JSON string below
json = "{}"
# create an instance of RequestResourceInput from a JSON string
request_resource_input_instance = RequestResourceInput.from_json(json)
# print the JSON string representation of the object
print(RequestResourceInput.to_json())

# convert the object into a dict
request_resource_input_dict = request_resource_input_instance.to_dict()
# create an instance of RequestResourceInput from a dict
request_resource_input_from_dict = RequestResourceInput.from_dict(request_resource_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


