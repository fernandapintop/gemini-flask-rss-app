from flask import Flask, render_template
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

app = Flask(__name__)

@app.route('/')
def index():
    posts = []
    tree = ET.parse('data/feed.xml')
    root = tree.getroot()

    for item in root.findall('.//item'):
        title = item.find('title').text
        link = item.find('link').text
        pub_date_str = item.find('pubDate').text

        pub_date = parsedate_to_datetime(pub_date_str)

        posts.append({'title': title, 'link': link, 'pub_date': pub_date})

    posts.sort(key=lambda x: x['pub_date'], reverse=True)

    return render_template('index.html', posts=posts)

if __name__ == '__main__':
    app.run(port=5000, debug=True)

