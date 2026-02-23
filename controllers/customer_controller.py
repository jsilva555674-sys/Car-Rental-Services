"""
Customer Controller - Simple Database Integration
Just loads cars from MySQL and displays them
"""
from controllers.base_controller import BaseController


class CustomerController(BaseController):
    def __init__(self, view, car_model=None):
        """
        Initialize the customer controller
        :param view: CustomerGui instance
        :param car_model: Car model for database operations
        """
        super().__init__(view)

        # Import car model if not provided
        if car_model is None:
            from Codes.model.database import car as car_model
        self.car_model = car_model

        # Connect view signals
        self._connect_signals()

        # Load cars from database
        self.load_cars_from_database()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        # Window controls
        self.view.minimize_btn.clicked.connect(self.minimize_view)
        self.view.close_btn.clicked.connect(self.close_view)

        # Navigation buttons
        self.view.dashbtn.clicked.connect(lambda: self.view.scroll.ensureWidgetVisible(self.view.section_rent))
        self.view.rentbtn.clicked.connect(lambda: self.view.scroll.ensureWidgetVisible(self.view.section_service))

        self.view.dashbtn.clicked.connect(self.view.activate_rent)
        self.view.rentbtn.clicked.connect(self.view.activate_service)

    def load_cars_from_database(self):
        """Load cars from MySQL and display in grid"""
        print("\n" + "="*50)
        print("🚗 LOADING CARS FROM DATABASE")
        print("="*50)

        try:
            # Fetch cars from database
            cars = self.car_model.fetch_cars_for_customer()

            print(f"✅ Found {len(cars)} cars in database")

            # Clear existing hardcoded cards
            for i in reversed(range(self.view.grid_layout.count())):
                widget = self.view.grid_layout.itemAt(i).widget()
                if widget:
                    widget.setParent(None)
                    widget.deleteLater()

            print("🗑️  Cleared hardcoded cards")

            # Add card for each database car
            columns = 3
            for index, car in enumerate(cars):
                car_id, brand, price, status = car

                print(f"\n📦 Adding card {index + 1}:")
                print(f"   CarID: {car_id}")
                print(f"   Brand: {brand}")
                print(f"   Price: ₱{price}/day")
                print(f"   Status: {status}")

                # Import CarCard from the view
                from Codes.view.Customer.CustomerGui import CarCard

                # Create card with database data
                card = CarCard(
                    model=brand,
                    price=f"₱{int(price)} / day",
                    status=status.capitalize()
                )

                # Calculate grid position
                row = index // columns
                col = index % columns

                # Add to grid
                self.view.grid_layout.addWidget(card, row, col)

            print("\n" + "="*50)
            print(f"✅ SUCCESS! Loaded {len(cars)} cars into grid")
            print("="*50)

        except Exception as e:
            print(f"\n❌ ERROR loading cars: {e}")
            import traceback
            traceback.print_exc()