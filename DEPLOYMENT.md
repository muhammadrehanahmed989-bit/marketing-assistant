# 🚀 Deployment Guide

This guide covers various deployment options for the AI Marketing Assistant.

## Table of Contents

1. [Streamlit Cloud](#streamlit-cloud-recommended)
2. [Docker](#docker)
3. [Heroku](#heroku)
4. [AWS](#aws)
5. [Azure](#azure)
6. [Self-Hosted](#self-hosted)

---

## Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy your app. It's free for public repositories.

### Prerequisites

- GitHub account
- Public GitHub repository with your code
- OpenAI API key

### Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/ai-marketing-assistant.git
   git push -u origin main
   ```

2. **Go to Streamlit Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your GitHub repository
   - Choose the branch and file (`app.py`)

3. **Add Secrets**
   - In the deployment settings, go to "Secrets"
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY = "your_api_key_here"
     ```

4. **Deploy**
   - Click "Deploy"
   - Your app will be live in minutes!

### Access Your App

Your app will be available at: `https://your-username-ai-marketing-assistant.streamlit.app`

---

## Docker

Deploy using Docker containers for maximum portability.

### Prerequisites

- Docker installed
- Docker Hub account (optional, for sharing images)

### Build and Run Locally

```bash
# Build the image
docker build -t ai-marketing-assistant:latest .

# Run the container
docker run -p 8501:8501 \
  -e OPENAI_API_KEY=your_api_key_here \
  ai-marketing-assistant:latest
```

Access at: `http://localhost:8501`

### Deploy to Docker Hub

```bash
# Tag the image
docker tag ai-marketing-assistant:latest yourusername/ai-marketing-assistant:latest

# Push to Docker Hub
docker push yourusername/ai-marketing-assistant:latest

# Others can run it with:
docker run -p 8501:8501 \
  -e OPENAI_API_KEY=your_api_key_here \
  yourusername/ai-marketing-assistant:latest
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    restart: unless-stopped
```

Run with:
```bash
docker-compose up
```

---

## Heroku

Deploy to Heroku for a managed hosting solution.

### Prerequisites

- Heroku account
- Heroku CLI installed
- Git repository

### Steps

1. **Create Procfile**
   ```
   web: streamlit run app.py --logger.level=error
   ```

2. **Create runtime.txt**
   ```
   python-3.11.0
   ```

3. **Initialize Heroku**
   ```bash
   heroku login
   heroku create your-app-name
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set OPENAI_API_KEY=your_api_key_here
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

6. **View Logs**
   ```bash
   heroku logs --tail
   ```

### Access Your App

Your app will be available at: `https://your-app-name.herokuapp.com`

---

## AWS

Deploy using AWS services like EC2 or Elastic Beanstalk.

### Option 1: EC2

1. **Launch EC2 Instance**
   - Choose Ubuntu 22.04 LTS
   - Configure security group (allow port 8501)

2. **SSH into Instance**
   ```bash
   ssh -i your-key.pem ubuntu@your-instance-ip
   ```

3. **Install Dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv
   ```

4. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/ai-marketing-assistant.git
   cd ai-marketing-assistant
   ```

5. **Setup Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

6. **Set Environment Variables**
   ```bash
   export OPENAI_API_KEY=your_api_key_here
   ```

7. **Run with Systemd**
   Create `/etc/systemd/system/streamlit.service`:
   ```ini
   [Unit]
   Description=Streamlit AI Marketing Assistant
   After=network.target

   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/home/ubuntu/ai-marketing-assistant
   Environment="OPENAI_API_KEY=your_api_key_here"
   ExecStart=/home/ubuntu/ai-marketing-assistant/venv/bin/streamlit run app.py --server.port=8501
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

   Start the service:
   ```bash
   sudo systemctl start streamlit
   sudo systemctl enable streamlit
   ```

### Option 2: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 ai-marketing-assistant

# Create environment
eb create ai-marketing-assistant-env

# Set environment variables
eb setenv OPENAI_API_KEY=your_api_key_here

# Deploy
eb deploy

# Open
eb open
```

---

## Azure

Deploy to Azure App Service.

### Steps

1. **Create Azure Account** and install Azure CLI

2. **Create Resource Group**
   ```bash
   az group create --name ai-marketing-rg --location eastus
   ```

3. **Create App Service Plan**
   ```bash
   az appservice plan create \
     --name ai-marketing-plan \
     --resource-group ai-marketing-rg \
     --sku B1 --is-linux
   ```

4. **Create Web App**
   ```bash
   az webapp create \
     --resource-group ai-marketing-rg \
     --plan ai-marketing-plan \
     --name ai-marketing-assistant \
     --runtime "PYTHON:3.11"
   ```

5. **Deploy Code**
   ```bash
   az webapp deployment source config-zip \
     --resource-group ai-marketing-rg \
     --name ai-marketing-assistant \
     --src deployment.zip
   ```

6. **Set Environment Variables**
   ```bash
   az webapp config appsettings set \
     --resource-group ai-marketing-rg \
     --name ai-marketing-assistant \
     --settings OPENAI_API_KEY=your_api_key_here
   ```

---

## Self-Hosted

Deploy on your own server or VPS.

### Prerequisites

- Server with Linux (Ubuntu recommended)
- SSH access
- Domain name (optional)

### Steps

1. **SSH into Server**
   ```bash
   ssh user@your-server-ip
   ```

2. **Install Dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv nginx
   ```

3. **Clone Repository**
   ```bash
   git clone https://github.com/yourusername/ai-marketing-assistant.git
   cd ai-marketing-assistant
   ```

4. **Setup Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Configure Nginx Reverse Proxy**
   Create `/etc/nginx/sites-available/ai-marketing`:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://localhost:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_cache_bypass $http_upgrade;
       }
   }
   ```

6. **Enable Site**
   ```bash
   sudo ln -s /etc/nginx/sites-available/ai-marketing /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

7. **Setup SSL with Let's Encrypt**
   ```bash
   sudo apt install certbot python3-certbot-nginx
   sudo certbot --nginx -d your-domain.com
   ```

8. **Run Streamlit**
   ```bash
   export OPENAI_API_KEY=your_api_key_here
   streamlit run app.py --server.port=8501
   ```

---

## Performance Optimization

### Caching

Add to `app.py`:
```python
@st.cache_data
def cached_generate_content(prompt):
    return generate_content(prompt)
```

### Load Balancing

For high traffic, use:
- Nginx load balancer
- AWS Application Load Balancer
- Kubernetes (for scaling)

### Database

For persistent storage, add:
- PostgreSQL
- MongoDB
- Redis for caching

---

## Monitoring & Logging

### Application Monitoring

- **Streamlit Cloud**: Built-in analytics
- **Self-hosted**: Use Prometheus + Grafana
- **AWS**: CloudWatch
- **Azure**: Application Insights

### Error Tracking

- Sentry for error reporting
- LogRocket for session replay
- Datadog for comprehensive monitoring

---

## Security Best Practices

1. **Never commit API keys** - Use environment variables
2. **Use HTTPS** - Always encrypt traffic
3. **Rate limiting** - Prevent abuse
4. **Input validation** - Sanitize user inputs
5. **CORS configuration** - Restrict access
6. **Regular updates** - Keep dependencies current

---

## Troubleshooting

### Port Already in Use
```bash
lsof -i :8501
kill -9 <PID>
```

### Memory Issues
- Increase server RAM
- Optimize model selection
- Implement caching

### Slow Performance
- Use faster model (gpt-5-nano)
- Enable caching
- Add CDN for static assets

---

## Support

For deployment issues:
- Check Streamlit [documentation](https://docs.streamlit.io/deploy)
- Review OpenAI [API docs](https://platform.openai.com/docs)
- Join [Streamlit community](https://discuss.streamlit.io)

---

**Happy Deploying! 🚀**
