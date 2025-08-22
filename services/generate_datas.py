import pandas as pd
import numpy as np

def generate_weight():
  
  dates = pd.date_range("2025-02-01",periods=24,freq="W") # 1 weighing per week
  weights = np.linspace(105,90,24) + np.random.normal(0,0.4,24)

  df_weights = pd.DataFrame({
    "date": dates,
    "weight": weights.round(1)})
  df_weights.to_csv("datas/weights.csv", index=False)
  print("weights.csv generated !")


def generate_workout():
  
  dates = pd.date_range("2025-02-01",periods=72,freq="3D") # 72 sessions (3 per week over 6 months)
  legs = [
        "Squats", "Deadlift", "Leg Press", "Lunges", "Leg Extensions","Leg Press"
        "Hip Abduction","Calf Raises","Hamstring Curls"]
  upper = [
        "Bench Press", "Push-ups", "Dips", "Pull-ups", "Horizontal Draw",
        "Rowing", "Military Press", "Lateral Raise", "Reverse Fly", "Curl Biceps"]
  cardio = [
         "Running", "Cycling", "Jumping Jacks", "Burpees","Mountain Climbers"
          "Skipping","Butt Kicks","Squat jumps","Plank Jacks","Lunges" ]

  workout_data = []

  for i,d in enumerate(dates):
    if i% 3 == 0:
      choice=np.random.choice(legs,5, replace=False)
    elif i % 3 == 1:
      choice=np.random.choice(upper,5, replace=False)
    else:
      choice= np.random.choice(cardio,5,replace=False)

    for exo in choice:
        if exo in cardio:
            time=np.random.randint(30,60)
        else:
            time=np.random.randint(45,60)
        calories = time * np.random.randint(10,12)
        workout_data.append([d, exo, time, calories])
  df_workouts=pd.DataFrame(workout_data, columns=["date","exercise","time","calories"])
  df_workouts.to_csv("datas/workouts.csv",index=False)
  print("workouts.csv generated !")


def generate_nutrition():
  
    dates = pd.date_range("2025-02-01", periods=180)  # 6 mois journaliers
    nutrition_data = []

    for d in dates:
        protein = np.random.randint(130, 200)
        carbs = np.random.randint(180, 300)
        fats = np.random.randint(50, 80)
        calories = protein*4 + carbs*4 + fats*9
        nutrition_data.append([d, protein, carbs, fats, calories])

    df_nutrition = pd.DataFrame(nutrition_data, columns=["date", "protein", "carbs", "fats", "calories"])
    df_nutrition.to_csv("datas/nutrition.csv", index=False)
    print("nutrition.csv generated !")

if __name__ == "__main__":
    generate_weight()
    generate_workout()
    generate_nutrition()
    print("All the datas has been generated !")