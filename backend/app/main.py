from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import uuid4

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orders_db = {}
staff_db = {}
accounts_db = {}
jobs_db = {}
sales_db = {}
ads_db = {}
costs_db = {}

class Order(BaseModel):
    customer_name: str
    items: List[str]
    total_amount: float
    status: str = "pending"
    delivery_address: Optional[str] = None
    phone: Optional[str] = None

class OrderUpdate(BaseModel):
    customer_name: Optional[str] = None
    items: Optional[List[str]] = None
    total_amount: Optional[float] = None
    status: Optional[str] = None
    delivery_address: Optional[str] = None
    phone: Optional[str] = None

class Staff(BaseModel):
    name: str
    role: str
    email: str
    phone: str
    hourly_rate: float
    status: str = "active"

class StaffUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    hourly_rate: Optional[float] = None
    status: Optional[str] = None

class Account(BaseModel):
    username: str
    email: str
    role: str
    full_name: str

class AccountUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    full_name: Optional[str] = None

class Job(BaseModel):
    title: str
    description: str
    assigned_to: Optional[str] = None
    status: str = "unassigned"
    priority: str = "medium"
    due_date: Optional[str] = None

class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    assigned_to: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None

class Sale(BaseModel):
    order_id: str
    amount: float
    date: str
    payment_method: str
    customer_name: str

class SaleUpdate(BaseModel):
    order_id: Optional[str] = None
    amount: Optional[float] = None
    date: Optional[str] = None
    payment_method: Optional[str] = None
    customer_name: Optional[str] = None

class Advertisement(BaseModel):
    title: str
    platform: str
    budget: float
    start_date: str
    end_date: str
    status: str = "active"
    impressions: int = 0
    clicks: int = 0

class AdvertisementUpdate(BaseModel):
    title: Optional[str] = None
    platform: Optional[str] = None
    budget: Optional[float] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status: Optional[str] = None
    impressions: Optional[int] = None
    clicks: Optional[int] = None

class Cost(BaseModel):
    category: str
    description: str
    amount: float
    date: str
    recurring: bool = False

class CostUpdate(BaseModel):
    category: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    date: Optional[str] = None
    recurring: Optional[bool] = None

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.post("/api/orders")
async def create_order(order: Order):
    order_id = str(uuid4())
    orders_db[order_id] = {
        "id": order_id,
        **order.dict(),
        "created_at": datetime.now().isoformat()
    }
    return orders_db[order_id]

@app.get("/api/orders")
async def get_orders():
    return list(orders_db.values())

@app.get("/api/orders/{order_id}")
async def get_order(order_id: str):
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders_db[order_id]

@app.put("/api/orders/{order_id}")
async def update_order(order_id: str, order: OrderUpdate):
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    
    update_data = order.dict(exclude_unset=True)
    orders_db[order_id].update(update_data)
    return orders_db[order_id]

@app.delete("/api/orders/{order_id}")
async def delete_order(order_id: str):
    if order_id not in orders_db:
        raise HTTPException(status_code=404, detail="Order not found")
    del orders_db[order_id]
    return {"message": "Order deleted"}

@app.post("/api/staff")
async def create_staff(staff: Staff):
    staff_id = str(uuid4())
    staff_db[staff_id] = {
        "id": staff_id,
        **staff.dict(),
        "created_at": datetime.now().isoformat()
    }
    return staff_db[staff_id]

@app.get("/api/staff")
async def get_staff():
    return list(staff_db.values())

@app.get("/api/staff/{staff_id}")
async def get_staff_member(staff_id: str):
    if staff_id not in staff_db:
        raise HTTPException(status_code=404, detail="Staff member not found")
    return staff_db[staff_id]

@app.put("/api/staff/{staff_id}")
async def update_staff(staff_id: str, staff: StaffUpdate):
    if staff_id not in staff_db:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    update_data = staff.dict(exclude_unset=True)
    staff_db[staff_id].update(update_data)
    return staff_db[staff_id]

@app.delete("/api/staff/{staff_id}")
async def delete_staff(staff_id: str):
    if staff_id not in staff_db:
        raise HTTPException(status_code=404, detail="Staff member not found")
    del staff_db[staff_id]
    return {"message": "Staff member deleted"}

@app.post("/api/accounts")
async def create_account(account: Account):
    account_id = str(uuid4())
    accounts_db[account_id] = {
        "id": account_id,
        **account.dict(),
        "created_at": datetime.now().isoformat()
    }
    return accounts_db[account_id]

@app.get("/api/accounts")
async def get_accounts():
    return list(accounts_db.values())

@app.get("/api/accounts/{account_id}")
async def get_account(account_id: str):
    if account_id not in accounts_db:
        raise HTTPException(status_code=404, detail="Account not found")
    return accounts_db[account_id]

@app.put("/api/accounts/{account_id}")
async def update_account(account_id: str, account: AccountUpdate):
    if account_id not in accounts_db:
        raise HTTPException(status_code=404, detail="Account not found")
    
    update_data = account.dict(exclude_unset=True)
    accounts_db[account_id].update(update_data)
    return accounts_db[account_id]

@app.delete("/api/accounts/{account_id}")
async def delete_account(account_id: str):
    if account_id not in accounts_db:
        raise HTTPException(status_code=404, detail="Account not found")
    del accounts_db[account_id]
    return {"message": "Account deleted"}

@app.post("/api/jobs")
async def create_job(job: Job):
    job_id = str(uuid4())
    jobs_db[job_id] = {
        "id": job_id,
        **job.dict(),
        "created_at": datetime.now().isoformat()
    }
    return jobs_db[job_id]

@app.get("/api/jobs")
async def get_jobs():
    return list(jobs_db.values())

@app.get("/api/jobs/{job_id}")
async def get_job(job_id: str):
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs_db[job_id]

@app.put("/api/jobs/{job_id}")
async def update_job(job_id: str, job: JobUpdate):
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    
    update_data = job.dict(exclude_unset=True)
    jobs_db[job_id].update(update_data)
    return jobs_db[job_id]

@app.delete("/api/jobs/{job_id}")
async def delete_job(job_id: str):
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    del jobs_db[job_id]
    return {"message": "Job deleted"}

@app.post("/api/sales")
async def create_sale(sale: Sale):
    sale_id = str(uuid4())
    sales_db[sale_id] = {
        "id": sale_id,
        **sale.dict(),
        "created_at": datetime.now().isoformat()
    }
    return sales_db[sale_id]

@app.get("/api/sales")
async def get_sales():
    return list(sales_db.values())

@app.get("/api/sales/{sale_id}")
async def get_sale(sale_id: str):
    if sale_id not in sales_db:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sales_db[sale_id]

@app.put("/api/sales/{sale_id}")
async def update_sale(sale_id: str, sale: SaleUpdate):
    if sale_id not in sales_db:
        raise HTTPException(status_code=404, detail="Sale not found")
    
    update_data = sale.dict(exclude_unset=True)
    sales_db[sale_id].update(update_data)
    return sales_db[sale_id]

@app.delete("/api/sales/{sale_id}")
async def delete_sale(sale_id: str):
    if sale_id not in sales_db:
        raise HTTPException(status_code=404, detail="Sale not found")
    del sales_db[sale_id]
    return {"message": "Sale deleted"}

@app.get("/api/sales/stats/summary")
async def get_sales_summary():
    total_sales = sum(sale["amount"] for sale in sales_db.values())
    total_orders = len(sales_db)
    avg_sale = total_sales / total_orders if total_orders > 0 else 0
    
    return {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "average_sale": avg_sale
    }

@app.post("/api/advertisements")
async def create_advertisement(ad: Advertisement):
    ad_id = str(uuid4())
    ads_db[ad_id] = {
        "id": ad_id,
        **ad.dict(),
        "created_at": datetime.now().isoformat()
    }
    return ads_db[ad_id]

@app.get("/api/advertisements")
async def get_advertisements():
    return list(ads_db.values())

@app.get("/api/advertisements/{ad_id}")
async def get_advertisement(ad_id: str):
    if ad_id not in ads_db:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ads_db[ad_id]

@app.put("/api/advertisements/{ad_id}")
async def update_advertisement(ad_id: str, ad: AdvertisementUpdate):
    if ad_id not in ads_db:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    
    update_data = ad.dict(exclude_unset=True)
    ads_db[ad_id].update(update_data)
    return ads_db[ad_id]

@app.delete("/api/advertisements/{ad_id}")
async def delete_advertisement(ad_id: str):
    if ad_id not in ads_db:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    del ads_db[ad_id]
    return {"message": "Advertisement deleted"}

@app.post("/api/costs")
async def create_cost(cost: Cost):
    cost_id = str(uuid4())
    costs_db[cost_id] = {
        "id": cost_id,
        **cost.dict(),
        "created_at": datetime.now().isoformat()
    }
    return costs_db[cost_id]

@app.get("/api/costs")
async def get_costs():
    return list(costs_db.values())

@app.get("/api/costs/{cost_id}")
async def get_cost(cost_id: str):
    if cost_id not in costs_db:
        raise HTTPException(status_code=404, detail="Cost not found")
    return costs_db[cost_id]

@app.put("/api/costs/{cost_id}")
async def update_cost(cost_id: str, cost: CostUpdate):
    if cost_id not in costs_db:
        raise HTTPException(status_code=404, detail="Cost not found")
    
    update_data = cost.dict(exclude_unset=True)
    costs_db[cost_id].update(update_data)
    return costs_db[cost_id]

@app.delete("/api/costs/{cost_id}")
async def delete_cost(cost_id: str):
    if cost_id not in costs_db:
        raise HTTPException(status_code=404, detail="Cost not found")
    del costs_db[cost_id]
    return {"message": "Cost deleted"}

@app.get("/api/costs/stats/summary")
async def get_costs_summary():
    total_costs = sum(cost["amount"] for cost in costs_db.values())
    recurring_costs = sum(cost["amount"] for cost in costs_db.values() if cost.get("recurring", False))
    
    return {
        "total_costs": total_costs,
        "recurring_costs": recurring_costs,
        "one_time_costs": total_costs - recurring_costs
    }

@app.get("/api/dashboard/stats")
async def get_dashboard_stats():
    total_orders = len(orders_db)
    pending_orders = sum(1 for order in orders_db.values() if order["status"] == "pending")
    total_staff = len(staff_db)
    active_staff = sum(1 for staff in staff_db.values() if staff["status"] == "active")
    total_jobs = len(jobs_db)
    unassigned_jobs = sum(1 for job in jobs_db.values() if job["status"] == "unassigned")
    
    total_sales = sum(sale["amount"] for sale in sales_db.values())
    total_costs = sum(cost["amount"] for cost in costs_db.values())
    profit = total_sales - total_costs
    
    return {
        "orders": {
            "total": total_orders,
            "pending": pending_orders
        },
        "staff": {
            "total": total_staff,
            "active": active_staff
        },
        "jobs": {
            "total": total_jobs,
            "unassigned": unassigned_jobs
        },
        "financial": {
            "total_sales": total_sales,
            "total_costs": total_costs,
            "profit": profit
        }
    }
