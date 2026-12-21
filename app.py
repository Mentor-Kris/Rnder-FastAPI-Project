# # # import requests
# # # from bs4 import BeautifulSoup

# # # url="https://example.com"  # Replace with the desired URL
# # # response=requests.get(url)
# # # soup=BeautifulSoup(response.content,'html.parser')

# # # print(soup.title.text)
# # from fastapi import FastAPI
# # import requests
# # from bs4 import BeautifulSoup
# # import time
# # app=FastAPI()
# # # cache storage
# # cache_data=[]
# # last_fetch=0
# # @app.get("/news")
# # def get_news():
# #     global cache_data,last_fetch
# #     start=time.time()

# #     if time.time()-last_fetch>60:
# #         print("Fetching Fresh Data")
# #         url="https://news.ycombinator.com/"
# #         response=requests.get(url)
# #         soup=BeautifulSoup(response.text,"html.parser")
# #         cache_data=[
# #             item.get_text(strip=True) for item in soup.select(
# #                 "span.titleline > a")
# #         ]
# #         last_fetch=time.time()
# #     else:
# #         print("Using Cache Data")
# #     print("News Data:", cache_data[:5])
# #     time_taken=round(time.time()-start,4)
# #     print("Time Taken:",time_taken)
# #     return {
# #         "time_taken":time_taken,
# #         "data":cache_data[:5]
# #     }
# #     #     for item in soup.select("span.titleline > a"):
# #     #         title.append(item.get_text(strip=True))
# #     #     cache_data=title[:5]
# #     #     last_fetch=time.time()

# #     # return{
# #     #     "data":cache_data
# #     # }

# #     # for item in soup.select("span.titleline > a"):
# #     #     title.append(item.get_text(strip=True))
    
# #     # return{
# #     #     "data":title[:5]
# #     # }
# from fastapi import FastAPI,Request
# from slowapi import Limiter
# from slowapi.util import get_remote_address
# from slowapi.errors import RateLimitExceeded
# from fastapi.responses import JSONResponse

# app=FastAPI()
# # Limiter Setup
# limiter=Limiter(key_func=get_remote_address)
# app.state.limiter=limiter
# @app.exception_handler(RateLimitExceeded)
# def rate_limit_handler(request:Request,exc:RateLimitExceeded):
#     return JSONResponse(
#         status_code=429,
#         content={"detail": "Rate limit exceeded"}
#     )
# # Rate Limiter API
# @app.get("/data")
# @limiter.limit("5/minute")
# def get_data(request:Request):
#     return {
#         "message":"Sucess"
#     } 
