# Flask Voting System (SQLite)

A premium, modern voting application built with Flask and SQLite. It features a stunning glassmorphism UI, real-time-like animations, and secure one-vote-per-user logic.

## 🚀 Features

- **Modern UI**: Sleek dark mode design with glassmorphism effects and smooth transitions.
- **Secure Voting**: Prevents multiple votes from the same user by tracking IP addresses.
- **Dynamic Results**: Real-time calculation of percentages with animated progress bars.
- **Persistent Storage**: Uses SQLite to store polls, options, and vote records.
- **Responsive**: Fully functional on mobile and desktop devices.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **ORM**: Flask-SQLAlchemy (SQLite)
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design System), JavaScript

## 🧠 Logic & Workflow

### 1. Database Schema
- **Poll**: Stores the main question and creation timestamp.
- **Option**: Stores the text for each choice and maps it to a specific poll. It also maintains a `votes_count`.
- **VoteRecord**: Tracks which IP address has voted in which poll to enforce the "vote once" rule.

### 2. Preventing Double Voting
When a user visits the index page or attempts to vote:
1. The system captures the user's IP via `request.remote_addr`.
2. It checks the `VoteRecord` table for any entry matching both the user's IP and the current `poll_id`.
3. If a record is found, the user is redirected to the results page with a message.
4. If no record is found, the vote is accepted, the option's count is incremented, and a new `VoteRecord` is created.

### 3. Calculating Results
Results are calculated on-the-fly:
- The total number of votes for a poll is summed.
- For each option, the percentage is calculated as `(option_votes / total_votes) * 100`.
- The frontend uses CSS transitions to animate the progress bars once the page loads.

## 🏃 Getting Started

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python app.py
   ```

3. **Visit the app**:
   Open `http://127.0.0.1:5000` in your browser.

## 📁 Project Structure

```text
.
├── app.py              # Main Flask logic & Database models
├── requirements.txt    # Project dependencies
├── static/
│   └── css/
│       └── style.css   # Custom CSS design system
├── templates/
│   ├── base.html       # Shared layout template
│   ├── index.html      # Voting interface
│   └── results.html     # Results visualization
└── README.md           # Documentation
```
