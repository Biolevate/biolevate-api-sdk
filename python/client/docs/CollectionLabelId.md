# CollectionLabelId


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entity_type** | **str** |  | [optional]
**id** | **UUID** |  | [optional]

## Example

```python
from biolevate_client.models.collection_label_id import CollectionLabelId

# TODO update the JSON string below
json = "{}"
# create an instance of CollectionLabelId from a JSON string
collection_label_id_instance = CollectionLabelId.from_json(json)
# print the JSON string representation of the object
print(CollectionLabelId.to_json())

# convert the object into a dict
collection_label_id_dict = collection_label_id_instance.to_dict()
# create an instance of CollectionLabelId from a dict
collection_label_id_from_dict = CollectionLabelId.from_dict(collection_label_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
