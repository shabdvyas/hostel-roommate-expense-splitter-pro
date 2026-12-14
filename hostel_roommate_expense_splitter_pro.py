"""Hostel Roommate Expense Splitter Pro - monthly, categorised, min-transaction settle-up."""
from collections import defaultdict

class Ledger:
    def __init__(self,members): self.members=members; self.expenses=[]
    def add(self,payer,amount,category,note,participants=None):
        participants=participants or self.members
        assert payer in self.members and amount>0
        self.expenses.append({"payer":payer,"amount":amount,"category":category,"note":note,"among":list(participants)})
    def balances(self):
        bal=defaultdict(float)
        for e in self.expenses:
            share=e["amount"]/len(e["among"]); bal[e["payer"]]+=e["amount"]
            for m in e["among"]: bal[m]-=share
        return {m:round(bal[m],2) for m in self.members}
    def category_totals(self):
        tot=defaultdict(float)
        for e in self.expenses: tot[e["category"]]+=e["amount"]
        return dict(sorted(tot.items(),key=lambda x:-x[1]))
    def settlements(self):
        """Greedy minimum-transaction settle-up."""
        bal=self.balances(); debtors=sorted([(m,-b) for m,b in bal.items() if b<-0.01],key=lambda x:-x[1])
        creditors=sorted([(m,b) for m,b in bal.items() if b>0.01],key=lambda x:-x[1])
        debtors=[list(x) for x in debtors]; creditors=[list(x) for x in creditors]; out=[]
        i=j=0
        while i<len(debtors) and j<len(creditors):
            pay=min(debtors[i][1],creditors[j][1])
            out.append((debtors[i][0],creditors[j][0],round(pay,2)))
            debtors[i][1]-=pay; creditors[j][1]-=pay
            if debtors[i][1]<0.01: i+=1
            if creditors[j][1]<0.01: j+=1
        return out
    def fairness(self):
        paid=defaultdict(float)
        for e in self.expenses: paid[e["payer"]]+=e["amount"]
        return {m:round(paid[m],2) for m in self.members}

if __name__=="__main__":
    room=Ledger(["Shabd","Ritik","Aman","Kunal"])
    room.add("Shabd",2400,"Groceries","Monthly atta, rice, oil")
    room.add("Ritik",1200,"Utilities","Electricity bill")
    room.add("Aman",800,"Internet","Wi-Fi recharge")
    room.add("Kunal",1600,"Food","Weekend pizza x2")
    room.add("Shabd",600,"Cleaning","Detergent + broom",["Shabd","Ritik","Aman"])
    room.add("Ritik",900,"Groceries","Vegetables week 2")
    total=sum(e["amount"] for e in room.expenses)
    print(f"Hostel Roommate Expense Splitter Pro - December\nTotal spent: Rs {total:,.0f}  | per head avg Rs {total/4:,.0f}\n")
    print("By category:"); [print(f"  {c:12} Rs {v:,.0f}") for c,v in room.category_totals().items()]
    print("\nPaid upfront:"); [print(f"  {m:8} Rs {v:,.0f}") for m,v in room.fairness().items()]
    print("\nBalances (+ gets back / - owes):"); [print(f"  {m:8} Rs {v:+,.2f}") for m,v in room.balances().items()]
    print("\nSettle up (minimum transactions):")
    for a,b,amt in room.settlements(): print(f"  {a} -> {b}: Rs {amt:,.2f}")
