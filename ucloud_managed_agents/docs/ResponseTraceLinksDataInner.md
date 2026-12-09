# ResponseTraceLinksDataInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_event_id** | **str** |  | 
**trace_id** | **str** |  | 
**state** | **str** |  | 
**exported** | **int** |  | 
**verified** | **int** |  | 
**pending** | **int** |  | 
**failed** | **int** |  | 
**unknown** | **int** |  | 
**drifted** | **int** |  | 
**duplicates_seen** | **int** |  | 
**url** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_trace_links_data_inner import ResponseTraceLinksDataInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseTraceLinksDataInner from a JSON string
response_trace_links_data_inner_instance = ResponseTraceLinksDataInner.from_json(json)
# print the JSON string representation of the object
print(ResponseTraceLinksDataInner.to_json())

# convert the object into a dict
response_trace_links_data_inner_dict = response_trace_links_data_inner_instance.to_dict()
# create an instance of ResponseTraceLinksDataInner from a dict
response_trace_links_data_inner_from_dict = ResponseTraceLinksDataInner.from_dict(response_trace_links_data_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


