
from services.offer_service import update_offer_status

offer_id = int(input("Enter Offer ID: "))
offer_status = input("Enter Offer Status (ACCEPTED/REJECTED): ")

update_offer_status(offer_id, offer_status)
