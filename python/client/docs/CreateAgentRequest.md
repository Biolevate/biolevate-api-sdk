# CreateAgentRequest

Request to schedule a new agent run

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**completion_config** | [**AgentCompletionConfig**](AgentCompletionConfig.md) |  | [optional]
**config** | [**JobLaunchConfig**](JobLaunchConfig.md) |  | [optional]
**conversation_id_valid** | **bool** |  | [optional]
**conversation_id** | **UUID** | Stateful only: continue an existing server session. Omit to start a new conversation. Must not be set for stateless runs. | [optional]
**files** | [**FilesInput**](FilesInput.md) |  | [optional]
**history_input_valid** | **bool** |  | [optional]
**max_iterations** | **int** | Hard cap on the number of agent-loop iterations | [optional]
**message** | **str** | Stateful mode: the new user message for this turn. Prior turns are loaded server-side from &#x60;conversationId&#x60;. Mutually exclusive with &#x60;messages&#x60;.  | [optional]
**messages** | [**List[AgentInput]**](AgentInput.md) | Stateless mode: full client-owned transcript (USER, ASSISTANT, SYSTEM). Mutually exclusive with &#x60;message&#x60;. The last USER item is the question for this run.  | [optional]
**output_model_schema** | **object** |  | [optional]

## Example

```python
from biolevate_client.models.create_agent_request import CreateAgentRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAgentRequest from a JSON string
create_agent_request_instance = CreateAgentRequest.from_json(json)
# print the JSON string representation of the object
print(CreateAgentRequest.to_json())

# convert the object into a dict
create_agent_request_dict = create_agent_request_instance.to_dict()
# create an instance of CreateAgentRequest from a dict
create_agent_request_from_dict = CreateAgentRequest.from_dict(create_agent_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
