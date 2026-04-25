# Send & receive SMS

> A step by step guide to enable SMS capabilities including sending, receiving, and two way conversations

Communication is not bound to voice only. SMS is a common way to communicate with customers. This guide will show you how to enable SMS with Retell Twilio numbers or bring your own Twilio number.

<Warning>SMS capabilities are available for Retell Twilio numbers and custom telephony numbers that have passed A2P applications. Telnyx is not supported yet. For other custom telephony providers, please check your own telephony provider's documentation on how to enable SMS.</Warning>
<Warning>Current SMS capabilities are limited to US numbers only.</Warning>

## Enable SMS capabilities

This step is a prerequisite for sending SMS from your own number during calls and setting up two way SMS conversations. Receiving SMS during calls works out of the box for Retell Twilio numbers without this step.

<Tip>
  If you only need to send SMS during calls and want to skip the A2P application, you can choose to send from an **SMS-approved Retell number** instead. See [Send SMS during call](#send-sms-during-call) for details.
</Tip>

### Option 1: Enable SMS for Retell Twilio Numbers

To enable SMS, it will go through the following application and approval steps:

* Get approved for a business profile (free)
* Get approved for the brand based on business profile ($4 one time application fee for low-volume, $45 one time application fee for standard)
* Get approved for a SMS campaign ($15 one time application fee)

<img src="https://mintcdn.com/retellai/aS6kWND7Eh5Z5FzB/images/sms/sms-application-start.jpeg?fit=max&auto=format&n=aS6kWND7Eh5Z5FzB&q=85&s=3588b8e6b99742eca6040d8196b567f3" width="1104" height="579" data-path="images/sms/sms-application-start.jpeg" />

It can take around 2-3 weeks for the entire application, sometimes longer, as it's a manual review process on the telephony provider side. We will notify you via email when the application is approved or rejected with the reason. If your application is stuck in pending review for over a month, please reach out to support and we will help escalate.

#### Detailed steps

<Steps>
  <Step title="Get approved for a business profile">
    You can reuse an existing business profile or create a new one here. Follow the instructions at [Business Profile](/build/telephony/business-profile) to get approved for a business profile.
  </Step>

  <Step title="Select a brand type and get approved for the brand">
    <Warning>Only one brand can be created per business profile and it cannot be changed once created. If you need to change the brand type, you have to create a new business profile.</Warning>

    Here you get to select two types of brands:

    * Low-volume:
      * $4 one time application fee
      * send fewer than 6,000 message segments per day to the US (2,000 message segments per day to T-Mobile)
    * Standard:
      * $45 one time application fee
      * SMS limit may fall between 6,000 and 400,000 message segments per day to the US (2,000 - 200,000 per day to T-Mobile)

    Depending on your company's type, you might be asked to fill out additional information.
  </Step>

  <Step title="Get approved for a SMS campaign">
    <img src="https://mintcdn.com/retellai/aS6kWND7Eh5Z5FzB/images/sms/sms-campaign-application.jpeg?fit=max&auto=format&n=aS6kWND7Eh5Z5FzB&q=85&s=b2f48780b6f307b7de9ff5b392e36fce" width="495" height="730" data-path="images/sms/sms-campaign-application.jpeg" />

    Here you will fill out the use case, and sample messages you intend to send. Please note that there's very strict rules on SMS, and if your actual traffic doesn't match the sample messages, your number / telephony subaccount might be suspended. Therefore, please be honest and provide answers that match your intended use case. If you ever need to send different SMS messages, you can create a new campaign (check FAQ for more details).
  </Step>
</Steps>

#### Rejected application FAQ

<AccordionGroup>
  <Accordion title="What are some of the common reasons for application rejection?">
    There are a few common reasons for application rejection:

    * the campaign application did not provide detailed information on the use case and sample messages.
    * Opt in workflow was not explained clearly.
    * Business profile or brand was not approved, due to missing or incorrect business information.

    Feel free to read more at [Twilio's A2P 10DLC documentation](https://help.twilio.com/articles/15778026827291-Why-Was-My-A2P-10DLC-Campaign-Registration-Rejected-).
  </Accordion>

  <Accordion title="If my application is rejected, what should I do?">
    Please check the rejection reason and update your application accordingly. If you are rejected at a later stage, you might be able to reuse the previous steps. For example, if your business profile and brand are approved, but the SMS campaign is rejected, you can reuse the business profile and brand approval, and create a new SMS campaign application.
  </Accordion>

  <Accordion title="If my application is rejected, will I get a refund?">
    No, you will not get a refund, as the charge is for the telephony provider's manual review process, and that will be charged regardless of the application outcome.
  </Accordion>

  <Accordion title="How to create a new SMS campaign if I want to change my use case for the number?">
    You can delete the SMS capability on the number (this will not delete your approved business profile and brand, and campaign, those can still be reused), and create a new SMS application with a new campaign while reusing the business profile and brand.
  </Accordion>
</AccordionGroup>

### Option 2: Bring Your Own Twilio Number

If you already have a Twilio number with SMS capabilities enabled, you can integrate it with Retell by following these steps:

<Steps>
  <Step title="Click on Setup SMS Function in Advanced Add-Ons">
    Navigate to your phone number settings in the Retell dashboard and click on the "Setup SMS Function" button under Advanced Add-Ons.
  </Step>

  <Step title="Provide Your Twilio Credentials">
    Enter the following information from your Twilio account:

    * **Account SID**: Your unique Twilio Account identifier
    * **Twilio Auth Token**: Your Twilio authentication token for API access

    <Info>You can find these credentials in your Twilio Console under Account Info.</Info>
  </Step>

  <Step title="Configure SMS Settings">
    Once your credentials are verified, your Twilio number will be integrated with Retell's SMS capabilities. You can then use it for:

    * Sending SMS during calls
    * Setting up two-way SMS conversations (requires enabling `useInboundWebhookOnNumber` on Twilio dashboard for your custom telephony numbers)
  </Step>
</Steps>