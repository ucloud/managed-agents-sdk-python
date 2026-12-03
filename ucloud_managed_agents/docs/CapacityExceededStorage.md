# CapacityExceededStorage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource** | **str** |  | 
**scope** | **str** |  | 
**used_bytes** | **int** |  | 
**limit_bytes** | **int** |  | 
**requested_bytes** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.capacity_exceeded_storage import CapacityExceededStorage

# TODO update the JSON string below
json = "{}"
# create an instance of CapacityExceededStorage from a JSON string
capacity_exceeded_storage_instance = CapacityExceededStorage.from_json(json)
# print the JSON string representation of the object
print(CapacityExceededStorage.to_json())

# convert the object into a dict
capacity_exceeded_storage_dict = capacity_exceeded_storage_instance.to_dict()
# create an instance of CapacityExceededStorage from a dict
capacity_exceeded_storage_from_dict = CapacityExceededStorage.from_dict(capacity_exceeded_storage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


