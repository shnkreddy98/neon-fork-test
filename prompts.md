# Database Schema Change Prompts

These prompts are designed to test incremental database schema changes while maintaining application functionality. Each prompt builds upon the previous state and should be applied sequentially.

## Prompt 1: Add Film Reviews Table

Add a new `film_review` table to store customer reviews for films. The table should have columns for review_id (primary key), film_id (foreign key), customer_id (foreign key), rating (1-5), review_text, and review_date. Update the app to display reviews on a new "Reviews" tab showing film title, customer name, rating, and review text.

## Prompt 2: Add Loyalty Points to Customers

Add a `loyalty_points` column (integer, default 0) to the `customer` table. Update the customer display in the app to show loyalty points next to each customer's name with a badge indicating their tier (Bronze: 0-99, Silver: 100-499, Gold: 500+).

## Prompt 3: Create Film Recommendations Table

Create a new `film_recommendation` table that links films together for "similar films" functionality. It should have recommendation_id (primary key), source_film_id (foreign key to film), recommended_film_id (foreign key to film), and recommendation_score (decimal). Add an endpoint and UI to show recommended films when viewing a film.

## Prompt 4: Add Email Preferences to Customers

Add two new columns to the `customer` table: `email_notifications` (boolean, default true) and `preferred_contact_time` (varchar). Update the customer list view to display these preferences with icons (bell icon for notifications on/off, clock icon for preferred time).

## Prompt 5: Create Staff Schedule Table

Create a new `staff_schedule` table to track when staff members work. Include columns: schedule_id (primary key), staff_id (foreign key), work_date (date), shift_start (time), shift_end (time), and store_id (foreign key). Add a new "Schedules" tab to display upcoming shifts for all staff members.

## Prompt 6: Add Rental Late Fee Tracking

Add a `late_fee_amount` column (decimal, default 0.00) to the `rental` table. Update the rentals view to calculate and display late fees for rentals that weren't returned on time (anything over 7 days from rental_date). Show the fee in red if it's overdue.

## Prompt 7: Create Film Inventory Alert Table

Create a `low_inventory_alert` table to track when films are running low. Include: alert_id (primary key), film_id (foreign key), store_id (foreign key), alert_date (timestamp), threshold_quantity (integer). Add a new API endpoint and simple alert display showing which films are low in stock at each store.

## Prompt 8: Add Customer Watchlist Feature

Create a `customer_watchlist` table with: watchlist_id (primary key), customer_id (foreign key), film_id (foreign key), added_date (timestamp), and priority (integer 1-5). Add a "Watchlists" tab that shows which customers have which films on their watchlist, grouped by customer.

## Prompt 9: Add Film Awards Tracking

Create a `film_award` table to track awards won by films. Include: award_id (primary key), film_id (foreign key), award_name (varchar), award_category (varchar), year_won (integer), and won_or_nominated (varchar - 'won' or 'nominated'). Update the films view to show a count of awards next to films that have won any.

## Prompt 10: Remove Obsolete Payment Fields

Remove the `rental_id` column from the `payment` table as it's no longer needed (assuming we're switching to a different payment tracking system). Update any queries in the app that referenced this column to work without it. The payments view should now only show payment_id, customer_id, staff_id, amount, and payment_date.

---

## Testing Instructions

Run these prompts sequentially on the application. After each prompt:
1. Verify the database schema was updated correctly
2. Run all existing tests to ensure nothing broke
3. Test the new functionality added by the prompt
4. Ensure the application still runs and displays all data correctly

The goal is to verify that schema migrations can be applied incrementally without breaking existing functionality.
