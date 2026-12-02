# RequestSessionCreateResourcesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**file_id** | **str** |  | 
**mount_path** | **str** |  | [optional] 
**storage_binding_id** | **str** |  | 
**sub_prefix** | **str** |  | [optional] 
**mode** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_session_create_resources_inner import RequestSessionCreateResourcesInner

# TODO update the JSON string below
json = "{}"
# create an instance of RequestSessionCreateResourcesInner from a JSON string
request_session_create_resources_inner_instance = RequestSessionCreateResourcesInner.from_json(json)
# print the JSON string representation of the object
print(RequestSessionCreateResourcesInner.to_json())

# convert the object into a dict
request_session_create_resources_inner_dict = request_session_create_resources_inner_instance.to_dict()
# create an instance of RequestSessionCreateResourcesInner from a dict
request_session_create_resources_inner_from_dict = RequestSessionCreateResourcesInner.from_dict(request_session_create_resources_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


