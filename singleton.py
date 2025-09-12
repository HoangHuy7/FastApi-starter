import asyncio
import os
import sys
from initial import scan_module, get_service, _registry
from services import ServiceB

# Get the directory of the current script
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

# Scan all Python files in the current directory that contain @component decorator
for filename in os.listdir(current_dir):
    if filename.endswith('.py') and filename != 'singleton.py' and filename != '__init__.py':
        # Check if the file contains @component decorator
        file_path = os.path.join(current_dir, filename)
        with open(file_path, 'r') as f:
            content = f.read()
            if '@component' in content:
                module_name = filename[:-3]  # Remove .py extension
                scan_module(module_name)

async def main():
    try:
        # Test ServiceA with named key
        print(_registry)
        service_a = get_service("realmA")
        result_a = await service_a.do()
        print(f"ServiceA result: {result_a}")
        
        # Test ServiceB with class name key
        service_b = get_service(ServiceB)
        result_b = await service_b.do()
        print(f"ServiceB result: {result_b}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())