# RequestImportGithubSkillsApi


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repo** | [**RequestImportGithubSkillsApiRepo**](RequestImportGithubSkillsApiRepo.md) |  | 
**selected** | [**List[RequestImportGithubSkillsApiSelectedInner]**](RequestImportGithubSkillsApiSelectedInner.md) |  | 

## Example

```python
from ucloud_managed_agents.models.request_import_github_skills_api import RequestImportGithubSkillsApi

# TODO update the JSON string below
json = "{}"
# create an instance of RequestImportGithubSkillsApi from a JSON string
request_import_github_skills_api_instance = RequestImportGithubSkillsApi.from_json(json)
# print the JSON string representation of the object
print(RequestImportGithubSkillsApi.to_json())

# convert the object into a dict
request_import_github_skills_api_dict = request_import_github_skills_api_instance.to_dict()
# create an instance of RequestImportGithubSkillsApi from a dict
request_import_github_skills_api_from_dict = RequestImportGithubSkillsApi.from_dict(request_import_github_skills_api_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


