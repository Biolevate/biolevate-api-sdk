# Job


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**archived** | **bool** |  | [optional]
**created_time** | **int** |  | [optional]
**error_message** | **str** |  | [optional]
**execution_time** | **float** |  | [optional]
**job_id** | **str** |  | [optional]
**name** | **str** |  | [optional]
**status** | **str** |  | [optional]
**task_type** | **str** |  | [optional]

## Example

```python
from biolevate_client.models.job import Job

# TODO update the JSON string below
json = "{}"
# create an instance of Job from a JSON string
job_instance = Job.from_json(json)
# print the JSON string representation of the object
print(Job.to_json())

# convert the object into a dict
job_dict = job_instance.to_dict()
# create an instance of Job from a dict
job_from_dict = Job.from_dict(job_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
