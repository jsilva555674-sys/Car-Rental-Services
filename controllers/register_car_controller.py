"""
Register Car Controller (Fixed - No Crash + Missing Method Handled)
Handles car registration business logic
"""
from .base_controller import BaseController
from Codes import view


class RegisterCarController(BaseController):
    def __init__(self, view, car_model=None, parent_gui=None):
        """
        Initialize the register car controller
        :param view: RegisterCarGui instance
        :param car_model: Car model for database operations (optional, will import if not provided)
        :param parent_gui: StaffGui instance to refresh tables after registration
        """
        super().__init__(view)

        # Store parent GUI reference
        self.parent_gui = parent_gui
        print(f"🔗 RegisterCarController initialized with parent_gui: {parent_gui}")

        # Import car model if not provided
        if car_model is None:
            try:
                from controllers.database import car as car_model
                self.car_model = car_model
                print("✅ Car model imported successfully")
            except ImportError as e:
                print(f"❌ Failed to import car model: {e}")
                self.car_model = None
        else:
            self.car_model = car_model

        # Connect view signals
        self._connect_signals()
        print("✅ RegisterCarController initialized")

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        print("🔗 Connecting signals in RegisterCarController...")

        # Disconnect any existing connections first (prevents double-click crash)
        try:
            self.view.regcarbtn.clicked.disconnect()
            print("   Disconnected existing regcarbtn connections")
        except:
            print("   No existing regcarbtn connections")

        try:
            self.view.minimize_btn.clicked.disconnect()
            print("   Disconnected existing minimize_btn connections")
        except:
            print("   No existing minimize_btn connections")

        try:
            self.view.close_btn.clicked.disconnect()
            print("   Disconnected existing close_btn connections")
        except:
            print("   No existing close_btn connections")

        # Connect our handlers
        self.view.regcarbtn.clicked.connect(self.handle_register_car)
        print("✅ Signals connected successfully")

    def _get_car_data_fallback(self):
        """
        Fallback method to get car data directly from view fields
        Use this when view doesn't have get_car_data() method
        """
        try:
            car_data = {}

            # Try to get data from common field names
            # Adjust these field names based on your actual view implementation
            if hasattr(self.view, 'brand_input'):
                car_data['brand'] = self.view.brand_input.text() if hasattr(self.view.brand_input, 'text') else str(self.view.brand_input.currentText()) if hasattr(self.view.brand_input, 'currentText') else ""

            if hasattr(self.view, 'transmission_input'):
                car_data['transmission'] = self.view.transmission_input.text() if hasattr(self.view.transmission_input, 'text') else str(self.view.transmission_input.currentText()) if hasattr(self.view.transmission_input, 'currentText') else ""

            if hasattr(self.view, 'fuel_input'):
                car_data['fuel'] = self.view.fuel_input.text() if hasattr(self.view.fuel_input, 'text') else str(self.view.fuel_input.currentText()) if hasattr(self.view.fuel_input, 'currentText') else ""

            if hasattr(self.view, 'ac_input'):
                car_data['ac'] = self.view.ac_input.text() if hasattr(self.view.ac_input, 'text') else str(self.view.ac_input.currentText()) if hasattr(self.view.ac_input, 'currentText') else "Yes"

            if hasattr(self.view, 'seats_input'):
                car_data['seats'] = self.view.seats_input.text() if hasattr(self.view.seats_input, 'text') else str(self.view.seats_input.value()) if hasattr(self.view.seats_input, 'value') else ""

            if hasattr(self.view, 'luggage_input'):
                car_data['luggage'] = self.view.luggage_input.text() if hasattr(self.view.luggage_input, 'text') else str(self.view.luggage_input.value()) if hasattr(self.view.luggage_input, 'value') else ""

            if hasattr(self.view, 'fuel_efficiency_input'):
                car_data['fuel_efficiency'] = self.view.fuel_efficiency_input.text() if hasattr(self.view.fuel_efficiency_input, 'text') else ""

            if hasattr(self.view, 'cost_input'):
                car_data['cost'] = self.view.cost_input.text() if hasattr(self.view.cost_input, 'text') else ""

            print(f"   Fallback collected: {car_data}")
            return car_data

        except Exception as e:
            print(f"❌ Error in fallback method: {e}")
            import traceback
            traceback.print_exc()
            return {}

    def handle_register_car(self):
        """Handle the car registration process"""
        print("\n" + "="*50)
        print("🚗 REGISTER CAR BUTTON CLICKED")
        print("="*50)

        try:
            # Check if we have car model
            if self.car_model is None:
                print("❌ Car model not available!")
                self.view.show_error("Database connection error. Car model not loaded.")
                return

            # Get data from view
            print("📋 Getting car data from view...")

            # Check if view has get_car_data method, if not use fallback
            if hasattr(self.view, 'get_car_data'):
                car_data = self.view.get_car_data()
            else:
                print("⚠️ View missing get_car_data() method, using fallback...")
                car_data = self._get_car_data_fallback()

            print(f"   Got data: {car_data}")

            # Validate data
            print("✅ Validating car data...")
            missing_fields = self._validate_car_data(car_data)

            if missing_fields:
                # Highlight missing fields in view
                print(f"❌ Missing fields: {missing_fields}")
                if hasattr(self.view, 'highlight_missing_fields'):
                    self.view.highlight_missing_fields(missing_fields)
                self.view.show_error(f"Please fill in: {', '.join(missing_fields)}")
                return

            print("✅ All fields validated!")

            # Reset field styles
            if hasattr(self.view, 'reset_field_styles'):
                self.view.reset_field_styles()

            # Register the car in database
            print("💾 Attempting to save to database...")
            if self._register_car(car_data):
                # Clear all fields on success
                if hasattr(self.view, 'clear_inputs'):
                    self.view.clear_inputs()

                # ✨ REFRESH PARENT GUI TABLE (Same as register_service_controller)
                if self.parent_gui and hasattr(self.parent_gui, 'load_data'):
                    print("🔄 Calling parent_gui.load_data() to refresh all tables...")
                    try:
                        self.parent_gui.load_data()
                        print("✅ Parent GUI refreshed")
                    except Exception as refresh_error:
                        print(f"❌ Error during refresh: {refresh_error}")
                        import traceback
                        traceback.print_exc()
                else:
                    print("❌ parent_gui or load_data not available!")
                    print(f"   parent_gui: {self.parent_gui}")
                    if self.parent_gui:
                        print(f"   has load_data: {hasattr(self.parent_gui, 'load_data')}")

                self.view.show_success("Car registered successfully!")
                print("✅ Car registered and saved to database!")
            else:
                self.view.show_error("Failed to register car. Check database connection.")
                print("❌ Failed to save to database")

        except Exception as e:
            print(f"💥 EXCEPTION in handle_register_car: {e}")
            import traceback
            traceback.print_exc()
            self.view.show_error(f"Error: {str(e)}")

    def _validate_car_data(self, car_data):
        """
        Validate car registration data
        :param car_data: Dictionary of car data
        :return: List of missing field names
        """
        required_fields = [
            "brand",
            "transmission",
            "fuel",
            "seats",
            "luggage",
            "fuel_efficiency",
            "cost"
        ]

        missing_fields = []
        for field in required_fields:
            value = car_data.get(field, "").strip()
            if not value:
                missing_fields.append(field.replace("_", " ").title())

        return missing_fields

    def _register_car(self, car_data):
        """
        Register car in database
        :param car_data: Dictionary of car data
        :return: True if successful, False otherwise
        """
        try:
            # Extract data
            brand = car_data.get("brand", "")
            transmission = car_data.get("transmission", "")
            fuel_type = car_data.get("fuel", "")
            ac = car_data.get("ac", "Yes")  # Default to Yes
            seats = car_data.get("seats", "")
            luggage = car_data.get("luggage", "")
            fuel_efficiency = car_data.get("fuel_efficiency", "")
            cost = car_data.get("cost", "")
            image_filename = car_data.get("image")


            print(f"   Brand: {brand}")
            print(f"   Transmission: {transmission}")
            print(f"   Fuel: {fuel_type}")
            print(f"   AC: {ac}")
            print(f"   Seats: {seats}")
            print(f"   Luggage: {luggage}")
            print(f"   Efficiency: {fuel_efficiency}")
            print(f"   Cost: {cost}")
            print(f"   Image filename: {image_filename}")

            # Call car model to register in database
            success = self.car_model.register_car(
                brand=brand,
                transmission=transmission,
                fuel_type=fuel_type,
                ac=ac,
                seats=seats,
                luggage=luggage,
                fuel_efficiency=fuel_efficiency,
                price_per_day=cost,
                image_filename = image_filename
            )

            return success

        except Exception as e:
            print(f"❌ Car registration error: {e}")
            import traceback
            traceback.print_exc()
            return False