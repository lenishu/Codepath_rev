def most_endangered(species_list):
    cur_lowest_population = species_list[0]['population']
    species_name = species_list[0]['name']
    for species in species_list:
        if species['population'] < cur_lowest_population:
            cur_lowest_population = species['population']
            species_name = species['name']
            
    return species_name

species_list = [
    {"name": "Amur Leopard",
     "habitat": "Temperate forests",
     "population": 60
    },
    {"name": "Javan Rhino",
     "habitat": "Tropical forests",
     "population": 50
    },
    {"name": "Vaquita",
     "habitat": "Marine",
     "population": 10
    }
]

print(most_endangered(species_list))



#problem 2 :

def count_endangered_species(endangered_species, observed_species):
    endangered_species_set = set(endangered_species)

    count = 0
    
    for char in observed_species:
        if char in endangered_species_set:
            count +=1 
    
    return count


endangered_species1 = "aA"
observed_species1 = "aAAbbbbA"

endangered_species2 = "zZ"
observed_species2 = "ZZ"

print(count_endangered_species(endangered_species1, observed_species1)) 
print(count_endangered_species(endangered_species2, observed_species2)) 


#problem 3:

def navigate_research_station(station_layout, observations):
    layout_dictionary = {char: index for index, char in enumerate(station_layout)}
    curr_position = 0
    total_time = 0

    for char in observations:
        target = layout_dictionary[char]
        total_time += abs(curr_position - target)
        curr_position = target
    return total_time

station_layout1 = "pqrstuvwxyzabcdefghijklmno"
observations1 = "wildlife"

station_layout2 = "abcdefghijklmnopqrstuvwxyz"
observations2 = "cba"

print(navigate_research_station(station_layout1, observations1))  
print(navigate_research_station(station_layout2, observations2))


#problem 4:






    


