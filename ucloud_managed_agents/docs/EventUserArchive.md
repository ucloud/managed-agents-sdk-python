# EventUserArchive


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | 
**id** | **str** |  | 
**processed_at** | **str** |  | 
**input_event_id** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.event_user_archive import EventUserArchive

# TODO update the JSON string below
json = "{}"
# create an instance of EventUserArchive from a JSON string
event_user_archive_instance = EventUserArchive.from_json(json)
# print the JSON string representation of the object
print(EventUserArchive.to_json())

# convert the object into a dict
event_user_archive_dict = event_user_archive_instance.to_dict()
# create an instance of EventUserArchive from a dict
event_user_archive_from_dict = EventUserArchive.from_dict(event_user_archive_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


