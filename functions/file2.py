# Nested function : Function inside another function
name = "Rishi"
def outer_function():
    name = "Mani"
    print(name) # Mani
    def inner_function():
        
        print(name) # Mani

    inner_function()

print(name) # Rishi
outer_function()
