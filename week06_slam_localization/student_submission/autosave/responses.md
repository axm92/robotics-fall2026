# Week 6: SLAM and Mapping

- email: amaya.mangual74@login.cuny.edu
- name: Amaya Mangual

## final.course_reflection

This activity made me think about how I would want to go about programming our robot for the project and how we would simulate it effectively. The controls for the robot were very frustrating for me because of the speed as well as the unpredictable movements it would make depending on the keys pushed. After a while I started to get the hang of it but that lead me to think about how I would want someone who has never interacted with our robot to interact with it in a way that is easy for them to use and understand. In addition, I got started thinking about what is more effective for a robot, one that is controlled by someone or operates on its own. I think this depends on what it is used for but still important to test and gauge different methods to see what works best. Manually controlling a robot could be good for mapping out a space and that would be particularly helpful for our team's sanitation robot who most likely be in multiple types of environments. 

I enjoyed seeing the map actually get created as I was moving the robot, it helped me gauge if the movements and paths I was making were good. 

## final.synthesis

The robot can know that the TurtleBot3 House is divided into many different rooms and some rooms lead to even more room. It can detect other objects within said rooms, but it can't explicitly inform what the actual objects are. The lidar was able to detect walls from a certain distance if you were in the center of the room, it may only get one side but as the robot moved closer to the walls it was easily detected. The robot also struggled when it would actually encounter an object and hit it even the slightest bit. It was very sensitive and at times would properly move so it was best to restart. The coverage seemed to be very accurate in comparison to the house simulation, with the exception of clear depictions of objects within the space. Some indicators are empty space in that area or specific dots that form rectangles if connected. The objects that were basically on the walls, like shelves were hard for the robot to detect or show differentiation between the wall and that structure. During the first mission, I had a lot of times where I had to go back over areas that I missed or I would get stuck in spaces that I couldn't quite see, and this messed with the orientation and noise of the map. This unfortunately, increased the time mapping took, especially with the difficulty of getting the robot to move smoothly without hitting anything. 

I would trust mission 2's map a lot more because of its cleanliness and clear indication of different spaces with small details of other objects in the space. 

## mission_1.drift_and_revisit

As can be seen in my screenshot there are 2 of the same sections mapped and they overlap each other a little bit. It seems that the walls shifted for that part or at some point the center shifted. I couldn't pinpoint when the shift happened exactly, but I found it interesting how it was only like that in one section and a little bit of another. I would say I spent the most amount of time in the areas that show a shift because of trying to get the robot out and around yet the place I stayed in the least was mapped the best. 

## mission_1.limitations

Areas that had a big object like a table were not outlined at all; in fact, they are the empty circles that appear on the map. I realized that as I would get closer to those areas the robot would move as smooth as it was in other areas that weren't obstructed. I also notice that within these empty spaces there are 4 black dots that can be used to draw up a rectangle or square, which I think it how the sensors are trying to map that area to make it different from the rest. 

## mission_1.route.original_prediction

I would first move straight forward on the x-axis to get around (1, -0.5), then turn left and move forward up the y axis until I reach (1, 0.5). This would be my center point that I will try to come back to and revisit. I'm choosing this point because the sensors should be strong in that region considering how close the walls are and it is kind of in the middle of the home structure. Whether I go left or right from this position it doesn't really matter because the robot will end up in a very open space where the alignment and sensors may be weak because of sensor distance limitations.

## mission_1.route.prediction_draft

I would first move straight forward on the x-axis to get around (1, -0.5), then turn left and move forward up the y axis until I reach (1, 0.5). This would be my center point that I will try to come back to and revisit. I'm choosing this point because the sensors should be strong in that region considering how close the walls are and it is kind of in the middle of the home structure. Whether I go left or right from this position it doesn't really matter because the robot will end up in a very open space where the alignment and sensors may be weak because of sensor distance limitations. 

## mission_2.comparison

I would say my second route gave more useful coverage in comparison to the first. The quality score in mission 2 is 86.4 and mission 1 is 64.9. In addition, the speckle fraction was 1.39% vs. 6.32%, meaning that mission 2's walls and free space were a lot cleaner than in mission 1. Although mission 1 had a higher known area it was a slight difference of about 9m^2, and it had a lot more noise. I wouldn't say my prediction was supported because my prediction was for a route of doing the perimeter first, but I changed my approached when I actually did the route because it didn't feel efficient. Instead, I went in a different direction and explored the left side first and actually went under the tables to see if that would produce a more accurate map. In terms of the tradeoff in speed Mission 2 took 5 more minutes and had a lower known area per minute, but a significantly cleaner map. It is also important to point out that with the known area going down slightly, from 108.37 to 99.58, with map bounds differing, the jump in known fraction reflects a tighter map, not much more explored space. 

## mission_2.map_choice

Personally, I would trust the second map more because there is less noise and its overall a cleaner map with clear walls and divides with room and sections of the structure. However, the obstacles aren't clearly indicated in this map because by traversing under the structures the space is open it may be hard to point out what exactly is there. The four dots in the corners could be helpful, but it may not be enough to determine exactly what it is. The known area here may be a little worrisome but overall, I don't think it should be much of a problem.  

## mission_2.strategy.original_prediction

This time I was thinking of doing the perimeter first and then based on the map visit the areas that weren't properly mapped out. I have a strong feeling that this will take significantly longer than my last approach so I'm not sure if I should even continue with that. However, maybe a more effective method or route would be to go the left first instead of the right. I found myself getting stuck in the right side a lot and having to make a lot of adjustments and go over parts multiple times. It is also best to go with the inside perimeter but super close to the walls. Making a box in each room should be effective if it is in the midway point of the wall and the center of the room or object in room.

## mission_2.strategy.prediction_draft

This time I was thinking of doing the perimeter first and then based on the map visit the areas that weren't properly mapped out. I have a strong feeling that this will take significantly longer than my last approach so I'm not sure if I should even continue with that. However, maybe a more effective method or route would be to go the left first instead of the right. I found myself getting stuck in the right side a lot and having to make a lot of adjustments and go over parts multiple times. It is also best to go with the inside perimeter but super close to the walls. Making a box in each room should be effective if it is in the midway point of the wall and the center of the room or object in room. 
