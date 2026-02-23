"""
ReportController.py - Handles business logic and coordinates Model & View
Enhanced version with quick filters and professional PDF export
"""
from datetime import datetime, timedelta
from PyQt6.QtWidgets import QFileDialog, QMessageBox, QLabel
from PyQt6.QtCore import QDate
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import io
import os


class ReportController:
    """Controller for managing report operations"""

    def __init__(self, model, view, parent_widget, current_user=None):
        """
        Initialize ReportController

        Args:
            model: ReportModel instance
            view: ReportView instance
            parent_widget: Parent QWidget
            current_user: Dictionary with user info or username string
        """
        self.model = model
        self.view = view
        self.parent = parent_widget
        self.current_report_type = "full"

        # Extract username from user info
        if current_user:
            if isinstance(current_user, dict):
                self.current_user = current_user.get('Username', 'Unknown User')
                self.user_role = current_user.get('Role', 'Unknown Role')
            else:
                self.current_user = current_user
                self.user_role = 'Unknown Role'
        else:
            self.current_user = 'System'
            self.user_role = 'Unknown Role'

        print(f"✅ ReportController initialized with user: {self.current_user} ({self.user_role})")

        # Date filter state
        self.filter_start_date = None
        self.filter_end_date = None

        # Connect signals
        self.connect_signals()

        # Load initial data
        self.load_report("full")

    def connect_signals(self):
        """Connect UI signals to controller methods"""
        self.view.btn_full.clicked.connect(lambda: self.load_report("full"))
        self.view.btn_rental.clicked.connect(lambda: self.load_report("rental"))
        self.view.btn_service.clicked.connect(lambda: self.load_report("service"))
        self.view.export_btn.clicked.connect(self.export_to_pdf)

        # Connect date filter signals
        self.view.filter_btn.clicked.connect(self.apply_date_filter)
        self.view.clear_filter_btn.clicked.connect(self.clear_date_filter)

        # Connect quick filter
        self.view.quick_filter.currentTextChanged.connect(self.apply_quick_filter)

    def apply_quick_filter(self, filter_type):
        """Apply quick date filter based on selection"""
        today = QDate.currentDate()

        if filter_type == "Today":
            start_date = today
            end_date = today
        elif filter_type == "This Week":
            start_date = today.addDays(-today.dayOfWeek() + 1)
            end_date = today
        elif filter_type == "This Month":
            start_date = QDate(today.year(), today.month(), 1)
            end_date = today
        elif filter_type == "Last Month":
            last_month = today.addMonths(-1)
            start_date = QDate(last_month.year(), last_month.month(), 1)
            end_date = QDate(last_month.year(), last_month.month(), last_month.daysInMonth())
        elif filter_type == "Last 3 Months":
            start_date = today.addMonths(-3)
            end_date = today
        elif filter_type == "Last 6 Months":
            start_date = today.addMonths(-6)
            end_date = today
        elif filter_type == "This Year":
            start_date = QDate(today.year(), 1, 1)
            end_date = today
        else:  # Custom Range
            return

        # Update the date edit widgets
        self.view.start_date.setDate(start_date)
        self.view.end_date.setDate(end_date)

        # Apply the filter
        self.filter_start_date = start_date.toPyDate()
        self.filter_end_date = end_date.toPyDate()

        # Update display
        self.view.update_date_range_display(self.filter_start_date, self.filter_end_date)

        # Reload current report with filter
        self.load_report(self.current_report_type)

    def apply_date_filter(self):
        """Apply date range filter"""
        start_date = self.view.start_date.date().toPyDate()
        end_date = self.view.end_date.date().toPyDate()

        if start_date > end_date:
            msg_box = QMessageBox(self.parent)
            msg_box.setIcon(QMessageBox.Icon.Warning)
            msg_box.setWindowTitle("Invalid Date Range")
            msg_box.setText("Start date cannot be after end date!")
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: white;
                }
                QMessageBox QLabel {
                    color: #2c3e50;
                    font-size: 13px;
                    font-weight: normal;
                }
                QMessageBox QPushButton {
                    background-color: #f39c12;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 8px 20px;
                    font-weight: bold;
                    font-size: 12px;
                    min-width: 80px;
                }
                QMessageBox QPushButton:hover {
                    background-color: #e67e22;
                }
            """)
            msg_box.exec()
            return

        self.filter_start_date = start_date
        self.filter_end_date = end_date

        # Update display
        self.view.update_date_range_display(start_date, end_date)

        # Set quick filter to custom
        self.view.quick_filter.setCurrentText("Custom Range")

        # Reload current report with filter
        self.load_report(self.current_report_type)

    def clear_date_filter(self):
        """Clear date range filter"""
        self.filter_start_date = None
        self.filter_end_date = None

        # Update display
        self.view.update_date_range_display(None, None)

        # Reset quick filter
        self.view.quick_filter.setCurrentText("Custom Range")

        # Reload current report without filter
        self.load_report(self.current_report_type)

    def load_report(self, report_type):
        """Load and display report"""
        self.current_report_type = report_type
        self.view.update_button_states(report_type)

        if report_type == "rental":
            self.load_rental_report()
        elif report_type == "service":
            self.load_service_report()
        else:
            self.load_full_report()

    def format_date(self, date_value):
        """Format date value for display"""
        if date_value is None:
            return "N/A"
        if isinstance(date_value, str):
            return date_value
        try:
            return date_value.strftime('%Y-%m-%d')
        except:
            return str(date_value)

    def filter_data_by_date(self, data, date_column_index):
        """Filter data by date range"""
        if not self.filter_start_date or not self.filter_end_date:
            return data

        filtered_data = []
        for row in data:
            date_value = row[date_column_index]

            # Convert to date object if needed
            if isinstance(date_value, str):
                try:
                    date_value = datetime.strptime(date_value, '%Y-%m-%d').date()
                except:
                    continue
            elif hasattr(date_value, 'date'):
                date_value = date_value.date()

            # Check if within range
            if self.filter_start_date <= date_value <= self.filter_end_date:
                filtered_data.append(row)

        return filtered_data

    def load_rental_report(self):
        """Load rental report"""
        # Get data from model
        rental_data = self.model.get_rental_data()

        # Apply date filter (DateRented is at index 3)
        rental_data = self.filter_data_by_date(rental_data, 3)

        monthly_data = self.model.get_rental_monthly_stats(self.filter_start_date, self.filter_end_date)
        summary = self.model.calculate_rental_summary(rental_data)

        # Update summary with professional boxes
        summary_data = [
            ("Total Rentals", str(summary['total']), "All rental transactions"),
            ("Completed", str(summary['completed']), "Successfully completed"),
            ("Active Rentals", str(summary['active']), "Currently ongoing"),
            ("Total Revenue", f"₱{summary['revenue']:,.2f}", "Combined earnings")
        ]
        self.view.update_summary(summary_data)

        # Format dates in rental data
        formatted_data = []
        for row in rental_data:
            formatted_row = list(row)
            formatted_row[3] = self.format_date(row[3])
            formatted_row[4] = self.format_date(row[4])
            formatted_row[5] = self.format_date(row[5])
            formatted_data.append(tuple(formatted_row))

        # Update table
        headers = ["ID", "Customer", "Car", "Start Date", "End Date", "Returned", "Price", "Status", "Staff"]
        self.view.update_table(headers, formatted_data)

        # Update graph
        months = [d[0] for d in monthly_data]
        revenue = [float(d[2]) for d in monthly_data]
        self.view.draw_graph((months, revenue), "rental")

    def load_service_report(self):
        """Load service report"""
        # Get data from model
        service_data = self.model.get_service_data()

        # Apply date filter (ServiceDate is at index 3)
        service_data = self.filter_data_by_date(service_data, 3)

        monthly_data = self.model.get_service_monthly_stats(self.filter_start_date, self.filter_end_date)
        summary = self.model.calculate_service_summary(service_data)

        # Update summary with professional boxes
        summary_data = [
            ("Total Services", str(summary['total']), "All service bookings"),
            ("Completed", str(summary['completed']), "Successfully completed"),
            ("Pending", str(summary['pending']), "Awaiting completion"),
            ("Total Revenue", f"₱{summary['revenue']:,.2f}", "Combined earnings")
        ]
        self.view.update_summary(summary_data)

        # Format dates in service data
        formatted_data = []
        for row in service_data:
            formatted_row = list(row)
            formatted_row[3] = self.format_date(row[3])
            formatted_data.append(tuple(formatted_row))

        # Update table
        headers = ["ID", "Customer", "Service", "Date", "Cost", "Status", "Staff"]
        self.view.update_table(headers, formatted_data)

        # Update graph
        months = [d[0] for d in monthly_data]
        revenue = [float(d[2]) for d in monthly_data]
        self.view.draw_graph((months, revenue), "service")

    def load_full_report(self):
        """Load full combined report"""
        # Get data from model
        rental_data = self.model.get_rental_data()
        service_data = self.model.get_service_data()

        # Apply date filters
        rental_data = self.filter_data_by_date(rental_data, 3)
        service_data = self.filter_data_by_date(service_data, 3)

        rental_monthly = self.model.get_rental_monthly_stats(self.filter_start_date, self.filter_end_date)
        service_monthly = self.model.get_service_monthly_stats(self.filter_start_date, self.filter_end_date)

        rental_summary = self.model.calculate_rental_summary(rental_data)
        service_summary = self.model.calculate_service_summary(service_data)

        # Update summary with professional boxes
        total_revenue = rental_summary['revenue'] + service_summary['revenue']
        total_transactions = rental_summary['total'] + service_summary['total']
        summary_data = [
            ("Total Transactions", str(total_transactions), "Rentals + Services"),
            ("Rental Revenue", f"₱{rental_summary['revenue']:,.2f}", f"{rental_summary['total']} transactions"),
            ("Service Revenue", f"₱{service_summary['revenue']:,.2f}", f"{service_summary['total']} transactions"),
            ("Combined Revenue", f"₱{total_revenue:,.2f}", "Total earnings")
        ]
        self.view.update_summary(summary_data)

        # Combine data for table
        combined_data = []
        for r in rental_data:
            start_date = self.format_date(r[3])
            end_date = self.format_date(r[4])
            date_range = f"{start_date} to {end_date}"
            combined_data.append(("Rental", r[0], r[1], r[2], date_range, f"₱{float(r[6]):,.2f}", r[7]))
        for s in service_data:
            service_date = self.format_date(s[3])
            combined_data.append(("Service", s[0], s[1], s[2], service_date, f"₱{float(s[4]):,.2f}", s[5]))

        headers = ["Type", "ID", "Customer", "Details", "Date/Period", "Amount", "Status"]
        self.view.update_table(headers, combined_data)

        # Combine monthly data
        months = sorted(set([d[0] for d in rental_monthly] + [d[0] for d in service_monthly]))
        rental_rev = {d[0]: float(d[2]) for d in rental_monthly}
        service_rev = {d[0]: float(d[2]) for d in service_monthly}

        rental_values = [rental_rev.get(m, 0) for m in months]
        service_values = [service_rev.get(m, 0) for m in months]

        self.view.draw_graph((months, rental_values, service_values), "full")

    def export_to_pdf(self):
        """Export current report to PDF with logo and message at bottom"""
        try:
            # Get save location
            file_path, _ = QFileDialog.getSaveFileName(
                self.parent,
                "Export Report to PDF",
                f"ANTO_Report_{self.current_report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                "PDF Files (*.pdf)"
            )

            if not file_path:
                return

            # Create PDF
            doc = SimpleDocTemplate(file_path, pagesize=letter,
                                    topMargin=0.5 * inch, bottomMargin=1.5 * inch,
                                    leftMargin=0.5 * inch, rightMargin=0.5 * inch)

            story = []
            styles = getSampleStyleSheet()

            # Custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#52AB97'),
                spaceAfter=8,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold'
            )

            subtitle_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Normal'],
                fontSize=14,
                textColor=colors.HexColor('#2c3e50'),
                spaceAfter=20,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold'
            )

            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=14,
                textColor=colors.HexColor('#2c3e50'),
                spaceAfter=10,
                spaceBefore=15,
                fontName='Helvetica-Bold'
            )

            info_style = ParagraphStyle(
                'InfoStyle',
                parent=styles['Normal'],
                fontSize=10,
                textColor=colors.HexColor('#7f8c8d'),
                spaceAfter=5,
                alignment=TA_LEFT
            )

            # Title
            story.append(Paragraph("ANTO CAR RENTAL SYSTEM", title_style))
            story.append(Paragraph(f"{self.current_report_type.upper()} REPORT", subtitle_style))

            # Export metadata
            export_time = datetime.now().strftime('%B %d, %Y at %I:%M %p')
            story.append(Paragraph(f"<b>Generated:</b> {export_time}", info_style))

            # Show actual username
            if self.current_user:
                story.append(Paragraph(f"<b>Exported by:</b> {self.current_user}", info_style))

            # Show date filter - COPY FROM DATE RANGE
            if self.filter_start_date and self.filter_end_date:
                date_range = f"<b>Date Range:</b> {self.filter_start_date} to {self.filter_end_date}"
                story.append(Paragraph(date_range, info_style))
            else:
                story.append(Paragraph("<b>Date Range:</b> All Records", info_style))

            story.append(Spacer(1, 20))

            # Summary - Professional Format
            story.append(Paragraph("Summary Statistics", heading_style))

            # Get summary data
            summary_table_data = []
            for label in self.view.summary_labels:
                if isinstance(label, QLabel):
                    continue  # Skip QLabel widgets, only process frames

            # Manually extract summary based on report type
            if self.current_report_type == "rental":
                rental_data = self.model.get_rental_data()
                rental_data = self.filter_data_by_date(rental_data, 3)
                summary = self.model.calculate_rental_summary(rental_data)

                summary_table_data = [
                    ["Metric", "Value"],
                    ["Total Rentals", str(summary['total'])],
                    ["Completed", str(summary['completed'])],
                    ["Active Rentals", str(summary['active'])],
                    ["Total Revenue", f"₱{summary['revenue']:,.2f}"]
                ]
            elif self.current_report_type == "service":
                service_data = self.model.get_service_data()
                service_data = self.filter_data_by_date(service_data, 3)
                summary = self.model.calculate_service_summary(service_data)

                summary_table_data = [
                    ["Metric", "Value"],
                    ["Total Services", str(summary['total'])],
                    ["Completed", str(summary['completed'])],
                    ["Pending", str(summary['pending'])],
                    ["Total Revenue", f"₱{summary['revenue']:,.2f}"]
                ]
            else:  # full
                rental_data = self.model.get_rental_data()
                service_data = self.model.get_service_data()
                rental_data = self.filter_data_by_date(rental_data, 3)
                service_data = self.filter_data_by_date(service_data, 3)
                rental_summary = self.model.calculate_rental_summary(rental_data)
                service_summary = self.model.calculate_service_summary(service_data)
                total_revenue = rental_summary['revenue'] + service_summary['revenue']

                summary_table_data = [
                    ["Metric", "Value"],
                    ["Total Transactions", str(rental_summary['total'] + service_summary['total'])],
                    ["Rental Revenue", f"₱{rental_summary['revenue']:,.2f}"],
                    ["Service Revenue", f"₱{service_summary['revenue']:,.2f}"],
                    ["Combined Revenue", f"₱{total_revenue:,.2f}"]
                ]

            # Create summary table
            summary_table = Table(summary_table_data, colWidths=[3*inch, 3*inch])
            summary_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#52AB97')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),  # Black text for data rows
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),  # Normal font for data
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                ('FONTSIZE', (0, 1), (-1, -1), 11),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
                ('LEFTPADDING', (0, 0), (-1, -1), 10),
                ('RIGHTPADDING', (0, 0), (-1, -1), 10),
            ]))
            story.append(summary_table)
            story.append(Spacer(1, 20))

            # Save graph as image
            buf = io.BytesIO()
            self.view.figure.savefig(buf, format='png', dpi=150, bbox_inches='tight')
            buf.seek(0)
            img = Image(buf, width=6.5 * inch, height=3 * inch)
            story.append(Paragraph("Revenue Trend", heading_style))
            story.append(img)
            story.append(Spacer(1, 20))

            # Table data
            story.append(Paragraph("Detailed Transaction Records", heading_style))

            table_data = []
            # Headers
            headers = []
            for col in range(self.view.report_table.columnCount()):
                headers.append(self.view.report_table.horizontalHeaderItem(col).text())
            table_data.append(headers)

            # Data rows (limit to 50)
            for row in range(min(self.view.report_table.rowCount(), 50)):
                row_data = []
                for col in range(self.view.report_table.columnCount()):
                    item = self.view.report_table.item(row, col)
                    row_data.append(item.text() if item else "")
                table_data.append(row_data)

            # Create table
            t = Table(table_data)
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#52AB97')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),  # Black text for data rows
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),  # Normal font for data
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                ('FONTSIZE', (0, 1), (-1, -1), 8),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
            ]))

            story.append(t)
            story.append(Spacer(1, 30))

            # ===== ADD LOGO AND MESSAGE AT BOTTOM =====
            logo_path = "/assets/misc/LOGO_BLACK.png"
            if os.path.exists(logo_path):
                try:
                    logo = Image(logo_path, width=2 * inch, height=0.8 * inch)
                    logo.hAlign = 'CENTER'
                    story.append(logo)
                    story.append(Spacer(1, 10))
                except Exception as e:
                    print(f"Warning: Could not add logo to PDF: {e}")

            # Message below logo
            message_style = ParagraphStyle(
                'MessageStyle',
                parent=styles['Normal'],
                fontSize=10,
                textColor=colors.HexColor('#2c3e50'),
                alignment=TA_CENTER,
                spaceAfter=5
            )

            story.append(Paragraph("Thank you for choosing ANTO Car Rental System", message_style))
            story.append(Paragraph("For inquiries, please contact us at info@antocarrental.com", message_style))
            story.append(Paragraph(f"Report generated on {export_time}", message_style))

            # Build PDF
            doc.build(story)

            # Create styled message box
            msg_box = QMessageBox(self.parent)
            msg_box.setIcon(QMessageBox.Icon.Information)
            msg_box.setWindowTitle("Export Successful")
            msg_box.setText(f"Report exported successfully to:\n{file_path}")
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: white;
                }
                QMessageBox QLabel {
                    color: #2c3e50;
                    font-size: 13px;
                    font-weight: normal;
                }
                QMessageBox QPushButton {
                    background-color: #52AB97;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 8px 20px;
                    font-weight: bold;
                    font-size: 12px;
                    min-width: 80px;
                }
                QMessageBox QPushButton:hover {
                    background-color: #449987;
                }
            """)
            msg_box.exec()

        except Exception as e:
            import traceback
            traceback.print_exc()
            # Create styled error message box
            msg_box = QMessageBox(self.parent)
            msg_box.setIcon(QMessageBox.Icon.Critical)
            msg_box.setWindowTitle("Export Failed")
            msg_box.setText(f"Failed to export report:\n{str(e)}")
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: white;
                }
                QMessageBox QLabel {
                    color: #2c3e50;
                    font-size: 13px;
                    font-weight: normal;
                }
                QMessageBox QPushButton {
                    background-color: #e74c3c;
                    color: white;
                    border: none;
                    border-radius: 5px;
                    padding: 8px 20px;
                    font-weight: bold;
                    font-size: 12px;
                    min-width: 80px;
                }
                QMessageBox QPushButton:hover {
                    background-color: #c0392b;
                }
            """)
            msg_box.exec()