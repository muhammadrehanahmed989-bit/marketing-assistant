# 🔌 API Integration Guide

This guide explains how to integrate the AI Marketing Assistant with external services and APIs.

## Table of Contents

1. [OpenAI API Setup](#openai-api-setup)
2. [Azure OpenAI](#azure-openai)
3. [Custom API Endpoints](#custom-api-endpoints)
4. [Third-Party Integrations](#third-party-integrations)
5. [Webhook Integration](#webhook-integration)

---

## OpenAI API Setup

### Getting Your API Key

1. **Create OpenAI Account**
   - Visit [platform.openai.com](https://platform.openai.com)
   - Sign up or log in

2. **Generate API Key**
   - Go to [API keys](https://platform.openai.com/account/api-keys)
   - Click "Create new secret key"
   - Copy and save securely

3. **Set Up Environment**
   ```bash
   export OPENAI_API_KEY="sk-..."
   ```

### Available Models

| Model | Speed | Cost | Best For |
|-------|-------|------|----------|
| gpt-5-nano | ⚡⚡⚡ | 💰 | High volume, simple tasks |
| gpt-5-mini | ⚡⚡ | 💰💰 | General purpose (recommended) |
| gpt-5 | ⚡ | 💰💰💰 | Complex reasoning |
| claude-haiku-4-5 | ⚡⚡ | 💰💰 | Fast, balanced |
| claude-sonnet-4-6 | ⚡ | 💰💰💰 | High quality |

### Usage Example

```python
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

response = client.chat.completions.create(
    model="gpt-5-mini",
    messages=[
        {"role": "system", "content": "You are a marketing expert."},
        {"role": "user", "content": "Generate an Instagram caption about coffee."}
    ],
    max_tokens=200,
    temperature=0.7
)

print(response.choices[0].message.content)
```

### Pricing

- **Input**: $0.25 per 1M tokens (gpt-5-mini)
- **Output**: $2.00 per 1M tokens (gpt-5-mini)
- **Estimate**: ~$0.001 per generated caption

### Rate Limits

- **Free tier**: 3 requests/minute
- **Paid tier**: 90,000 requests/minute
- **Tokens/minute**: 2,000,000 TPM

---

## Azure OpenAI

### Setup

1. **Create Azure Account**
   - Visit [portal.azure.com](https://portal.azure.com)
   - Create resource group

2. **Create OpenAI Resource**
   - Search for "Azure OpenAI"
   - Create new resource
   - Select region and pricing tier

3. **Deploy Model**
   - Go to Model deployments
   - Deploy gpt-5 or Claude model
   - Note the deployment name

4. **Get Credentials**
   - Endpoint: Found in Keys & Endpoint
   - API Key: Found in Keys & Endpoint

### Configuration

```python
from openai import AzureOpenAI

client = AzureOpenAI(
    api_key="your-api-key",
    api_version="2024-02-15-preview",
    azure_endpoint="https://your-resource.openai.azure.com/"
)

response = client.chat.completions.create(
    model="your-deployment-name",
    messages=[
        {"role": "system", "content": "You are a marketing expert."},
        {"role": "user", "content": "Generate marketing copy."}
    ]
)
```

### Environment Variables

```bash
AZURE_OPENAI_KEY=your-api-key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

---

## Custom API Endpoints

### Using Alternative Providers

```python
from openai import OpenAI

# For any OpenAI-compatible endpoint
client = OpenAI(
    api_key="your-api-key",
    base_url="https://your-custom-endpoint.com/v1"
)

response = client.chat.completions.create(
    model="your-model-name",
    messages=[{"role": "user", "content": "Hello"}]
)
```

### Supported Providers

- **Replicate**: `https://api.replicate.com/v1`
- **Together AI**: `https://api.together.xyz/v1`
- **Ollama**: `http://localhost:11434/v1`
- **LM Studio**: `http://localhost:1234/v1`

---

## Third-Party Integrations

### Slack Integration

```python
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

slack_client = WebClient(token="xoxb-your-token")

def send_to_slack(channel, content):
    try:
        response = slack_client.chat_postMessage(
            channel=channel,
            text=content
        )
        return response["ts"]
    except SlackApiError as e:
        print(f"Error: {e}")
```

### Twitter/X Integration

```python
import tweepy

auth = tweepy.OAuthHandler("consumer_key", "consumer_secret")
auth.set_access_token("access_token", "access_token_secret")
api = tweepy.API(auth)

def post_to_twitter(content):
    api.update_status(content)
    print("Posted to Twitter!")
```

### LinkedIn Integration

```python
from linkedin_api import Linkedin

linkedin = Linkedin("email@example.com", "password")

def post_to_linkedin(content):
    linkedin.post(
        text_content=content,
        post_type="TEXT"
    )
    print("Posted to LinkedIn!")
```

### Email Integration

```python
import smtplib
from email.mime.text import MIMEText

def send_email(recipient, subject, content):
    msg = MIMEText(content)
    msg["Subject"] = subject
    msg["From"] = "your-email@gmail.com"
    msg["To"] = recipient
    
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("your-email@gmail.com", "your-password")
        server.send_message(msg)
```

---

## Webhook Integration

### Receive Content Requests

```python
from flask import Flask, request, jsonify
import os
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/api/generate", methods=["POST"])
def generate_content():
    data = request.json
    
    prompt = data.get("prompt")
    content_type = data.get("type", "caption")
    
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "You are a marketing expert."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=500
    )
    
    return jsonify({
        "status": "success",
        "content": response.choices[0].message.content,
        "type": content_type
    })

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

### Using the Webhook

```bash
# Generate Instagram caption
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Generate an Instagram caption about coffee",
    "type": "instagram"
  }'

# Check health
curl http://localhost:5000/api/health
```

---

## Batch Processing

### Process Multiple Requests

```python
import concurrent.futures
from openai import OpenAI

client = OpenAI(api_key="your-api-key")

def generate_one(topic):
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "You are a marketing expert."},
            {"role": "user", "content": f"Generate caption for: {topic}"}
        ],
        max_tokens=200
    )
    return response.choices[0].message.content

topics = [
    "Coffee shop promotion",
    "New product launch",
    "Customer testimonial",
    "Behind the scenes"
]

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(generate_one, topics))

for topic, result in zip(topics, results):
    print(f"{topic}: {result}\n")
```

---

## Error Handling

### Retry Logic

```python
import time
from openai import OpenAI, RateLimitError

client = OpenAI(api_key="your-api-key")

def generate_with_retry(prompt, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="gpt-5-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200
            )
            return response.choices[0].message.content
        except RateLimitError:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Rate limited. Waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise
```

### Timeout Handling

```python
from openai import OpenAI
import signal

client = OpenAI(
    api_key="your-api-key",
    timeout=30.0  # 30 second timeout
)

def timeout_handler(signum, frame):
    raise TimeoutError("Request timed out")

signal.signal(signal.SIGALRM, timeout_handler)
signal.alarm(30)  # 30 second alarm

try:
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[{"role": "user", "content": "Generate content"}]
    )
finally:
    signal.alarm(0)  # Cancel alarm
```

---

## Monitoring & Analytics

### Track API Usage

```python
import json
from datetime import datetime

class UsageTracker:
    def __init__(self):
        self.usage_log = []
    
    def log_request(self, model, prompt_tokens, completion_tokens, cost):
        self.usage_log.append({
            "timestamp": datetime.now().isoformat(),
            "model": model,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "cost": cost
        })
    
    def save_to_file(self, filename="usage.json"):
        with open(filename, "w") as f:
            json.dump(self.usage_log, f, indent=2)
    
    def get_total_cost(self):
        return sum(log["cost"] for log in self.usage_log)

tracker = UsageTracker()

# After each API call
response = client.chat.completions.create(...)
usage = response.usage
cost = (usage.prompt_tokens * 0.00025 + usage.completion_tokens * 0.002) / 1000
tracker.log_request("gpt-5-mini", usage.prompt_tokens, usage.completion_tokens, cost)
```

---

## Security Best Practices

1. **Never hardcode API keys**
   ```python
   import os
   api_key = os.getenv("OPENAI_API_KEY")
   ```

2. **Use environment variables**
   ```bash
   export OPENAI_API_KEY="sk-..."
   ```

3. **Rotate keys regularly**
   - Change API keys every 90 days
   - Revoke compromised keys immediately

4. **Implement rate limiting**
   ```python
   from ratelimit import limits, sleep_and_retry
   
   @sleep_and_retry
   @limits(calls=10, period=60)
   def generate_content(prompt):
       return client.chat.completions.create(...)
   ```

5. **Validate inputs**
   ```python
   def validate_prompt(prompt):
       if not isinstance(prompt, str):
           raise ValueError("Prompt must be a string")
       if len(prompt) > 5000:
           raise ValueError("Prompt too long")
       return prompt
   ```

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| "Invalid API key" | Check OPENAI_API_KEY environment variable |
| "Rate limit exceeded" | Implement exponential backoff |
| "Connection timeout" | Increase timeout value or check network |
| "Model not found" | Verify model name and availability |

---

## Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Python OpenAI Library](https://github.com/openai/openai-python)

---

**Need help? Check the [Troubleshooting Guide](TROUBLESHOOTING.md)**
