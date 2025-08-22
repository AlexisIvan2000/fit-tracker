from models.trackers_classes import WeightTracker
from models.trackers_classes import WorkoutTracker
from models.trackers_classes import NutritionTracker

class Analytics:
    def __init__(self):
       self.weight=WeightTracker()
       self.workouts=WorkoutTracker()
       self.nutrition=NutritionTracker()
    
    def summary(self):
        return {
            "current_weight": self.weight.lastest_weight(),
            "weight_loss": self.weight.weight_loss(),
            "average_calories": round(self.nutrition.average_calories(),1),
            "total_workouts" : len(self.workouts.get_data()),
            "calories_burned": self.workouts.total_calories()
        }