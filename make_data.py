"""Creates the fake CSV files for the Airtable demo base. All people, files and numbers are invented."""
import csv
from datetime import date
from pathlib import Path
OUT = Path(__file__).parent / "data"
clients = [
 ("Nora Demo","nora@example.com","Canada","English","Email"),
 ("Luc Exemple","luc@example.com","Canada","French","Phone"),
 ("Aylin Sample","aylin@example.com","Azerbaijan","English","Email"),
 ("Marco Testa","marco@example.com","Italy","English","Email"),
 ("Demo Export Ltd","office@example.com","Canada","English","Email"),
 ("Sofia Muster","sofia@example.com","Germany","English","Phone"),
 ("Fictional School Inc","admin@example.com","Canada","French","Email"),
 ("Omar Placeholder","omar@example.com","UAE","English","Email"),
]
S = {  # status -> (next step, who)
 "1 New inquiry":("Send quote","Assistant"),
 "2 Quote sent":("Follow up on quote","Assistant"),
 "3 Waiting for payment":("Send payment reminder","Assistant"),
 "4 Waiting for documents":("Ask client for originals","Assistant"),
 "5 In progress":("Check status with the authority","Owner"),
 "6 Shipped":("Confirm delivery with client","Assistant"),
 "7 Delivered":("",""),
}
R = [ # client, document, destination, service, status, received, due, price, paid, tracking
 ("Nora Demo","Birth certificate","Italy","Apostille","1 New inquiry","2026-12-19","2026-12-21",0,"No",""),
 ("Luc Exemple","Diploma","France","Apostille","1 New inquiry","2026-12-18","2026-12-19",0,"No",""),
 ("Aylin Sample","Power of attorney","Azerbaijan","Apostille","2 Quote sent","2026-12-16","2026-12-22",180,"No",""),
 ("Marco Testa","Marriage certificate","Italy","Apostille","2 Quote sent","2026-12-11","2026-12-16",160,"No",""),
 ("Demo Export Ltd","Certificate of origin","UAE","Legalization","3 Waiting for payment","2026-12-14","2026-12-21",420,"No",""),
 ("Sofia Muster","Police certificate","Germany","Apostille","3 Waiting for payment","2026-12-15","2026-12-23",170,"No",""),
 ("Fictional School Inc","Transcript","Spain","Apostille","4 Waiting for documents","2026-12-10","2026-12-18",240,"Yes",""),
 ("Omar Placeholder","Degree certificate","UAE","Legalization","4 Waiting for documents","2026-12-13","2026-12-22",390,"Yes",""),
 ("Demo Export Ltd","Commercial invoice","Egypt","Legalization","5 In progress","2026-12-07","2026-12-22",450,"Yes",""),
 ("Nora Demo","Marriage certificate","Italy","Apostille","5 In progress","2026-12-08","2026-12-17",160,"Yes",""),
 ("Aylin Sample","Diploma","Azerbaijan","Apostille","5 In progress","2026-12-12","2026-12-24",180,"Yes",""),
 ("Luc Exemple","Birth certificate","France","Apostille","6 Shipped","2026-12-03","2026-12-21",160,"Yes","DEMO-TRK-0001"),
 ("Omar Placeholder","Power of attorney","UAE","Legalization","6 Shipped","2026-12-01","2026-12-19",410,"Yes","DEMO-TRK-0002"),
 ("Sofia Muster","Birth certificate","Germany","Apostille","7 Delivered","2026-11-20","",170,"Yes","DEMO-TRK-0003"),
 ("Marco Testa","Diploma","Italy","Apostille","7 Delivered","2026-11-24","",160,"Yes","DEMO-TRK-0004"),
]
T = [
 ("Send quote","1 New inquiry","Reply to a new inquiry within 1 working day","Check document type and destination. Pick the price. Send the template. Set status to 2 Quote sent.","Hello {name}, thank you for your message. The price for your {document} for {destination} is {price}. Would you like to go ahead?","Ask the owner if the destination is new or the price is not in the list"),
 ("Follow up on quote","2 Quote sent","No answer 3 days after the quote","Send one polite follow-up. If there is no answer after 7 more days, tell the owner.","Hello {name}, did you have time to look at our quote for your {document}? I am happy to answer questions.","Ask the owner before giving any discount"),
 ("Send payment reminder","3 Waiting for payment","Payment not received by the due date","Check that the payment has not arrived. Send the reminder. Move the due date 3 days.","Hello {name}, we are ready to start on your {document}. We will begin as soon as we receive your payment.","Pass refunds and payment problems to the owner"),
 ("Ask client for originals","4 Waiting for documents","Paid, but documents not received","Check the mail log. Send the address and packing advice. Update the due date.","Hello {name}, we have received your payment, thank you. Please send us the original {document}. Let me know when you have posted it.","Tell the owner the same day if a document is lost or damaged"),
 ("Check status with the authority","5 In progress","Due date reached","The owner contacts the authority and writes the answer as a comment on the request.","Hello {name}, your {document} is being processed. I will write again when it is ready.","Owner only"),
 ("Confirm delivery with client","6 Shipped","Parcel sent","Open the tracking page. When it is delivered, ask the client to confirm. Set status to 7 Delivered.","Hello {name}, your {document} was delivered today. Could you confirm that everything is correct?","Tell the owner if tracking has not moved for 3 days"),
]
def write(name, head, rows):
    with open(OUT/name,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(head); w.writerows(rows)
names={c[0] for c in clients}
rows=[]
for i,r in enumerate(R,1):
    c,doc,dest,svc,st,rec,due,price,paid,trk=r
    assert c in names and st in S
    assert not due or date.fromisoformat(due)>=date.fromisoformat(rec)
    assert (st[0] in "67")==bool(trk)
    assert (paid=="Yes")==(st[0] in "4567")
    step,who=S[st]
    rows.append((f"REQ-{i:03}",c,doc,dest,svc,st,step,due,who,rec,price or "",paid,trk))
assert {t[0] for t in T}=={v[0] for v in S.values() if v[0]}
write("1_Clients.csv",["Client","Email","Country","Language","Prefers"],clients)
write("2_Guides.csv",["Step","Used at status","When","What to do","Reply template","Ask the owner"],T)
write("3_Requests.csv",["Request","Client","Document","Destination","Service","Status","Next step","Next step due","Who","Received","Price","Paid","Tracking number"],rows)
late=[r[0] for r in rows if r[7] and r[7]<"2026-12-20"]
print(len(clients),"clients,",len(T),"guides,",len(rows),"requests; overdue on 2026-12-20:",late)
