import json
from html import escape
from pyscript import document, window

# Load saved data, so it stays after a page refresh
stock = json.loads(window.localStorage.getItem("stock") or "[]")


def save_and_render():
    window.localStorage.setItem("stock", json.dumps(stock))
    render_table()


def add_product(event):
    name_input = document.querySelector("#productName")
    price_input = document.querySelector("#productPrice")
    qty_input = document.querySelector("#productQty")
    name = name_input.value.strip()

    try:
        price = float(price_input.value)
        quantity = int(qty_input.value)
    except ValueError:
        window.alert("Enter a valid price and a whole number quantity.")
        return
    if not name or price < 0 or quantity < 0:
        window.alert("Enter a name. Price and quantity cannot be negative.")
        return

    # Highest ID + 1, so two products in the list never share an ID
    new_id = max((item["id"] for item in stock), default=0) + 1
    stock.append({"id": new_id, "name": name, "price": price, "quantity": quantity})
    name_input.value = price_input.value = qty_input.value = ""
    save_and_render()


def handle_click(event):
    """One listener on the table handles every +1, -1 and Delete button."""
    action = event.target.getAttribute("data-action")
    if not action:
        return
    product_id = int(event.target.getAttribute("data-id"))
    for item in stock:
        if item["id"] == product_id:
            if action == "add":
                item["quantity"] += 1
            elif action == "sub":
                if item["quantity"] == 0:
                    window.alert("Stock cannot be negative!")
                    return
                item["quantity"] -= 1
            else:
                stock.remove(item)
            break
    save_and_render()


def render_table():
    rows = ""
    for p in stock:
        button = f'<button class="action-btn" data-id="{p["id"]}" data-action='
        rows += (
            f"<tr><td>{p['id']}</td><td>{escape(p['name'])}</td>"
            f"<td>${p['price']:.2f}</td><td>{p['quantity']}</td>"
            f"<td>{button}'add'>+1</button>{button}'sub'>-1</button>{button}'del'>Delete</button></td></tr>"
        )
    empty = '<tr><td colspan="5">No products in stock.</td></tr>'
    document.querySelector("#stockTableBody").innerHTML = rows or empty


render_table()
