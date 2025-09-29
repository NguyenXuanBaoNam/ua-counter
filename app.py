from flask import Flask, request
import redis
import datetime

app = Flask(__name__)
r = redis.Redis(host='localhost', port=6379, db=0)

@app.route('/', methods=['GET', 'POST'])
def count_ua():
    ua = request.headers.get('User-Agent', 'unknown')
    today = datetime.datetime.now().strftime("%Y%m%d")
    key = f"ua:{today}"
    r.pfadd(key, ua)
    count = r.pfcount(key)
    return {"unique_user_agents": count}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
