from app.tools.weather import get_weather
from app.tools.python_runner import run_python_code
from app.tools.search import tavily_search_tool
from app.tools.email_report import send_email_report
from app.tools.file_crud import create_file, read_file, update_file, delete_file

ALL_TOOLS = [
    get_weather,
    run_python_code,
    tavily_search_tool,
    send_email_report,
    create_file,
    read_file,
    update_file,
    delete_file,
]
