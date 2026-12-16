from fastapi import FastAPI
app=FastAPI(title='linker')
@app.get('/api/health')
def h(): return {'status':'ok','node':'linker'}
