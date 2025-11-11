import uvicorn
from uvicorn.config import LOGGING_CONFIG
from config.env import Env
from constants import app_title

def main():
    env = Env.get()
    LOGGING_CONFIG["formatters"]["default"]["fmt"] = f"%(asctime)s - ['{app_title}'] - %(levelprefix)s %(message)s"
    LOGGING_CONFIG["formatters"]["access"][
        "fmt"] = f'%(asctime)s - [\'{app_title}\'] - [%(name)s] %(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s'
    LOGGING_CONFIG["loggers"]["uvicorn"]["propagate"] = False
    LOGGING_CONFIG["loggers"]["uvicorn"]["level"] = "DEBUG"
    uvicorn.run("core.app:app", host="0.0.0.0", workers=1, log_config=LOGGING_CONFIG, port=int(env.PORT))

if __name__ == "__main__":
    main()