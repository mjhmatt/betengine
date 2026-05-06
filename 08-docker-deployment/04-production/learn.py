print("""
Production Hardening Checklist
================================

1. CORS (Cross-Origin Resource Sharing):
   Allow your frontend to call the API.

   from fastapi.middleware.cors import CORSMiddleware

   app.add_middleware(
       CORSMiddleware,
       allow_origins=["http://localhost:3000", "https://yourdomain.com"],
       allow_credentials=True,
       allow_methods=["*"],
       allow_headers=["*"],
   )

2. Logging:
   import logging
   logging.basicConfig(level=logging.INFO,
       format="%(asctime)s | %(levelname)s | %(message)s")
   logger = logging.getLogger("betengine")

3. Health Check:
   @app.get("/health")
   async def health(db=Depends(get_db)):
       await db.execute(text("SELECT 1"))
       return {"status": "healthy"}

4. Rate Limiting (pip install slowapi):
   Prevent abuse: max 100 requests/minute per IP.

5. Security Headers:
   - Use HTTPS in production
   - Set secure cookie flags
   - Never return stack traces to clients

6. Environment-specific config:
   - Dev: debug=True, echo SQL, CORS allows localhost
   - Prod: debug=False, no SQL echo, CORS restricted
""")
