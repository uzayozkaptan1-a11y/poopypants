import textwrap


class Game:
    def __init__(self):
        self.room_state = {
            "door_locked": True,
            "box_locked": True,
            "key_taken": False,
            "code_seen": False,
            "rug_moved": False,
        }
        self.inventory = []

    def intro(self):
        print(textwrap.dedent("""
        You wake up in a small, dimly lit room. There is a door to the north,
        a wooden table, a rug on the floor, and a small locked box on the table.
        Try to escape.
        Type `help` for a list of commands.
        """))

    def help(self):
        print("Commands: look, examine <obj>, take <obj>, use <obj>, move <obj>, inventory, help, quit")

    def look(self):
        desc = ["You are in a small room."]
        if not self.room_state["rug_moved"]:
            desc.append("There is a rug on the floor.")
        else:
            desc.append("The rug is pushed aside revealing a scrap of paper on the floor.")
        desc.append("A wooden table holds a small locked box.")
        if self.room_state["door_locked"]:
            desc.append("The door to the north is locked.")
        else:
            desc.append("The door to the north stands open.")
        print(" ".join(desc))

    def examine(self, obj):
        obj = obj.lower()
        if obj in ("table", "box"):
            if obj == "table":
                print("A scratched wooden table. On it sits a small box with a numeric padlock.")
            else:
                if self.room_state["box_locked"]:
                    print("The box is locked. It has a small keyhole and a 3-digit pad.")
                else:
                    print("The box is open. Inside you see a brass key.")
        elif obj == "rug":
            if self.room_state["rug_moved"]:
                print("A scrap of paper reads: 4-2-6")
            else:
                print("A dirty rug. It looks like it could be moved.")
        elif obj == "door":
            if self.room_state["door_locked"]:
                print("A heavy door with a deadbolt. It appears to require a key.")
            else:
                print("The door is open. Freedom is beyond it.")
        else:
            print("You don't see that here.")

    def take(self, obj):
        obj = obj.lower()
        if obj == "key":
            if self.room_state["key_taken"]:
                print("You already took the key.")
            elif self.room_state["box_locked"]:
                print("There's no key visible. Maybe check the box.")
            else:
                print("You take the brass key.")
                self.inventory.append("key")
                self.room_state["key_taken"] = True
        else:
            print("You can't take that.")

    def move(self, obj):
        obj = obj.lower()
        if obj == "rug":
            if self.room_state["rug_moved"]:
                print("The rug is already moved.")
            else:
                self.room_state["rug_moved"] = True
                self.room_state["code_seen"] = True
                print("You pull the rug aside and find a scrap of paper with numbers: 4-2-6.")
        else:
            print("You can't move that.")

    def use(self, obj):
        obj = obj.lower()
        if obj == "key":
            if "key" in self.inventory:
                if self.room_state["door_locked"]:
                    print("You use the key on the door. The lock clicks open.")
                    self.room_state["door_locked"] = False
                else:
                    print("The door is already unlocked.")
            else:
                print("You don't have a key.")
        elif obj == "code" or obj == "426":
            if not self.room_state["code_seen"]:
                print("You don't know any code.")
                return
            if self.room_state["box_locked"]:
                attempt = input("Enter 3-digit code: ").strip()
                if attempt == "426":
                    self.room_state["box_locked"] = False
                    print("The pad clicks and the box swings open revealing a brass key.")
                else:
                    print("The code is incorrect.")
            else:
                print("The box is already open.")
        else:
            print("You can't use that here.")

    def inventory_cmd(self):
        if not self.inventory:
            print("Your inventory is empty.")
        else:
            print("Inventory:", ", ".join(self.inventory))

    def tick(self):
        if not self.room_state["door_locked"]:
            print("You step through the open door into sunlight. You escaped!")
            return True
        return False

    def run(self):
        self.intro()
        while True:
            cmd = input("\n> ").strip()
            if not cmd:
                continue
            parts = cmd.split()
            verb = parts[0].lower()
            arg = " ".join(parts[1:]) if len(parts) > 1 else ""

            if verb == "help":
                self.help()
            elif verb == "look":
                self.look()
            elif verb == "examine":
                if arg:
                    self.examine(arg)
                else:
                    print("Examine what?")
            elif verb == "take":
                if arg:
                    self.take(arg)
                else:
                    print("Take what?")
            elif verb == "move":
                if arg:
                    self.move(arg)
                else:
                    print("Move what?")
            elif verb == "use":
                if arg:
                    self.use(arg)
                else:
                    print("Use what?")
            elif verb in ("inventory", "inv"):
                self.inventory_cmd()
            elif verb in ("quit", "exit"):
                print("Goodbye.")
                break
            else:
                print("I don't understand that command. Type `help`.")

            if self.tick():
                break


if __name__ == "__main__":
    Game().run()
