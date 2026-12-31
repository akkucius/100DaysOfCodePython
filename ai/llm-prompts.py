from helper_functions import print_llm_response

driver = "Niki Lauda"
driver_vehicle = "Ferrari 312T"
favorite_planet = "Mars"

print_llm_response("What is the capital of france.")

print_llm_response(f"""Write me a 100 word children's story about a {driver} racing
a {driver_vehicle} for the {favorite_planet} champion cup.""")