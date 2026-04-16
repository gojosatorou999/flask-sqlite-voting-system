import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///voting.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Poll(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(200), nullable=False)
    options = db.relationship('Option', backref='poll', lazy=True, cascade="all, delete-orphan")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Option(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(100), nullable=False)
    votes_count = db.Column(db.Integer, default=0)
    poll_id = db.Column(db.Integer, db.ForeignKey('poll.id'), nullable=False)

class VoteRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ip_address = db.Column(db.String(45), nullable=False)
    poll_id = db.Column(db.Integer, db.ForeignKey('poll.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

def init_db():
    with app.app_context():
        db.create_all()
        # Create a default poll if none exists
        if Poll.query.count() == 0:
            default_poll = Poll(question="Which technology is the future of Web Development?")
            db.session.add(default_poll)
            db.session.commit()
            
            options = ["React & Next.js", "Vue & Nuxt", "Svelte & SvelteKit", "Rust (WASM)", "Vanilla JS"]
            for opt_text in options:
                db.session.add(Option(text=opt_text, poll_id=default_poll.id))
            db.session.commit()

@app.route('/')
def index():
    poll = Poll.query.first()
    if not poll:
        return "No polls found."
    
    # Check if user has already voted
    user_ip = request.remote_addr
    has_voted = VoteRecord.query.filter_by(ip_address=user_ip, poll_id=poll.id).first() is not None
    
    if has_voted:
        return redirect(url_for('results', poll_id=poll.id))
        
    return render_template('index.html', poll=poll)

@app.route('/vote/<int:poll_id>', methods=['POST'])
def vote(poll_id):
    option_id = request.form.get('option')
    if not option_id:
        flash("Please select an option!", "error")
        return redirect(url_for('index'))
    
    user_ip = request.remote_addr
    
    # Check again for double voting
    already_voted = VoteRecord.query.filter_by(ip_address=user_ip, poll_id=poll_id).first()
    if already_voted:
        flash("You have already voted in this poll!", "info")
        return redirect(url_for('results', poll_id=poll_id))
    
    option = Option.query.get(option_id)
    if option:
        option.votes_count += 1
        new_vote = VoteRecord(ip_address=user_ip, poll_id=poll_id)
        db.session.add(new_vote)
        db.session.commit()
        flash("Vote recorded successfully!", "success")
    
    return redirect(url_for('results', poll_id=poll_id))

@app.route('/results/<int:poll_id>')
def results(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    total_votes = sum(option.votes_count for option in poll.options)
    
    # Sort options by votes count
    sorted_options = sorted(poll.options, key=lambda x: x.votes_count, reverse=True)
    
    return render_template('results.html', poll=poll, total_votes=total_votes, options=sorted_options)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
