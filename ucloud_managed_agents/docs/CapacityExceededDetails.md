# CapacityExceededDetails

429 CAPACITY_EXCEEDED: the cap that was reached (sandboxes / executions of the paying key, executions of the deployment, storage of the calling key).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource** | **str** |  | 
**scope** | **str** |  | 
**key_id** | **str** |  | 
**active** | **int** |  | 
**limit** | **int** |  | 
**held** | **int** |  | 
**used_bytes** | **int** |  | 
**limit_bytes** | **int** |  | 
**requested_bytes** | **int** |  | 

## Example

```python
from ucloud_managed_agents.models.capacity_exceeded_details import CapacityExceededDetails

# TODO update the JSON string below
json = "{}"
# create an instance of CapacityExceededDetails from a JSON string
capacity_exceeded_details_instance = CapacityExceededDetails.from_json(json)
# print the JSON string representation of the object
print(CapacityExceededDetails.to_json())

# convert the object into a dict
capacity_exceeded_details_dict = capacity_exceeded_details_instance.to_dict()
# create an instance of CapacityExceededDetails from a dict
capacity_exceeded_details_from_dict = CapacityExceededDetails.from_dict(capacity_exceeded_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


