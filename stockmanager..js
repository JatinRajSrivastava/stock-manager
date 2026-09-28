<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Stock Manager</title>
  <style>
    body { font-family: sans-serif; margin: 20px; }
    form { margin-bottom: 20px; display: flex; gap: 10px; }
    input { padding: 8px; }
    button { padding: 8px 16px; cursor: pointer; }
    table { width: 100%; border-collapse: collapse; margin-top: 10px; }
    th, td { border: 1px solid #ccc; padding: 10px; text-align: left; }
    th { background-color: #f4f4f4; }
    .action-btn { padding: 4px 8px; margin-right: 4px; }
  </style>
</head>
<body>

  <h2>Stock Manager</h2>

  <!-- Input Form -->
  <form id="stockForm">
    <input type="text" id="productName" placeholder="Product Name" required>
    <input type="number" id="productPrice" placeholder="Price ($)" step="0.01" required>
    <input type="number" id="productQty" placeholder="Quantity" required>
    <button type="submit">Add Product</button>
  </form>

  <!-- Inventory Table -->
  <table>
    <thead>
      <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Price</th>
        <th>Quantity</th>
        <th>Actions</th>
      </tr>
    </thead>
    <tbody id="stockTableBody">
      <!-- Dynamic rows will be inserted here -->
    </tbody>
  </table>

  <script>
    // State array holding all inventory items
    let stock = [];
    let nextId = 1;

    const stockForm = document.getElementById('stockForm');
    const stockTableBody = document.getElementById('stockTableBody');

    // Add Product Handler
    stockForm.addEventListener('submit', function (event) {
      event.preventDefault();

      const nameInput = document.getElementById('productName');
      const priceInput = document.getElementById('productPrice');
      const qtyInput = document.getElementById('productQty');

      const newProduct = {
        id: nextId++,
        name: nameInput.value.trim(),
        price: parseFloat(priceInput.value),
        quantity: parseInt(qtyInput.value)
      };

      stock.push(newProduct);
      renderTable();

      // Clear input fields
      stockForm.reset();
    });

    // Render Table Rows
    function renderTable() {
      stockTableBody.innerHTML = '';

      if (stock.length === 0) {
        stockTableBody.innerHTML = '<tr><td colspan="5">No products in stock.</td></tr>';
        return;
      }

      stock.forEach(product => {
        const row = document.createElement('tr');
        row.innerHTML = `
          <td>${product.id}</td>
          <td>${product.name}</td>
          <td>$${product.price.toFixed(2)}</td>
          <td>${product.quantity}</td>
          <td>
            <button class="action-btn" onclick="updateQuantity(${product.id}, 1)">+1</button>
            <button class="action-btn" onclick="updateQuantity(${product.id}, -1)">-1</button>
            <button class="action-btn" onclick="deleteProduct(${product.id})">Delete</button>
          </td>
        `;
        stockTableBody.appendChild(row);
      });
    }

    // Update Quantity (+ / -)
    function updateQuantity(id, change) {
      const product = stock.find(item => item.id === id);
      if (product) {
        if (product.quantity + change < 0) {
          alert('Stock cannot be negative!');
          return;
        }
        product.quantity += change;
        renderTable();
      }
    }

    // Delete Product
    function deleteProduct(id) {
      stock = stock.filter(item => item.id !== id);
      renderTable();
    }

    // Initial render
    renderTable();
  </script>
</body>
</html>