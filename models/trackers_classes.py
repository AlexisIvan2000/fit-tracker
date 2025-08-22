import pandas as pd

class WeightTracker:
    def __init__(self, filepath="datas/weights.csv"):
        self.filepath = filepath
        self.data = pd.read_csv(filepath)

    def add_entry(self,date,weight):
        new = pd.DataFrame({"date":[date], "weight":[weight]})
        self.data = pd.concat([self.data,new],ignore_index=True)
        self.data.to_csv(self.filepath,index=False)
    
    def lastest_weight(self):
        return self.data.iloc[-1]["weight"]
    
    def weight_loss(self):
        return self.data["weight"].iloc[0] - self.data["weight"].iloc[-1]
    

class WorkoutTracker:
    def __init__(self,filepath="datas/workouts.csv"):
        self.filepath = filepath
        self.data = pd.read_csv(filepath)

    def add_workout(self,date,exercise,time,calories):
        new = pd.DataFrame({
            "date": [date],
            "exercise": [exercise],
            "time": [time],
            "calories": [calories]
        })
        self.data=pd.concat([self.data,new],ignore_index=True)
        self.data.to_csv(self.filepath,index=False)
    
    def total_calories(self):
        return self.data["calories"].sum()
    
    def total_time(self):
        return self.data["time"].sum()
    
    def calories_exercise(self):
        return self.data.groupby("exercise")["calories"].sum().sort_values(ascending=False)
    

class NutritionTracker:
    def __init__(self,filepath="datas/nutrition.csv"):
        self.filepath = filepath
        self.data = pd.read_csv(filepath)

    def add_meal(self,date,protein,carbs,fats):
        calories = protein * 4 + carbs * 4 + fats * 9
        new = pd.DataFrame({
            "date": [date],
            "protein": [protein],
            "carbs": [carbs],
            "fats": [fats],
            "calories": [calories]
        })
        self.data=pd.concat([self.data,new],ignore_index=True)
        self.data.to_csv(self.filepath,index=False)

    def get_data(self):
        return self.data

    def average_calories(self):
        return self.data["calories"].mean()

    def nutriments_ratio(self):
        avg_prot = self.data["protein"].mean()
        avg_carbs = self.data["carbs"].mean()
        avg_fats = self.data["fats"].mean()
        total = avg_prot + avg_carbs + avg_fats
        return {
            "protein": round(avg_prot/total*100, 1),
            "carbs": round(avg_carbs/total*100, 1),
            "fats": round(avg_fats/total*100, 1),
        }   