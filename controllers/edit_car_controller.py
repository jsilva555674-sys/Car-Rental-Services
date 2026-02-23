"""
Edit Car Controller
Handles car editing business logic
"""
from .base_controller import BaseController


class EditCarController(BaseController):
    def __init__(self, view, car_id, parent_controller):
        """
        Initialize edit car controller
        :param view: EditCarGui instance
        :param car_id: ID of car being edited
        :param parent_controller: StaffGui instance (parent view to refresh tables)
        """
        super().__init__(view)
        self.car_id = car_id
        self.parent_controller = parent_controller

        # Connect signals
        self._connect_signals()

        print(f"✅ EditCarController initialized for car ID: {car_id}")

    def _connect_signals(self):
        """Connect view signals to controller methods"""
        self.view.update_btn.clicked.connect(self.handle_update_car)

    def handle_update_car(self):
        """Handle car update"""
        print(f"🔧 Updating car ID: {self.car_id}...")

        # Get data from view
        car_data = self.view.get_car_data()

        # Validate data
        missing_fields = self._validate_car_data(car_data)

        if missing_fields:
            # Highlight missing fields
            self.view.highlight_missing_fields(missing_fields)
            self.view.show_error(f"Please fill in: {', '.join(missing_fields)}")
            return

        # Reset field styles
        self.view.reset_field_styles()

        # Update car in database
        if self._update_car_in_db(car_data):
            self.view.show_success("Car updated successfully!")

            # Refresh parent's car tables
            if self.parent_controller:
                self.parent_controller.refresh_car_tables()

            # Close this window
            self.close_view()
        else:
            self.view.show_error("Failed to update car. Please try again.")

    def _validate_car_data(self, car_data):
        """
        Validate car data
        :param car_data: Dictionary of car data
        :return: List of missing field names
        """
        missing = []

        if not car_data.get('brand'):
            missing.append('Brand')
        if not car_data.get('transmission'):
            missing.append('Transmission')
        if not car_data.get('fuel_type'):
            missing.append('Fuel Type')
        if not car_data.get('seats'):
            missing.append('Seats')
        if not car_data.get('luggage'):
            missing.append('Luggage')
        if not car_data.get('fuel_efficiency'):
            missing.append('Fuel Efficiency')
        if not car_data.get('price_per_day'):
            missing.append('Price Per Day')

        return missing

    def _update_car_in_db(self, car_data):
        """
        Update car in database
        :param car_data: Dictionary of car data
        :return: True if successful, False otherwise
        """
        try:
            from controllers.database.car import update_car

            # Determine if we have a new image
            new_image = None
            if car_data.get('image') and car_data['image'] != self.view.current_image:
                new_image = car_data['image']

            # Call update function
            success = update_car(
                car_id=self.car_id,
                brand=car_data['brand'],
                transmission=car_data['transmission'],
                fuel=car_data['fuel_type'],
                seats=car_data['seats'],
                luggage=car_data['luggage'],
                ac=car_data['ac'],
                fuel_efficiency=car_data['fuel_efficiency'],
                cost=float(car_data['price_per_day']),
                image=new_image  # None if no change, filename if changed
            )

            if success:
                print(f"✅ Car {self.car_id} updated successfully")

            return success

        except Exception as e:
            print(f"❌ Error updating car: {e}")
            import traceback
            traceback.print_exc()
            return False