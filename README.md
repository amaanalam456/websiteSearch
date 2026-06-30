# NovaDash — Section-Aware Chatbot Website

A Flask website with an AI chatbot that answers questions based on which section of the page the user is currently reading.

## Project Structure

```
chatbot-website/
├── app.py                  # Flask backend + Claude API
├── requirements.txt
├── templates/
│   └── index.html          # Multi-section webpage
└── static/
    ├── css/style.css       # Styles for page + chatbot
    └── js/chat.js          # Section detection + chat UI
```

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your Anthropic API key**
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```

3. **Run the server**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://localhost:5000
   ```

## How It Works

### Section Detection (Frontend)
The JavaScript uses the **Intersection Observer API** to detect which section the user is scrolling through. Each `<section>` tag has a `data-section` attribute (`hero`, `features`, `pricing`, `faq`). When a section is 40%+ visible, it becomes "active."

### Section-Aware Responses (Backend)
`app.py` defines a dictionary `SECTION_CONTEXTS` mapping each section name to a specific system prompt. When the user sends a message:
- The frontend sends `{ message, section, history }` to `/chat`
- The backend selects the matching system prompt
- Claude responds with section-specific knowledge

### Sections & Their Context
| Section    | What the bot knows about |
|------------|--------------------------|
| `hero`     | Product overview, value proposition, free trial |
| `features` | All 6 features in detail |
| `pricing`  | All 3 plans, prices, what's included |
| `faq`      | Common questions and answers |
| `general`  | Fallback for unrecognized sections |

## Customizing for Your Website

1. **Change the sections** — Update `data-section` attributes in `index.html` and add matching entries in `SECTION_CONTEXTS` in `app.py`.

2. **Update section content** — Edit the system prompt strings in `SECTION_CONTEXTS` to reflect your actual product info.

3. **Add more sections** — Just add a new `<section data-section="your-section">` in HTML and a matching key in the `SECTION_CONTEXTS` dict.
