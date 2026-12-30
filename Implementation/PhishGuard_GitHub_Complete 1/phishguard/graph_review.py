"""Optional delegated Microsoft Graph Inbox reviewer, read-only, interactive sign-in."""
import os
import html
import re
import requests
from azure.identity import DeviceCodeCredential


def main():
    tenant = os.environ['AZURE_TENANT_ID']
    client = os.environ['AZURE_CLIENT_ID']
    api_key = os.environ['API_KEY']
    base = os.getenv('PHISHGUARD_URL', 'http://127.0.0.1:8000').rstrip('/')
    if not base.startswith('http://127.0.0.1:') and not base.startswith('https://'):
        raise ValueError('Use local loopback or HTTPS scoring endpoint')
    credential = DeviceCodeCredential(tenant_id=tenant, client_id=client)
    token = credential.get_token('Mail.Read').token
    headers = {'Authorization': 'Bearer ' + token, 'Prefer': 'outlook.body-content-type="text"'}
    url = 'https://graph.microsoft.com/v1.0/me/mailFolders/inbox/messages'
    params = {'$top': 10, '$select': 'id,subject,body,receivedDateTime', '$orderby': 'receivedDateTime desc'}
    response = requests.get(url, headers=headers, params=params, timeout=20)
    response.raise_for_status()
    for msg in response.json().get('value', []):
        body = (msg.get('body') or {}).get('content') or ''
        # Graph text preference should return text; strip markup defensively.
        body = html.unescape(re.sub(r'<[^>]+>', ' ', body))[:50000]
        subject = (msg.get('subject') or '')[:1000]
        result = requests.post(base + '/v1/predict', headers={'X-API-Key': api_key},
                               json={'subject': subject, 'body': body}, timeout=20)
        result.raise_for_status()
        prediction = result.json()
        # Avoid printing raw email bodies or identifiers.
        print(msg.get('receivedDateTime'), 'risk=', prediction['phishing_score'],
              'review=', prediction['flagged_for_review'])
    print('Read-only scan complete. No messages were modified.')

if __name__ == '__main__':
    main()
