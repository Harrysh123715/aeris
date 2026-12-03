
var express = require('express');
var app = express();

app.set('view engine', 'ejs');

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

const BACKEND_URL = process.env.BACKEND_URL || 'http://localhost:8000';

// Fetch data from Flask API
app.get('/', async function(req, res) {
    try {
        const response = await fetch(`${BACKEND_URL}/api`);
        const data = await response.json();

        res.render('index', {
            data: data.data,
            message: ''
        });

    } catch (err) {
        console.log('Backend connection error:', err);

        res.status(500).send('Unable to connect to Flask backend.');
    }
});

// Send signup form data to Flask
app.post('/submit', async function(req, res) {
    try {
        const response = await fetch(`${BACKEND_URL}/submit`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(req.body)
        });

        const result = await response.json();

        res.render('index', {
            data: [],
            message: result.message || 'Submission completed'
        });

    } catch (err) {
        console.log('Submission error:', err);

        res.status(500).send('Unable to submit form to Flask.');
    }
});

// Start Express server
app.listen(3000, '0.0.0.0', function() {
    console.log('Ares listening on port 3000!');
});
