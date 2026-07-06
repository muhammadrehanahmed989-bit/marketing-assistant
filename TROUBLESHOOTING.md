# 🔧 Troubleshooting Guide

Common issues and solutions for the AI Marketing Assistant.

## Table of Contents

1. [Installation Issues](#installation-issues)
2. [API Issues](#api-issues)
3. [Application Issues](#application-issues)
4. [Performance Issues](#performance-issues)
5. [Deployment Issues](#deployment-issues)
6. [Getting Help](#getting-help)

---

## Installation Issues

### Problem: `pip install` fails

**Error**: `ERROR: Could not find a version that satisfies the requirement`

**Solutions**:
1. Update pip:
   ```bash
   pip install --upgrade pip
   ```

2. Use a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Check Python version (need 3.8+):
   ```bash
   python --version
   ```

### Problem: Permission denied during installation

**Error**: `ERROR: Permission denied`

**Solutions**:
1. Use virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Or use `--user` flag:
   ```bash
   pip install --user -r requirements.txt
   ```

### Problem: Module not found after installation

**Error**: `ModuleNotFoundError: No module named 'streamlit'`

**Solutions**:
1. Verify installation:
   ```bash
   pip list | grep streamlit
   ```

2. Reinstall:
   ```bash
   pip uninstall streamlit
   pip install streamlit==1.28.1
   ```

3. Check virtual environment is activated:
   ```bash
   which python  # Should show venv path
   ```

---

## API Issues

### Problem: "Invalid API key"

**Error**: `AuthenticationError: Incorrect API key provided`

**Solutions**:
1. Verify API key format:
   - Should start with `sk-`
   - Should be at least 48 characters

2. Check environment variable:
   ```bash
   echo $OPENAI_API_KEY
   ```

3. Verify in `.env` file:
   ```bash
   cat .env
   ```

4. Get new key from [platform.openai.com](https://platform.openai.com/account/api-keys)

### Problem: "API key not found"

**Error**: `openai.error.AuthenticationError: No API key provided`

**Solutions**:
1. Set environment variable:
   ```bash
   export OPENAI_API_KEY="your-key-here"
   ```

2. Or create `.env` file:
   ```bash
   echo 'OPENAI_API_KEY=your-key-here' > .env
   ```

3. Or modify `app.py` to load from `.env`:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```

### Problem: "Rate limit exceeded"

**Error**: `RateLimitError: Rate limit exceeded`

**Solutions**:
1. Wait a few minutes before retrying

2. Upgrade to paid plan for higher limits

3. Implement retry logic:
   ```python
   import time
   time.sleep(60)  # Wait 60 seconds
   ```

4. Use a cheaper model:
   - Switch from `gpt-5` to `gpt-5-mini`
   - Or use `gpt-5-nano`

### Problem: "Insufficient credits"

**Error**: `InsufficientQuotaError: You exceeded your current quota`

**Solutions**:
1. Check usage at [platform.openai.com/account/usage](https://platform.openai.com/account/usage)

2. Add payment method:
   - Go to Billing settings
   - Add credit card

3. Set usage limits:
   - Go to Billing → Usage limits
   - Set hard limit to prevent overspending

### Problem: "Model not found"

**Error**: `NotFoundError: The model 'gpt-5' does not exist`

**Solutions**:
1. Check available models:
   ```python
   from openai import OpenAI
   client = OpenAI()
   models = client.models.list()
   for model in models:
       print(model.id)
   ```

2. Use a different model:
   - `gpt-5-mini` (recommended)
   - `gpt-5-nano`
   - `claude-haiku-4-5`

3. Verify model name spelling

---

## Application Issues

### Problem: Streamlit not starting

**Error**: `streamlit: command not found`

**Solutions**:
1. Install Streamlit:
   ```bash
   pip install streamlit==1.28.1
   ```

2. Use full path:
   ```bash
   python -m streamlit run app.py
   ```

3. Check if in virtual environment:
   ```bash
   source venv/bin/activate
   streamlit run app.py
   ```

### Problem: Port already in use

**Error**: `Address already in use`

**Solutions**:
1. Use different port:
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. Kill process using port 8501:
   ```bash
   # On Linux/Mac
   lsof -i :8501
   kill -9 <PID>
   
   # On Windows
   netstat -ano | findstr :8501
   taskkill /PID <PID> /F
   ```

### Problem: Content not generating

**Error**: No error, but no output appears

**Solutions**:
1. Check browser console for errors (F12)

2. Verify API key is set:
   ```bash
   echo $OPENAI_API_KEY
   ```

3. Check Streamlit logs:
   ```bash
   streamlit run app.py --logger.level=debug
   ```

4. Test API directly:
   ```python
   from openai import OpenAI
   client = OpenAI()
   response = client.chat.completions.create(
       model="gpt-5-mini",
       messages=[{"role": "user", "content": "Hello"}]
   )
   print(response.choices[0].message.content)
   ```

### Problem: UI not displaying correctly

**Error**: Broken layout or missing styles

**Solutions**:
1. Clear browser cache:
   - Ctrl+Shift+Delete (Windows/Linux)
   - Cmd+Shift+Delete (Mac)

2. Try different browser

3. Check browser console for CSS errors

4. Verify Streamlit version:
   ```bash
   streamlit --version
   ```

### Problem: Download button not working

**Error**: Download fails or file is empty

**Solutions**:
1. Check browser download settings

2. Verify content is generated before downloading

3. Try different browser

4. Check disk space

---

## Performance Issues

### Problem: Slow content generation

**Error**: Takes more than 10 seconds to generate

**Solutions**:
1. Switch to faster model:
   - Use `gpt-5-nano` instead of `gpt-5`
   - Or use `gpt-5-mini`

2. Check internet connection:
   ```bash
   ping api.openai.com
   ```

3. Check API status:
   - Visit [status.openai.com](https://status.openai.com)

4. Reduce max tokens:
   ```python
   max_tokens=300  # Instead of 500
   ```

### Problem: High memory usage

**Error**: Application crashes or becomes unresponsive

**Solutions**:
1. Reduce session state:
   ```python
   # Clear old content
   if len(st.session_state.generated_content) > 10:
       st.session_state.generated_content.clear()
   ```

2. Use streaming instead of buffering

3. Restart application:
   ```bash
   # Stop with Ctrl+C
   streamlit run app.py
   ```

### Problem: Timeout errors

**Error**: `TimeoutError: Request timed out`

**Solutions**:
1. Increase timeout:
   ```python
   client = OpenAI(timeout=60.0)  # 60 seconds
   ```

2. Check network connection

3. Try again later (API might be slow)

4. Use faster model

---

## Deployment Issues

### Problem: Streamlit Cloud deployment fails

**Error**: Deployment fails or app crashes

**Solutions**:
1. Check `requirements.txt`:
   ```bash
   cat requirements.txt
   ```

2. Verify secrets are set:
   - Go to app settings
   - Check "Secrets" section
   - Ensure `OPENAI_API_KEY` is present

3. Check logs:
   - Click "Manage app"
   - View "Logs"

4. Test locally first:
   ```bash
   streamlit run app.py
   ```

### Problem: Docker build fails

**Error**: `ERROR: failed to solve with frontend dockerfile.v0`

**Solutions**:
1. Check Dockerfile syntax:
   ```bash
   docker build -t test .
   ```

2. Verify requirements.txt exists:
   ```bash
   ls requirements.txt
   ```

3. Check Python version:
   ```dockerfile
   FROM python:3.11-slim
   ```

4. Build with verbose output:
   ```bash
   docker build --progress=plain -t test .
   ```

### Problem: Heroku deployment fails

**Error**: `Push rejected`

**Solutions**:
1. Check Procfile:
   ```bash
   cat Procfile
   ```

2. Verify runtime.txt:
   ```bash
   cat runtime.txt
   ```

3. Check logs:
   ```bash
   heroku logs --tail
   ```

4. Ensure git is initialized:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

---

## Getting Help

### Before Asking for Help

1. **Check this guide** - Your issue might be covered above

2. **Search online** - Google the error message

3. **Check logs** - Look for detailed error messages:
   ```bash
   streamlit run app.py --logger.level=debug
   ```

4. **Test in isolation** - Create a minimal example

### Where to Get Help

1. **GitHub Issues**
   - [Report a bug](https://github.com/yourusername/ai-marketing-assistant/issues)
   - Search existing issues first

2. **Streamlit Community**
   - [Streamlit Discuss](https://discuss.streamlit.io)
   - [Streamlit GitHub](https://github.com/streamlit/streamlit)

3. **OpenAI Support**
   - [OpenAI Help Center](https://help.openai.com)
   - [OpenAI Community](https://community.openai.com)

4. **Stack Overflow**
   - Tag: `streamlit`, `openai-api`
   - Search before posting

### Providing Good Bug Reports

Include:
1. **Error message** (full traceback)
2. **Steps to reproduce**
3. **Expected behavior**
4. **Actual behavior**
5. **Environment**:
   ```bash
   python --version
   pip list
   ```

Example:
```
**Error**: AuthenticationError: Incorrect API key provided
**Steps**:
1. Set OPENAI_API_KEY
2. Click "Generate Caption"
3. Error appears

**Expected**: Caption should generate
**Actual**: Error message appears

**Environment**:
- Python 3.11
- Streamlit 1.28.1
- OpenAI 1.3.5
```

---

## FAQ

### Q: Can I use free OpenAI API?
**A**: No, the API requires a paid account. Free trial credits expire after 3 months.

### Q: What's the cheapest model?
**A**: `gpt-5-nano` at $0.05 per 1M input tokens.

### Q: Can I use this with Azure OpenAI?
**A**: Yes, see [API_INTEGRATION.md](API_INTEGRATION.md#azure-openai)

### Q: How do I deploy for free?
**A**: Use Streamlit Cloud (free for public repos).

### Q: Can I run this locally without internet?
**A**: No, it requires OpenAI API access.

### Q: How do I increase the output length?
**A**: Increase `max_tokens` in `app.py`:
```python
max_tokens=1000  # Instead of 500
```

### Q: Can I add more features?
**A**: Yes! Fork the repo and submit a pull request.

---

**Still stuck? Check the [README](README.md) or [API Integration Guide](API_INTEGRATION.md)**
