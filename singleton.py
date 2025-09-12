import asyncio
from initial import scan_module, get_service

# Scan modules chứa các service
scan_module("services")
scan_module("services2")

async def main():
    try:
        # Test ServiceA with named key
        service_a = get_service("realmA")
        result_a = await service_a.do()
        print(f"ServiceA result: {result_a}")
        
        # Test ServiceB with class name key
        service_b = get_service("ServiceB")
        result_b = await service_b.do()
        print(f"ServiceB result: {result_b}")
        
        # Test singleton behavior - get the same instance
        service_a_2 = get_service("realmA")
        print(f"Same ServiceA instance: {service_a is service_a_2}")
        
        service_b_2 = get_service("ServiceB")
        print(f"Same ServiceB instance: {service_b is service_b_2}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())