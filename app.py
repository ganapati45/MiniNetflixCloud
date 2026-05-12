from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "netflix_cloud_project_secret"

users = {
    "admin": "1234",
    "ganapati": "1234"
}

movies = [
    {"id": 1, "title": "Action Hero", "category": "Action", "quality": "HD"},
    {"id": 2, "title": "Comedy Nights", "category": "Comedy", "quality": "Full HD"},
    {"id": 3, "title": "Mystery House", "category": "Thriller", "quality": "HD"},
    {"id": 4, "title": "Space World", "category": "Sci-Fi", "quality": "4K"},
    {"id": 5, "title": "Family Time", "category": "Drama", "quality": "HD"}
]

cache = {}
watch_history = []

microservices = {
    "Authentication Service": "Manages user login and access control",
    "Billing Service": "Handles subscription and account details",
    "Search Service": "Allows users to search movies",
    "Recommendation Service": "Suggests movies based on user interest",
    "Playback Service": "Manages video playback and streaming"
}

cloud_concepts = [
    "Scalability: Resources increase or decrease based on users.",
    "Elasticity: Cloud automatically adjusts resources.",
    "Auto-scaling: Servers are added during high traffic.",
    "Fault Tolerance: System works even if one service fails.",
    "High Availability: Service remains available most of the time.",
    "Pay-as-you-go: Payment is only for used resources."
]

cloud_service_models = [
    "IaaS: Virtual machines, storage, load balancers and networking",
    "PaaS: Application development, deployment, monitoring and auto-scaling",
    "SaaS: Netflix is accessed through internet using subscription"
]

security_features = [
    "Data Encryption",
    "Secure API Communication",
    "Identity and Access Management",
    "Network Isolation",
    "Continuous Monitoring"
]

fault_tolerance = [
    "Multi-region Deployment",
    "Automatic Failover",
    "Redundant Databases",
    "Failure Testing Methods"
]

def login_required():
    return "user" in session

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def check_login():
    username = request.form["username"]
    password = request.form["password"]

    if username in users and users[username] == password:
        session["user"] = username
        return redirect("/dashboard")
    return "Invalid username or password"

@app.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect("/")

    return render_template(
        "dashboard.html",
        user=session["user"],
        microservices=microservices,
        cloud_concepts=cloud_concepts
    )

@app.route("/home")
def home():
    if not login_required():
        return redirect("/")

    if len(watch_history) > 0:
        recommended = [m for m in movies if m["title"] not in watch_history][:3]
    else:
        recommended = movies[:3]

    return render_template(
        "home.html",
        user=session["user"],
        movies=movies,
        recommended=recommended
    )

@app.route("/play/<int:movie_id>")
def play(movie_id):
    if not login_required():
        return redirect("/")

    movie = None
    for m in movies:
        if m["id"] == movie_id:
            movie = m
            break

    if movie is None:
        return "Movie not found"
    
    cdn_servers = [
    "Bangalore Open Connect Server",
    "Mumbai Open Connect Server",
    "Chennai Open Connect Server"
]

    selected_cdn = cdn_servers[movie_id % len(cdn_servers)]

    request_flow = [
        "1. Client Layer: User selects movie from device.",
        "2. Request sent to Netflix cloud backend.",
        "3. Load Balancer distributes request to available server.",
        "4. API Gateway routes request to correct microservice.",
        "5. Playback Microservice processes movie request."
    ]

    if movie_id in cache:
        request_flow.append("6. Cache checked: Movie data found in cache for quick response.")
    else:
        cache[movie_id] = movie
        request_flow.append("6. Cache checked: Data not found, accessing database.")

    request_flow.extend([
        "7. Database accessed for movie metadata and user details.",
        "8. Playback service assembles video details.",
        "9. Steering service selects best CDN / Open Connect server.",
        "10. Secure streaming URL generated.",
        "11. Media streamed from nearest CDN server to user device."
    ])

    watch_history.append(movie["title"])

    return render_template(
    "play.html",
    movie=movie,
    request_flow=request_flow,
    watch_history=watch_history,
    selected_cdn=selected_cdn
)

@app.route("/report_features")
def report_features():
    if not login_required():
        return redirect("/")

    return render_template(
        "report_features.html",
        cloud_service_models=cloud_service_models,
        security_features=security_features,
        fault_tolerance=fault_tolerance
    )

@app.route("/architecture")
def architecture():
    if not login_required():
        return redirect("/")

    architecture_steps = [
        "Client Devices",
        "AWS Elastic Load Balancer",
        "API Gateway",
        "Authentication API",
        "Discovery API",
        "Playback API",
        "Cache System",
        "Database",
        "Stream Processing Pipeline",
        "Open Connect CDN",
        "Client Video Streaming"
    ]

    return render_template(
        "architecture.html",
        architecture_steps=architecture_steps
    )

@app.route("/bigdata_ai")
def bigdata_ai():
    if not login_required():
        return redirect("/")

    analytics = {
        "Total watched movies": len(watch_history),
        "Watch history": watch_history,
        "Most used feature": "Movie Playback",
        "Recommendation method": "Based on user viewing pattern"
    }

    return render_template("bigdata_ai.html", analytics=analytics)

@app.route("/comparison")
def comparison():
    if not login_required():
        return redirect("/")

    comparison_data = [
        ["Fixed hardware resources", "Auto-scaling infrastructure"],
        ["High capital investment", "Pay-as-you-go model"],
        ["Manual scaling required", "Automatic resource scaling"],
        ["Higher risk of single point failure", "Multi-region redundancy"]
    ]

    return render_template("comparison.html", comparison_data=comparison_data)

@app.route("/autoscaling")
def autoscaling():
    if not login_required():
        return redirect("/")

    servers = [
        {"name": "AWS Server 1", "load": 65, "status": "Running"},
        {"name": "AWS Server 2", "load": 42, "status": "Running"},
        {"name": "AWS Server 3", "load": 88, "status": "High Load"}
    ]

    new_server_added = False

    for server in servers:
        if server["load"] > 80:
            new_server_added = True

    if new_server_added:
        servers.append({
            "name": "AWS Server 4",
            "load": 10,
            "status": "Auto-scaled New Server"
        })

    return render_template(
        "autoscaling.html",
        servers=servers,
        new_server_added=new_server_added
    )

@app.route("/fault_tolerance")
def fault_tolerance_page():
    if not login_required():
        return redirect("/")

    servers = [
        {"name": "Primary Server", "status": "Failed", "traffic": "Stopped"},
        {"name": "Backup Server 1", "status": "Running", "traffic": "Redirected"},
        {"name": "Backup Server 2", "status": "Running", "traffic": "Available"}
    ]

    return render_template("fault_tolerance.html", servers=servers)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)