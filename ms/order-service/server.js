const express = require("express");
const axios = require("axios");
const app = express();

app.use(express.json());

// Environment variable from docker-compose
const INVENTORY_URL = process.env.INVENTORY_URL || "http://inventory-service:8001";

app.post("/order", async (req, res) => {
  const { item, qty } = req.body;

  try {
    // Call inventory to reserve stock
    const resp = await axios.post(`${INVENTORY_URL}/reserve/${item}?qty=${qty}`);
    res.json({
      message: "Order created",
      item,
      qty,
      inventory: resp.data.remaining
    });
  } catch (err) {
    res.status(400).json({ error: err.response?.data?.detail });
  }
});

app.listen(8002, () => {
  console.log("Order service running on port 8002");
});
