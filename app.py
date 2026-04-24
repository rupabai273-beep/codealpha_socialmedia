from flask import Flask, render_template, request, redirect

app = Flask(__name__)

users = []
posts = []
current_user = None

# HOME PAGE
@app.route('/')
def home():
    return render_template('home.html', user=current_user, posts=posts, users=users)

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        users.append({
            'username': username,
            'password': password,
            'followers': []
        })
        return redirect('/login')
    return render_template('register.html')

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    global current_user
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        print(users)
        for user in users:
            if user['username'] == username and user['password'] == password:
                current_user = username
                return redirect('/')
        return "Invalid credentials"

    return render_template('login.html')

# ADD POST
@app.route('/add', methods=['POST'])
def add_post():
    if current_user:
        content = request.form['content']
        posts.append({
            'user': current_user,
            'content': content,
            'comments': [],
            'likes': 0
        })
    return redirect('/')

# ADD COMMENT
@app.route('/comment/<int:post_id>', methods=['POST'])
def comment(post_id):
    if current_user:
        comment_text = request.form['comment']
        posts[post_id]['comments'].append({
            'user': current_user,
            'text': comment_text
        })
    return redirect('/')

# LIKE POST
@app.route('/like/<int:post_id>')
def like(post_id):
    if current_user:
        posts[post_id]['likes'] += 1
    return redirect('/')

# FOLLOW USER
@app.route('/follow/<username>')
def follow(username):
    global users

    if not current_user:
        return redirect('/login')

    if current_user == username:
        return redirect('/')

    for user in users:
        if user['username'] == username:
            if current_user not in user['followers']:
                user['followers'].append(current_user)

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)