from collections import Counter, defaultdict
from dataclasses import dataclass
import heapq
from operator import attrgetter

@dataclass(frozen=True)
class Ticket:
    number:int; user:str; summary:str; priority:int; created:int; category:str
    def duplicate_key(self): return self.user.casefold(), self.summary.strip().casefold()

class TicketIterator:
    def __init__(self, tickets): self._tickets=iter(tickets)
    def __iter__(self): return self
    def __next__(self): return next(self._tickets)

raw=[
(101,'Asha','Login issue',3,9,'Access'),(102,'Bala','Payment failed',5,8,'Billing'),(103,'Asha','Login issue',2,7,'Access'),(104,'Charan','App is slow',2,10,'Performance'),(105,'Divya','Reset password',4,6,'Access'),(106,'Eshan','Refund status',3,11,'Billing'),(107,'Farah','Cannot upload file',4,5,'Technical'),(108,'Gokul','Login issue',5,4,'Access'),(109,'Hari','Printer offline',1,12,'Hardware'),(110,'Isha','Payment failed',4,3,'Billing'),(111,'Jeeva','App is slow',3,13,'Performance'),(112,'Kavi','Email not received',2,14,'Communication'),(113,'Latha','Account locked',5,2,'Access'),(114,'Manoj','Refund status',2,15,'Billing'),(115,'Nila','Cannot upload file',3,16,'Technical'),(116,'Omar','VPN issue',4,1,'Network'),(117,'Priya','Printer offline',2,17,'Hardware'),(118,'Quinn','Page not loading',3,18,'Technical'),(119,'Ravi','Payment failed',1,19,'Billing'),(120,'Sara','Email not received',4,20,'Communication'),(121,'Tara','Account locked',3,21,'Access'),(122,'Uma','VPN issue',2,22,'Network'),(123,'Vikram','Slow checkout',5,23,'Performance'),(124,'Wafa','App crash',4,24,'Technical'),(125,'Xavier','Order missing',3,25,'Orders'),(126,'Yamini','Refund status',5,26,'Billing'),(127,'Zara','Cannot upload file',1,27,'Technical'),(128,'Bala','Payment failed',4,28,'Billing'),(129,'Asha','Login issue',1,29,'Access'),(130,'Charan','App is slow',5,30,'Performance')]
tickets=[Ticket(*x) for x in raw]
print('SUPPORT TICKET QUEUE'); print('Input tickets:',len(tickets))
unique={}
for t in tickets:
    k=t.duplicate_key()
    if k not in unique or t.created<unique[k].created: unique[k]=t
clean=list(unique.values()); print(f'After duplicate removal: {len(clean)} (removed {len(tickets)-len(clean)})')
print('Kept ticket numbers:',', '.join(str(t.number) for t in sorted(clean,key=attrgetter('number'))))
ordered=sorted(clean,key=lambda t:(-t.priority,t.created,t.number))
print('\nSORTED (priority desc, created asc, number asc)')
for t in ordered: print(f'#{t.number} P{t.priority} {t.user:<8} {t.summary}')
heap=[(-t.priority,t.created,t.number,t) for t in clean]; heapq.heapify(heap)
print('\nHEAP WORK ORDER')
while heap:
    _,_,_,t=heapq.heappop(heap); print(f'#{t.number} P{t.priority} {t.summary}')
print('\nTICKETS BY CATEGORY:',dict(sorted(Counter(t.category for t in clean).items())))
counts=defaultdict(int)
for t in clean: counts[t.user]+=1
print('TICKETS BY USER:',dict(sorted(counts.items())))
print('\nCUSTOM ITERATOR - HIGH-PRIORITY TICKETS')
for t in TicketIterator([x for x in ordered if x.priority>=4]): print(f'#{t.number} -> {t.user}: {t.summary}')
