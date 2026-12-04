import heapq
from dataclasses import dataclass
from functools import total_ordering

@dataclass(frozen=True)
class Registration:
    learner_id:str; name:str; course:str; score:int; registered_at:int
prerequisites=frozenset({'PY101','CS100'})
completed={'L101':{'PY101','CS100'},'L102':{'PY101'},'L103':{'PY101','CS100','DB101'},'L104':{'PY101','CS100'},'L105':{'CS100'},'L106':{'PY101','CS100'}}
registrations=[
Registration('L101','Asha','AI201',91,1),Registration('L102','Bala','AI201',88,2),Registration('L103','Charan','AI201',95,3),Registration('L101','Asha','AI201',91,4),Registration('L104','Divya','AI201',91,5),Registration('L105','Eshan','AI201',84,6),Registration('L106','Farah','AI201',88,7),Registration('L102','Bala','AI201',88,8),Registration('L107','Gokul','AI201',79,9),Registration('L108','Hari','AI201',93,10)]
print('COURSE WAITLIST'); seen=set(); unique=[]
for r in registrations:
    k=(r.learner_id,r.course)
    if k not in seen: seen.add(k); unique.append(r)
print(f'Registrations received: {len(registrations)}; duplicates removed: {len(registrations)-len(unique)}; unique: {len(unique)}')
ordered=sorted(unique,key=lambda r:(-r.score,r.registered_at,r.learner_id))
print('\nFINAL ROSTER (score desc, registration time asc, learner ID asc)')
for r in ordered: print(f'{r.learner_id} {r.name:<8} score={r.score} registered={r.registered_at}')
heap=[(-r.score,r.registered_at,r.learner_id,r) for r in unique]; heapq.heapify(heap)
print('\nPROMOTION ORDER FROM HEAP')
while heap:
    _,_,_,r=heapq.heappop(heap); print(f'{r.name} ({r.learner_id})')
@total_ordering
@dataclass(frozen=True)
class RankedLearner:
    score:int; registered_at:int; learner_id:str
    def _key(self): return (-self.score,self.registered_at,self.learner_id)
    def __lt__(self,other): return self._key()<other._key()
    def __eq__(self,other): return self._key()==other._key()
print('\nCOMPARATOR-STYLE ORDER:',[r.learner_id for r in sorted(RankedLearner(x.score,x.registered_at,x.learner_id) for x in unique)])
def eligible_learners(records):
    for r in records:
        if prerequisites.issubset(completed.get(r.learner_id,set())): yield r
print('\nELIGIBLE LEARNERS (LAZY GENERATOR)')
for r in eligible_learners(ordered): print(f'{r.learner_id} {r.name}')
print('\nPREREQUISITE CHECKS')
for r in ordered:
    done=completed.get(r.learner_id,set()); missing=prerequisites-done; extra=done-prerequisites
    print(f'{r.learner_id}: eligible={prerequisites.issubset(done)}, missing={sorted(missing)}, other completed={sorted(extra)}')
