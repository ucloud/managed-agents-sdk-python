# ResponseGithubScanCandidatesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** |  | 
**name** | **str** |  | 
**description** | **str** |  | 
**file_count** | **int** |  | 
**size_bytes** | **int** |  | 
**valid** | **bool** |  | 
**error** | **str** |  | 
**existing_skill_id** | **str** |  | 
**has_update** | **bool** |  | 

## Example

```python
from ucloud_managed_agents.models.response_github_scan_candidates_inner import ResponseGithubScanCandidatesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ResponseGithubScanCandidatesInner from a JSON string
response_github_scan_candidates_inner_instance = ResponseGithubScanCandidatesInner.from_json(json)
# print the JSON string representation of the object
print(ResponseGithubScanCandidatesInner.to_json())

# convert the object into a dict
response_github_scan_candidates_inner_dict = response_github_scan_candidates_inner_instance.to_dict()
# create an instance of ResponseGithubScanCandidatesInner from a dict
response_github_scan_candidates_inner_from_dict = ResponseGithubScanCandidatesInner.from_dict(response_github_scan_candidates_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


