const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// MongoDB Connection (Placeholder URI for local development)
mongoose.connect('mongodb://127.0.0.1:27017/retailguard')
    .then(() => {
        console.log("Connected to MongoDB");
    })
    .catch(err => {
        console.error("Failed to connect to MongoDB", err);
    });

// Basic POST route to receive alerts from the Python script
app.post('/api/alerts', (req, res) => {
    const { event, confidence, timestamp } = req.body;
    
    console.log(`[ALERT RECEIVED] Event: ${event}, Confidence: ${confidence}, Time: ${timestamp || new Date().toISOString()}`);
    
    // In the future, you would save the alert to the database here
    
    res.status(201).json({ message: 'Alert received successfully.' });
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});