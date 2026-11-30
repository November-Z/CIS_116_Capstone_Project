
# Restaurant Management System

**CIS 116 Capstone Project · Group 11**

## Overview

The Restaurant Management System is a Python application designed to simplify restaurant operations by connecting customers, kitchen staff, and managers. It streamlines the ordering process, food preparation, inventory management, and sales tracking within a single application.

## Application Workflow

Users select one of three roles from the home menu: Customer, Kitchen, or Manager. Customers browse the menu and submit orders to the kitchen. Kitchen staff prepare orders and mark them as completed, automatically updating inventory and revenue. Managers maintain the menu, monitor inventory, and review sales statistics. Users can return to the home menu or exit the application at any time.

## Core Features

<!-- Upload the image to the assets folder as system-overview.png -->

<p align="center">
  <img src="c0eaadb2d550260766b77eca5f42d790.png" alt="Restaurant Management System Overview" width="800">
</p>

<p align="center">
  <em>Figure 1. System Architecture and Data Flow</em>
</p>

### Customer System

Customers can browse the menu, view recommendations, rate dishes, manage their shopping carts, and place orders. The system calculates the total price and checks item availability before accepting an order.

### Kitchen System

Kitchen staff can view incoming orders, track their progress, and update their status. Completing an order updates the corresponding inventory quantities and sales revenue.

### Manager System

Managers can add or remove menu items, update prices and discounts, restock inventory, and review sales statistics, including total revenue and best-selling dishes.

### Optional Extensions

Potential extensions include budget-based food recommendations, manager-selected dish recommendations, and a table management system that associates customer orders with specific tables.

## Originality Statement

The project extends concepts from previous coursework by integrating three interdependent systems into a single application. Rather than serving one user or performing an isolated task, it models the complete restaurant ordering process, from order placement to preparation and sales management.

## Course Concept Plan

| Concept | Application |
| :--- | :--- |
| Conditionals | Role selection, input validation, and availability checks |
| Loops | Menu navigation and iteration through orders and items |
| Functions | Modular operations and reusable logic |
| Lists | Shopping carts and order collections |
| Dictionaries | Menu items, inventory, and sales records |
| File handling | Data persistence and receipt generation |

Functions, lists, and dictionaries will form the foundation of the application. Classes and objects are optional and may be introduced if they improve code organization.

## Data and Validation

Application data, including menu items, inventory, orders, ratings, and sales records, will be managed using Python lists and dictionaries. JSON files will preserve data between sessions, while text files will store customer receipts. Invalid input will prompt users to try again. Missing data files will be initialized with appropriate default values.

## Team Plan

| Member | GitHub | Responsibility |
| :--- | :--- | :--- |
| Evan Slavik | [edslavik](https://github.com/edslavik) | Customer System |
| Blake Addis | [bladdis1](https://github.com/bladdis1) | Kitchen System |
| Arnold Zhang | [November-Z](https://github.com/November-Z) | Manager System |

Each member will develop their assigned system using shared data structures. The team will integrate and test each module throughout development, review changes after pushes, and resolve issues collaboratively.

## Proposed Repository Structure

```text
restaurant-management-system/
├── README.md
├── main.py
├── customer.py
├── kitchen.py
├── manager.py
├── storage.py
├── data/
│   ├── menu.json
│   ├── orders.json
│   └── sales.json
└── receipts/
```

`main.py` serves as the application entry point, while `storage.py` manages shared data persistence across the three systems.
