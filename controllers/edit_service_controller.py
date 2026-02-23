"""
Edit Service Controller
Handles editing existing services in the database
"""
from controllers.base_controller import BaseController
from controllers.database.service import get_service_details, update_service


class EditServiceController(BaseController):
    def __init__(self, view, service_id, parent_gui=None):
        """
        Initialize the edit service controller
        :param view: EditServiceGui instance
        :param service_id: ID of the service to edit
        :param parent_gui: Parent StaffGui instance for refresh
        """
        super().__init__(view)
        self.service_id = service_id
        self.parent_gui = parent_gui

        # Connect view signals
        self._connect_signals()
        
        # Load existing service data
        self._load_service_data()

    def _connect_signals(self):
        """Connect view signals to controller slots"""
        self.view.updateservbtn.clicked.connect(self.handle_update_service)

    def _load_service_data(self):
        """Load existing service data into the form"""
        try:
            service_data = get_service_details(self.service_id)
            
            if service_data:
                print(f"✅ Loaded service data: {service_data}")
                self.view.load_service_data(service_data)
            else:
                print(f"❌ No service found with ID {self.service_id}")
                self.view.show_error(f"Service ID {self.service_id} not found!")
                self.close_view()
                
        except Exception as e:
            print(f"❌ Error loading service data: {e}")
            import traceback
            traceback.print_exc()
            self.view.show_error(f"Error loading service: {str(e)}")
            self.close_view()

    def handle_update_service(self):
        """Handle the service update process"""
        print(f"🔧 Updating service ID: {self.service_id}")
        
        # Reset field styles
        self.view.reset_field_styles()
        
        # Get data from view
        service_data = self.view.get_service_data()
        
        service_name = service_data['service_name']
        description = service_data['description']
        price_str = service_data['price']
        duration = service_data['duration']
        
        # Validate inputs
        if not self._validate_inputs(service_name, description, price_str):
            return
        
        # Convert price to float
        try:
            price = float(price_str)
        except ValueError:
            self.view.show_error("Price must be a valid number!")
            self.view.highlight_missing_fields(["Price"])
            return
        
        # Update service in database
        if self._update_service(service_name, description, price):
            self.view.show_success(f"Service '{service_name}' updated successfully!")
            
            # Refresh parent GUI if available
            if self.parent_gui and hasattr(self.parent_gui, 'refresh_services_table'):
                self.parent_gui.refresh_services_table()
            
            # Emit signal
            self.view.service_updated.emit()
            
            # Close window
            self.close_view()

    def _validate_inputs(self, service_name, description, price_str):
        """
        Validate service inputs
        :param service_name: Service name string
        :param description: Description string
        :param price_str: Price string
        :return: True if valid, False otherwise
        """
        missing_fields = []
        
        if not service_name:
            missing_fields.append("Service Name")
        
        if not description:
            missing_fields.append("Description")
        
        if not price_str:
            missing_fields.append("Price")
        
        if missing_fields:
            self.view.show_error(f"Missing required fields: {', '.join(missing_fields)}")
            self.view.highlight_missing_fields(missing_fields)
            return False
        
        # Validate price is a number
        try:
            price = float(price_str)
            if price <= 0:
                self.view.show_error("Price must be greater than 0!")
                self.view.highlight_missing_fields(["Price"])
                return False
        except ValueError:
            self.view.show_error("Price must be a valid number!")
            self.view.highlight_missing_fields(["Price"])
            return False
        
        return True

    def _update_service(self, service_name, description, price):
        """
        Update service in database
        :param service_name: Service name
        :param description: Service description
        :param price: Service price
        :return: True if successful, False otherwise
        """
        try:
            print(f"🔧 Updating service {self.service_id}: {service_name}, Price: ₱{price}")
            
            success = update_service(
                service_id=self.service_id,
                service_type=service_name,
                description=description,
                cost=price
            )
            
            if success:
                print(f"✅ Service {self.service_id} updated successfully!")
                return True
            else:
                print(f"❌ Failed to update service {self.service_id}")
                self.view.show_error("Failed to update service in database.")
                return False
                
        except Exception as e:
            print(f"❌ Error updating service: {e}")
            import traceback
            traceback.print_exc()
            self.view.show_error(f"Update failed: {str(e)}")
            return False
