MTS CRM Assignment 

This project is created to add custom module to Odoo's Exsisting CRM Model using Python and XML.

Tech stack used-
Python, Odoo 18, PostgreSQL, XML, Odoo ORM, Git and Github, VS code

Aditional features- 
Customer type- Comapny or Individual
Budget- if Budget > 500000 Priority High else Low
Priority Level- low, medium, high 
Followup Date
Customer Requirement



Python Methods- 
_inhertit - to extend existing CRM  from Odoo
@api.onchange- Helps in changing the priority when budget is higher than 500000
Create(), write() - create new records and and updates them

XML Inheritance - 
inherit_id- refer to existing crm from odoo
group - organize the additional customer field
required - expected budget is compulsary
