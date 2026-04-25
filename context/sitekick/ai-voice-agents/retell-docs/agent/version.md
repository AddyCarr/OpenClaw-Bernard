# Setup versioning for agents

Versioning is used to enable the ability to update the agent while keeping an old version unchanged for production use.

It has two main purposes:

1. **Lock in configuration**: published versions cannot be changed, and you can specify a particular version to use for a phone number to lock in the agent configuration.
2. **Version control & history**: you can create a draft version from past versions, and modify it. It tracks your version history, so you can see the changes you made to the agent, and revert to a previous version if needed.

For the agent created, the agent (and the corresponding retell\_llm or conversation flow) has a version number. This version number is used to determine the version of the agent.

Currently Retell automatically updates the version number of the agent when the agent is published via the "Deployment" button in the dashboard.
The version number is a monotonically increasing integer. Both the agent and the corresponding retell\_llm or conversation flow have the same version number.

## Version Number Example

* `0`: Initial version of the agent, first published version.
* `1`: Second published version of the agent.
* `2`: Current version of the agent.

Note that published versions cannot be changed. Only the latest version can be changed.

## How to generate versions of an agent

You can generate a new version of an agent by clicking the "Deployment" button in the upper right corner of the agent page. This will create a new version of the agent and the corresponding retell\_llm or conversation flow.

See the picture below for more details:

<img src="https://mintcdn.com/retellai/_FxJdxv7mQoPqyGs/images/version/deployment.png?fit=max&auto=format&n=_FxJdxv7mQoPqyGs&q=85&s=c2a908c9524d57b23b2c84347efe39bd" width="1138" height="590" data-path="images/version/deployment.png" />

After clicking the "Deployment" button, you will see a modal. Here you can give an optional version title, and attach phone numbers for production use.

<img src="https://mintcdn.com/retellai/_FxJdxv7mQoPqyGs/images/version/deployment-modal.png?fit=max&auto=format&n=_FxJdxv7mQoPqyGs&q=85&s=991262541a9372634acffee378ff0400" width="1264" height="722" data-path="images/version/deployment-modal.png" />

Note: Even if you do not attach phone numbers here, you can still attach phone number to agents via the "Phone Numbers" tab in the dashboard.

## How to view old versions

<Warning> Once a version is published, the agent configuration for that version cannot be changed. You can view it and create a draft version from it. </Warning>

You can view old versions by clicking on the Clock icon in the upper right corner of the agent page.

<img src="https://mintcdn.com/retellai/_FxJdxv7mQoPqyGs/images/version/view-old-versions.png?fit=max&auto=format&n=_FxJdxv7mQoPqyGs&q=85&s=ca67c06cf6593c59389ab4e779b733d2" width="1714" height="248" data-path="images/version/view-old-versions.png" />

You will see a list of all the versions of the agent. Clicking on the version will open the old version of the agent.

One way to attach phone numbers to old versions is to use the "Update Deployment" button after clicking on the version.
See the picture below for more details:

<img src="https://mintcdn.com/retellai/_FxJdxv7mQoPqyGs/images/version/attach-phone-numbers.png?fit=max&auto=format&n=_FxJdxv7mQoPqyGs&q=85&s=ee55af1aa6f11fb7c885b01a4ac44bc7" width="1178" height="845" data-path="images/version/attach-phone-numbers.png" />

After you click the "Update Deployment" button, you will see a modal. Here you can attach phone numbers for production use.
The modal works the same way as the "Deployment" modal.

Note: Alternatively, you can also attach phone numbers to old versions and existing draft versions via the "Phone Numbers" tab in the dashboard.

## Using the Phone Numbers tab

You can use the "Phone Numbers" tab to attach phone numbers to old versions and existing draft versions.

See the picture below for more details:

<img src="https://mintcdn.com/retellai/_FxJdxv7mQoPqyGs/images/version/deployment.png?fit=max&auto=format&n=_FxJdxv7mQoPqyGs&q=85&s=c2a908c9524d57b23b2c84347efe39bd" width="1138" height="590" data-path="images/version/deployment.png" />

If you select `Draft`, it will always fetch the latest version of the agent.

## How to use version numbers

You can use the version number to determine the version of the agent.
It can be used as a parameter in the get\_agent or get\_retell\_llm API, or in creating calls such as create\_web\_call.
It can also be used as a parameter in create\_phone\_number to ensure the phone uses the correct version of the agent.

If you are using the Retell SDK, the version number will default to the latest version of the agent if not specified.

For example:

```python theme={null}
get_agent(version=2) # Gets the version with version number 2.
get_agent() # Gets the latest version of the agent.
```