from flask import Flask, render_template_string

app = Flask(__name__)


@app.route("/")
def welcome():
		html = """
		<!doctype html>
		<html lang="en">
			<head>
				<meta charset="utf-8">
				<meta name="viewport" content="width=device-width, initial-scale=1">
				<title>Welcome</title>
			</head>
			<body>
				<main style="font-family: Arial, sans-serif; padding: 2rem;">
					<h1>Welcome to the Nandu App</h1>
					<p>This is a simple welcome page served by Flask.</p>
				</main>
			</body>
		</html>
		"""
		return render_template_string(html)


if __name__ == "__main__":
		app.run(debug=True, host="0.0.0.0", port=5000)

