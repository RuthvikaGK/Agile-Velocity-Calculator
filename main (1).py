# Agile Velocity Calculator

class AgileVelocity:
    def __init__(self):
        self.sprints = []

    def add_sprint(self, planned, completed):
        self.sprints.append({"planned": planned, "completed": completed})
        print(f"✅ Sprint added (Planned: {planned}, Completed: {completed})")

    def show_velocity(self):
        print("\n=== Sprint Velocity Report ===")
        total_completed = 0
        for i, sprint in enumerate(self.sprints, 1):
            velocity = sprint["completed"]
            total_completed += velocity
            print(f"Sprint {i}: Planned = {sprint['planned']}, Completed = {sprint['completed']} (Velocity = {velocity})")

        avg_velocity = total_completed / len(self.sprints) if self.sprints else 0
        print(f"\n📊 Average Velocity: {avg_velocity:.2f} story points per sprint")
        print("==============================")

    def predict_completion(self, total_points):
        if not self.sprints:
            print("❌ No sprint data available for prediction")
            return

        avg_velocity = sum(s["completed"] for s in self.sprints) / len(self.sprints)
        if avg_velocity == 0:
            print("⚠️ Cannot predict completion with 0 velocity")
            return

        sprints_needed = total_points / avg_velocity
        print(f"\n🚀 Project requires ~{sprints_needed:.1f} sprints to complete {total_points} story points.")


# ---------------- Menu ----------------
def menu():
    tracker = AgileVelocity()

    while True:
        print("\n--- Agile Velocity Calculator ---")
        print("1. Add Sprint Data")
        print("2. Show Velocity Report")
        print("3. Predict Project Completion")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            planned = int(input("Enter planned story points: "))
            completed = int(input("Enter completed story points: "))
            tracker.add_sprint(planned, completed)
        elif choice == "2":
            tracker.show_velocity()
        elif choice == "3":
            total_points = int(input("Enter total project story points: "))
            tracker.predict_completion(total_points)
        elif choice == "4":
            print("Exiting Agile Velocity Calculator... 👋")
            break
        else:
            print("❌ Invalid choice! Try again.")


# Run program
menu()
