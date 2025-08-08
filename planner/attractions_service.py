class AttractionsService:
    def get_attractions(self, location):
        """Get popular attractions for a location"""
        location_lower = location.lower()
        
        attractions_db = {
            'paris': ['Eiffel Tower', 'Louvre Museum', 'Notre-Dame Cathedral', 'Arc de Triomphe', 'Champs-Élysées'],
            'london': ['Big Ben', 'Tower Bridge', 'British Museum', 'London Eye', 'Buckingham Palace'],
            'tokyo': ['Tokyo Tower', 'Senso-ji Temple', 'Shibuya Crossing', 'Imperial Palace', 'Meiji Shrine'],
            'new york': ['Statue of Liberty', 'Central Park', 'Times Square', 'Empire State Building', 'Brooklyn Bridge'],
            'rome': ['Colosseum', 'Vatican City', 'Trevi Fountain', 'Roman Forum', 'Pantheon'],
            'dubai': ['Burj Khalifa', 'Dubai Mall', 'Palm Jumeirah', 'Dubai Marina', 'Gold Souk'],
            'sydney': ['Sydney Opera House', 'Harbour Bridge', 'Bondi Beach', 'Royal Botanic Gardens', 'The Rocks'],
            'mumbai': ['Gateway of India', 'Marine Drive', 'Elephanta Caves', 'Chhatrapati Shivaji Terminus', 'Juhu Beach'],
            'delhi': ['Red Fort', 'India Gate', 'Qutub Minar', 'Lotus Temple', 'Humayuns Tomb'],
            'bangkok': ['Grand Palace', 'Wat Pho', 'Chatuchak Market', 'Wat Arun', 'Khao San Road']
        }
        
        # Find matching city
        for city, attractions in attractions_db.items():
            if city in location_lower:
                return attractions
        
        # Generic attractions if city not found
        return ['City Center', 'Local Markets', 'Historical Sites', 'Parks & Gardens', 'Cultural Museums']