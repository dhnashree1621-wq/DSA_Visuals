from flask import Flask, render_template, request

app = Flask(__name__)


# ================= LINKED LIST =================

class Node:
    def __init__(self, d):
        self.data = d
        self.next = None


class SingleLinkedList:

    def __init__(self):
        self.head = None

    def toList(self):
        arr = []
        t = self.head
        while t:
            arr.append(t.data)
            t = t.next
        return arr

    # ---------- INSERT ----------

    def insertAtStart(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new

    def insertAtLast(self, data):
        new = Node(data)
        if not self.head:
            self.head = new
            return
        t = self.head
        while t.next:
            t = t.next
        t.next = new

    def insertAtPos(self, pos, data):
        if pos <= 1 or not self.head:
            self.insertAtStart(data)
            return
        t = self.head
        for _ in range(pos - 2):
            if not t.next:
                break
            t = t.next
        new = Node(data)
        new.next = t.next
        t.next = new

    # ---------- DELETE ----------

    def deleteFirst(self):
        if self.head:
            self.head = self.head.next

    def deleteLast(self):
        if not self.head:
            return
        if not self.head.next:
            self.head = None
            return
        t = self.head
        while t.next.next:
            t = t.next
        t.next = None

    def deleteAtPos(self, pos):
        if not self.head:
            return
        if pos == 1:
            self.deleteFirst()
            return
        t = self.head
        for _ in range(pos - 2):
            if not t.next:
                return
            t = t.next
        if t.next:
            t.next = t.next.next

    # ---------- OTHER ----------

    def update(self, old, new):
        t = self.head
        while t:
            if t.data == old:
                t.data = new
                return
            t = t.next

    def deleteByData(self, data):
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        t = self.head
        while t.next:
            if t.next.data == data:
                t.next = t.next.next
                return
            t = t.next

    def length(self):
        return len(self.toList())

    def sum(self):
        return sum(self.toList())

    # 🆕 SORT WITH ORDER
    def sort(self, order):
        arr = self.toList()
        if order == "desc":
            arr.sort(reverse=True)
        else:
            arr.sort()

        self.head = None
        for x in arr:
            self.insertAtLast(x)


# ================= GLOBAL LIST =================

s1 = SingleLinkedList()


# ================= ROUTE =================

@app.route("/", methods=["GET", "POST"])
def index():

    option = None
    msg = ""
    old_list = []
    new_list = []
    highlight = None

    if request.method == "POST":

        option = request.form.get("option")
        action = request.form.get("action")

        if action == "perform":

            old_list = s1.toList().copy()

            data = request.form.get("data")
            pos = request.form.get("pos")
            newData = request.form.get("newData")
            order = request.form.get("order")

            data = int(data) if data else None
            pos = int(pos) if pos else None
            newData = int(newData) if newData else None

            # ===== NULL INPUT PROTECTION =====

            if option in ["1", "2"] and data is None:
                msg = "⚠️ Enter data"
                return render_template("index.html", option=option,
                                       old_list=old_list,
                                       new_list=old_list, msg=msg)

            if option in ["3", "4", "5"] and (data is None or pos is None):
                msg = "⚠️ Enter position and data"
                return render_template("index.html", option=option,
                                       old_list=old_list,
                                       new_list=old_list, msg=msg)

            # ===== POSITION VALIDATION =====

            length = len(old_list)

            if option in ["3", "4", "5"]:
                if pos < 1 or pos > length + 1:
                    msg = "⚠️ Invalid position"
                    return render_template("index.html", option=option,
                                           old_list=old_list,
                                           new_list=old_list, msg=msg)

            if option in ["8", "9", "10"]:
                if pos is None or pos < 1 or pos > length:
                    msg = "⚠️ Invalid position"
                    return render_template("index.html", option=option,
                                           old_list=old_list,
                                           new_list=old_list, msg=msg)

            # ===== OPERATIONS =====

            if option == "1":
                s1.insertAtStart(data)
                highlight = data

            elif option == "2":
                s1.insertAtLast(data)
                highlight = data

            elif option in ["3", "4", "5"]:
                s1.insertAtPos(pos, data)
                highlight = data

            elif option == "6":
                s1.deleteFirst()

            elif option == "7":
                s1.deleteLast()

            elif option in ["8", "9", "10"]:
                s1.deleteAtPos(pos)

            elif option == "11":
                s1.update(data, newData)
                highlight = newData

            elif option in ["14", "15", "16"]:
                s1.deleteByData(data)

            elif option == "17":
                msg = f"Length = {s1.length()}"

            elif option == "18":
                msg = f"Sum = {s1.sum()}"

            elif option == "19":
                if order not in ["asc", "desc"]:
                    msg = "⚠️ Select sort order"
                    return render_template("index.html", option=option,
                                           old_list=old_list,
                                           new_list=old_list, msg=msg)

                s1.sort(order)
                msg = "Sorted successfully"

            elif option == "20":
                s1.head = None
                msg = "🧹 Entire list deleted"

            elif option == "21":
                msg = "Displaying all nodes"

            elif option == "22":
                s1.head = None
                msg = "Exited — list cleared"

            new_list = s1.toList()

    return render_template("index.html",
                           option=option,
                           old_list=old_list,
                           new_list=new_list,
                           msg=msg,
                           highlight=highlight)


if __name__ == "__main__":
    app.run(debug=True)