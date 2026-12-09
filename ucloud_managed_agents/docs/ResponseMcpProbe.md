# ResponseMcpProbe


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**status** | **str** |  | 
**tools** | [**List[ResponseMcpProbeToolsInner]**](ResponseMcpProbeToolsInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_mcp_probe import ResponseMcpProbe

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseMcpProbe from a JSON string
response_mcp_probe_instance = ResponseMcpProbe.from_json(json)
# print the JSON string representation of the object
print(ResponseMcpProbe.to_json())

# convert the object into a dict
response_mcp_probe_dict = response_mcp_probe_instance.to_dict()
# create an instance of ResponseMcpProbe from a dict
response_mcp_probe_from_dict = ResponseMcpProbe.from_dict(response_mcp_probe_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


