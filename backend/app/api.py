<<<<<<< HEAD
def init_app(app):
    # Import routes to register them with the app
    from .routes import auth, events, orders, users, uploads, dashboard, tickets
    
    # Initialize routes
    auth.init_app(app)
    events.init_app(app)
    orders.init_app(app)
    users.init_app(app)
    uploads.init_app(app)
    dashboard.init_app(app)
    tickets.init_app(app)  # Initialize tickets routes
    
    return app
=======
def init_app(app):
    # Import routes to register them with the app
    from .routes import auth, events, orders, users, uploads, dashboard, payments, tickets, swagger
    
    # Initialize routes
    auth.init_app(app)
    events.init_app(app)
    orders.init_app(app)
    users.init_app(app)
    uploads.init_app(app)
    dashboard.init_app(app)
    payments.init_app(app)
    tickets.init_app(app)
    swagger.init_app(app)
    
    return app
>>>>>>> 9675074a (refinements)
