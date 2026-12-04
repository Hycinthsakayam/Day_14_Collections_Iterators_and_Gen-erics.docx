from collections import deque
from dataclasses import dataclass
from functools import total_ordering
from typing import Generic, TypeVar

@dataclass
class Product:
    sku:str; name:str; category:str; stock:int; reorder_level:int; price:float
@dataclass
class Supplier:
    supplier_id:str; name:str
T=TypeVar('T')
class Repository(Generic[T]):
    def __init__(self): self._items={}
    def add(self,key:str,item:T): self._items[key]=item
    def get(self,key:str)->T: return self._items[key]
    def remove(self,key:str): return self._items.pop(key,None)
    def all(self): return list(self._items.values())

inventory={
'SKU101':Product('SKU101','Wireless Mouse','Electronics',8,5,799.00),
'SKU102':Product('SKU102','Notebook','Stationery',42,10,55.00),
'SKU103':Product('SKU103','USB-C Cable','Electronics',4,8,299.00),
'SKU104':Product('SKU104','Desk Chair','Furniture',6,3,3499.00),
'SKU105':Product('SKU105','Pen Set','Stationery',7,12,120.00),
'SKU106':Product('SKU106','Monitor Stand','Furniture',15,5,1299.00)}
print('RETAIL INVENTORY MANAGER')
inventory['SKU107']=Product('SKU107','Webcam','Electronics',9,4,1899.00)
inventory['SKU102'].stock+=5; removed=inventory.pop('SKU106')
print(f"Added SKU107, updated SKU102 stock to {inventory['SKU102'].stock}, removed {removed.sku}")
print('LOW STOCK:',', '.join(f'{p.sku}({p.stock})' for p in inventory.values() if p.stock<p.reorder_level))
print('\nSORTED PRODUCTS')
for p in sorted(inventory.values(),key=lambda p:(p.category,-p.stock,p.name)): print(f'{p.category:<12} {p.stock:>3}  {p.name}')
@total_ordering
@dataclass
class StockRank:
    sku:str; stock:int
    def __lt__(self,other): return self.stock<other.stock
    def __eq__(self,other): return (self.stock,self.sku)==(other.stock,other.sku)
print('\nTOTAL_ORDERING DEMO:',sorted(StockRank(p.sku,p.stock) for p in inventory.values()))
activity=deque(maxlen=10)
for e in ['SKU101 received 5','SKU102 sold 3','SKU103 received 10','SKU104 sold 1','SKU105 received 20','SKU101 sold 2','SKU107 received 4','SKU102 sold 1','SKU103 sold 2','SKU104 received 3','SKU105 sold 5','SKU107 sold 1']: activity.append(e)
print('\nRECENT 10 STOCK MOVEMENTS')
for e in activity: print('-',e)
products=Repository[Product]()
for sku,p in inventory.items(): products.add(sku,p)
suppliers=Repository[Supplier](); suppliers.add('SUP01',Supplier('SUP01','Northwind Supplies')); suppliers.add('SUP02',Supplier('SUP02','City Wholesale'))
print(f'\nGENERIC REPOSITORY: {len(products.all())} products, {len(suppliers.all())} suppliers')
print('PRODUCT LOOKUP SKU103:',products.get('SKU103').name)
a=100;b=100;c=1000;d=1000
print('\nINTEGER CACHING DEMO')
print(f'100: a == b -> {a==b}, a is b -> {a is b}')
print(f'1000: c == d -> {c==d}, c is d -> {c is d} (implementation-dependent)')
