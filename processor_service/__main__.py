import uvicorn

from processor_service.routes.base import app


if __name__ == '__main__':
    print("Zachary 的本地服务已启动，一切正常...")
    uvicorn.run(app)
