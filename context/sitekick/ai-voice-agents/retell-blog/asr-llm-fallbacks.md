# Stronger, Smarter Call Reliability: ASR + LLM Fallbacks

Source: https://www.retellai.com/blog/asr-llm-fallbacks

---

Retell's voice system works like a live chain with three core steps:

**ASR → LLM → TTS**

- **ASR** (automatic speech recognition) listens to the caller and turns their speech into text
- **LLM** (language model) reads that text, understands what was said, and decides what to say back
- **TTS** (text-to-speech) takes that response and turns it into spoken audio the caller hears

## ASR Fallback System

### How It Works

1. **Monitor for lag** - Every 0.1 seconds, compare how much audio sent vs processed
2. **Keep safety net** - Rolling backup of "in-limbo" audio
3. **Swap backup** - When lag > 5 seconds, spin up backup provider

### Result
- No jump, no rewind, no gaps
- From caller's perspective, nothing happened

## LLM Fallback System

### How It Works

1. **Route to deployments with lower latency** - Faster responses
2. **Monitor error rates** - Cut traffic to high-error deployments
3. **Need for speed** - If slow, send request elsewhere
4. **May the best AI model win** - If model fails, switch to another

### Bottom Line

- Not relying on one model or provider
- Constantly routing to best option
- Avoiding what's failing
- Racing for faster responses
- Switching when needed

So even when systems have a bad day, your conversations don't.