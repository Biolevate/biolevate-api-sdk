# CollectionLabel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**color** | **str** |  | [optional]
**created_time** | **int** |  | [optional]
**id** | [**CollectionLabelId**](CollectionLabelId.md) |  | [optional]
**name** | **str** |  | [optional]
**workspace_id** | **UUID** |  | [optional]

## Example

```python
from biolevate_client.models.collection_label import CollectionLabel

# TODO update the JSON string below
json = "{}"
# create an instance of CollectionLabel from a JSON string
collection_label_instance = CollectionLabel.from_json(json)
# print the JSON string representation of the object
print(CollectionLabel.to_json())

# convert the object into a dict
collection_label_dict = collection_label_instance.to_dict()
# create an instance of CollectionLabel from a dict
collection_label_from_dict = CollectionLabel.from_dict(collection_label_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
