/** @odoo-module **/
import { registry } from "@web/core/registry";

export const newBookingNotificationService = {
    dependencies: ["bus_service", "notification", "action"],
    start(env, { bus_service, notification, action }) {
        console.log("Tour Notification Service: Starting and subscribing to admin_channel...");
        bus_service.addChannel("admin_channel");
        
        bus_service.subscribe("new_booking", (payload) => {
            console.log("Tour Notification Service: Received new_booking event!", payload);
            const audio = new Audio('/tour_notification/static/src/sound/notify.mp3');
            audio.play().catch(e => console.warn("Audio play failed:", e));
            
            notification.add("📢 You have a new booking! Please check the Booking Calendar.", {
                type: "info",
                sticky: true,
            });
            
            // Auto-Refresh Logic:
            // Check if the current URL has model=tour.booking to verify we are on the bookings list/form
            if (window.location.hash.includes('model=tour.booking')) {
                console.log("Auto-refreshing tour.booking view...");
                window.location.reload();
            }
        });
    }
};

registry.category("services").add("tour_notification.newBookingNotification", newBookingNotificationService);
