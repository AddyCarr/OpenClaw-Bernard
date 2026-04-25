# SDKs

Retell provides SDKs for Node.js and Python to interact with their API.

## Installation

```bash
# Node.js
npm install retell-sdk

# Python
pip install retell
```

## Node.js Usage

```typescript
import Retell from 'retell-sdk';

const retell = new Retell({
  apiKey: process.env.RETELL_API_KEY
});
```

## Python Usage

```python
from retell import Retell

client = Retell(api_key="your-api-key")
```

For full SDK documentation, visit the [Retell API References](/api-references).