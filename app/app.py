import asyncio
import json
import os
import importlib
from functools import wraps, partial
import inspect
from threading import Thread

from pydantic import ValidationError
from quart import Quart, request, jsonify
from dotenv import load_dotenv
from loguru import logger

from .models import RequestData


load_dotenv()
API_KEY = os.getenv("API_KEY")


app = Quart(__name__)


def validate_request(func):
    """Decorator to check if the API key is valid."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        data = await request.get_json()
        try:
            data = RequestData(**data)
        except ValidationError as e:
            return jsonify({"error": str(e)}), 400
        if data.api_key != API_KEY:
            return jsonify({"error": "Invalid API key"}), 401

        return await func(data)
    return wrapper


def import_function(func):
    """Import a function from a specified project."""
    @wraps(func)
    async def wrapper(data: RequestData):
        try:
            module = importlib.import_module(f"app.scripts.{data.project}")
        except ImportError:
            return jsonify({"error": f"Project {data.project} not found"}), 404

        if not hasattr(module, data.function):
            return jsonify({"error": f"Function {data.function} not found in project {data.project}"}), 404

        function = getattr(module, data.function)
        if not callable(function):
            return jsonify({"error": f"{data.function} is not a callable function"}), 400

        return await func(function, data)
    return wrapper


@app.route("/test", methods=["GET"])
async def test_endpoint():
    """Test endpoint to check if the server is running."""
    return jsonify({"status": "ok", "message": "Server is running"})


@app.route("/execute", methods=["POST"])
@validate_request
@import_function
async def execute_function(function, data: RequestData):
    """
    Execute a function from a specified project.

    Expected JSON format:
    {
        "api_key": "uuid4-api-key",
        "project": "project_name",
        "function": "function_name",
        "args": [arg1, arg2, ...],  # optional
        "kwargs": {"key1": value1, "key2": value2, ...}  # optional
    }
    """
    result = ''
    try:
        if inspect.iscoroutinefunction(function):
            result = await function(*data.args, **data.kwargs)
        else:
            result = function(*data.args, **data.kwargs)
        return jsonify({"result": result})

    except json.JSONDecodeError as e:
        logger.exception(f"Error executing function: {str(e)}")
        return jsonify({"error": str(e), 'result': str(result)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/run", methods=["POST"])
@validate_request
@import_function
async def run_function(function, data: RequestData):
    """
    Execute a function from a specified project.

    Expected JSON format:
    {
        "api_key": "uuid4-api-key",
        "project": "project_name",
        "function": "function_name",
        "args": [arg1, arg2, ...],  # optional
        "kwargs": {"key1": value1, "key2": value2, ...}  # optional
    }

    Result of the function execution no returns
    """
    loop = asyncio.get_event_loop()
    try:
        if inspect.iscoroutinefunction(function):
            loop.create_task(function(*data.args, **data.kwargs))
        else:
            bound_func = partial(function, *data.args, **data.kwargs)
            loop.run_in_executor(None, bound_func)

        return jsonify({"status": "ok", 'message': 'Task started'})

    except Exception as e:
        return jsonify({"error": str(e)}), 500
