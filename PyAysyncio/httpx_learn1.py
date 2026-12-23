import httpx

r = httpx.get('https://api.github.com/user', auth=('user','pas'))

print(r.status_code)

print(r.content)

print(r.url)

print(r.headers['content-type'])

print(r.encoding)

print(r.json())