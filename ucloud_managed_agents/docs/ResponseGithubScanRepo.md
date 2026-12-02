# ResponseGithubScanRepo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**owner** | **str** |  | 
**repo** | **str** |  | 
**ref** | **str** |  | 
**commit_sha** | **str** |  | 
**path** | **str** |  | 
**html_url** | **str** |  | 

## Example

```python
from ucloud_managed_agents.models.response_github_scan_repo import ResponseGithubScanRepo

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubScanRepo from a JSON string
response_github_scan_repo_instance = ResponseGithubScanRepo.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubScanRepo.to_json())

# convert the object into a dict
response_github_scan_repo_dict = response_github_scan_repo_instance.to_dict()
# create an instance of ResponseGithubScanRepo from a dict
response_github_scan_repo_from_dict = ResponseGithubScanRepo.from_dict(response_github_scan_repo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


