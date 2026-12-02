# ResponseGithubScan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repo** | [**ResponseGithubScanRepo**](ResponseGithubScanRepo.md) |  | 
**candidates** | [**List[ResponseGithubScanCandidatesInner]**](ResponseGithubScanCandidatesInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.response_github_scan import ResponseGithubScan

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubScan from a JSON string
response_github_scan_instance = ResponseGithubScan.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubScan.to_json())

# convert the object into a dict
response_github_scan_dict = response_github_scan_instance.to_dict()
# create an instance of ResponseGithubScan from a dict
response_github_scan_from_dict = ResponseGithubScan.from_dict(response_github_scan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


