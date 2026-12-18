import os, asyncio, time, uuid
import logging

logger = logging.getLogger(__name__)
from collections import defaultdict, deque
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.weather import weather

app=FastAPI(title='Weather Assistant')
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in os.getenv('ALLOW_ORIGINS','http://localhost:5500').split(',') if x.strip()],allow_methods=['GET','POST'],allow_headers=['Content-Type'])
limits=defaultdict(deque)
@app.middleware('http')
async def limit(request:Request,call_next):
    from starlette.responses import JSONResponse
    if request.url.path.startswith('/api/') and request.method!='OPTIONS':
        now=time.monotonic(); key=request.client.host if request.client else 'unknown'
        for k in list(limits):
            if not limits[k] or now-limits[k][-1]>60: del limits[k]
        q=limits[key]
        while q and now-q[0]>60:q.popleft()
        if len(q)>=30:return JSONResponse({'detail':'Too many requests. Try again in a minute.'},429)
        q.append(now)
    return await call_next(request)
@app.get('/health')
def health():return {'status':'ok','ai_configured':bool(os.getenv('GEMINI_API_KEY'))}
@app.get('/api/weather')
def get_weather(city: str):
    if not 1 <= len(city.strip()) <= 100:
        raise HTTPException(422, 'Enter a city name.')

    try:
        return weather(city.strip())

    except ValueError as e:
        raise HTTPException(404, str(e))

    except Exception:
        logger.exception("Weather retrieval failed")
        raise HTTPException(
            502,
            'Weather provider unavailable. Try again.'
        )
class Chat(BaseModel):
    message:str=Field(min_length=1,max_length=1500)
    city:str=Field(default='',max_length=100)
@app.post('/api/chat')
async def chat(body:Chat):
    if not os.getenv('GEMINI_API_KEY'):raise HTTPException(503,'AI assistant is not configured.')
    from google.adk.runners import Runner
    from google.adk.sessions import InMemorySessionService
    from google.genai import types
    from app.agent import root_agent
    sessions=InMemorySessionService(); sid=str(uuid.uuid4())
    await sessions.create_session(app_name='weather',user_id='visitor',session_id=sid)
    runner=Runner(agent=root_agent,app_name='weather',session_service=sessions)
    async def run():
        answer=[]
        async for event in runner.run_async(user_id='visitor',session_id=sid,new_message=types.Content(role='user',parts=[types.Part(text=f'Selected city: {body.city}\nQuestion: {body.message}')])):
            if event.is_final_response() and event.content:
                answer.extend(p.text for p in event.content.parts if p.text and not getattr(p,'thought',False))
        return {'answer':'\n'.join(answer) or 'No answer received. Please retry.'}
    try:return await asyncio.wait_for(run(),timeout=55)
    except Exception:raise HTTPException(502,'AI service unavailable. Please retry.')
