# RequestMcpUserProbe


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**credential_id** | **str** |  | [optional] 

## Example

```python
from ucloud_managed_agents.models.request_mcp_user_probe import RequestMcpUserProbe

# TODO update the JSON string below
json = "{}"
# create an instance of RequestMcpUserProbe from a JSON string
request_mcp_user_probe_instance = RequestMcpUserProbe.from_json(json)
# print the JSON string representation of the object
print(RequestMcpUserProbe.to_json())

# convert the object into a dict
request_mcp_user_probe_dict = request_mcp_user_probe_instance.to_dict()
# create an instance of RequestMcpUserProbe from a dict
request_mcp_user_probe_from_dict = RequestMcpUserProbe.from_dict(request_mcp_user_probe_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


