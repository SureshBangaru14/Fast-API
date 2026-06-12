from fastapi import FastAPI

app= FastAPI()


@app.get("/")
def demo():
    return {"message": "Hello API"}


@app.get("/employee")
def employee():
    return {"S.NO": [1, 2], "Name":["Suresh", "Bhargav"]}




####************************************ Path Parameter ***********************************************************####


@app.get("/worker/{id}") # path parameter
def get_worker(id):
    return {"worker_id": id}


############################# Path  Parameter with data type ###################################


@app.get("/worker/{name}")
def get_worker_name(name:str):
    return {"worker_name": name}


@app.get("/salary/{amount}")
def get_salary(amount: float):
    return {"amount": amount}



############################# Path Parameter with Validation #########################################

'''
Here:

gt=0 → must be greater than 0
ge=0 → greater than or equal to 0
lt=100 → less than 100
le=100 → less than or equal to 100

'''


from fastapi import Path

@app.get("/employee/{employee_id}")
def get_employee(
    employee_id: int = Path(..., gt=1, description="Employee ID")
):
    return {"employee_id": employee_id}

############################ Multiple Path Parameter with data type ###################################


@app.get("/worker/{id}/{name}")
def get_worker_info(id:int, name:str):
    
    return {"worker_id": id, "worker name": name}



################################################ Assessment-1 ############################################

@app.get("/grade calculator/{name}/{marks}/{subject}")
def garde_calculator(name: str, marks:float, subject:str):
    
    if 91 < marks <= 100:
        return {"message": f"{name} has scored A1 grade in {subject}, Grading Points: 10"}
    elif 81 < marks <= 90:
        return {"message": f"{name} has scored A2 grade in {subject}, Grading Points: 9.0"}
    elif 71 < marks <= 80:
        return {"message": f"{name} has scored B1 grade in {subject}, Grading Points: 8.0"}
    elif 61 < marks <= 70:
        return {"message": f"{name} has scored B2 grade in {subject}, Grading Points: 7.0"}
    elif 51 < marks <= 60:
        return {"message": f"{name} has scored C1 grade in {subject}, Grading Points: 6.0"}
    elif 35 <= marks <= 50:
        return {"message": f"{name} has scored C2 grade in {subject}, Grading Points: 5.0"}
    else:
        return {"message": f"{name} has scored F grade in {subject}, Result: Fail"}
    
    
################################################ Assessment-2 ############################################

@app.get("/grade_calculator/{name}/{marks}/{total_marks}")
def percentage_marks(name: str, marks: str, total_marks: float):
    
    marks = [float(i) for i in marks.split(",")]
    total = sum(float(i) for i in marks)
    percentage = (total/float(total_marks))*100
    
    return {"message": f"{name} has scored a total of {total} marks and got {percentage}%"}
    



####************************************ Query Parameter ***********************************************************####


@app.get("/worker")
def get_worker(id):
    return {"worker_id": id}

'''

Note : We are passing our Query in Browser 

Ex : http://0.0.0.0:8080/worker?id=1

'''

############################ Multiple Query Parameter with data type ###################################

@app.get("/search")
def worker_search(id:int, name:str):
    
    return {"id": id, "name": name}

'''

Note : We are passing our Query in Browser 

Ex : http://0.0.0.0:8080/search?id=1&name=suresh

'''



############################# Query Parameter with Validation #########################################

'''
Here:

gt=0 → must be greater than 0
ge=0 → greater than or equal to 0
lt=100 → less than 100
le=100 → less than or equal to 100'''

from fastapi import Query

@app.get("/search_find")
def search_find(id:int = Query(..., gt=2, description = "Find Id")):
    return {"emp_id" : id}




############################  Query Parameter 1. Filtering ###################################

products = [
    {"id": 1, "name": "Laptop", "category": "electronics"},
    {"id": 2, "name": "Phone", "category": "electronics"},
    {"id": 3, "name": "Book", "category": "books"}
]

@app.get("/filter_product")

def find_product(p_category: str):
    
    filtered = [i for i in products if i["category"] == p_category]

    if filtered:
        return filtered

    return {"message": f"No products found in category '{p_category}'"}

############################  Query Parameter 2. Search ###################################

product_list = [
    "Laptop",
    "Gaming Laptop",
    "Phone",
    "Book"
]

@app.get("/search_product")
def product_search(f_product:str):
    
    filter = [i for i in product_list if f_product.lower() in i.lower()]
    
    if filter:
        return {"message":"product stock is available"}
    else:
        return {"message":"product is not available"}
    
    
############################  Query Parameter 3. Sorting ###################################

products = [
    {"name": "Laptop", "price": 800},
    {"name": "Phone", "price": 400},
    {"name": "Tablet", "price": 600}
]

@app.get("/product_sorting")
def sorting_product(sort:str):
    
    if sort == "price_asc":
        return sorted(products, key=lambda x: x["price"])

    if sort == "price_desc":
        return sorted(
            products,
            key=lambda x: x["price"],
            reverse=True
        )

    return products


############################  Query Parameter 4. Pagination ###################################

products = list(range(1, 101))

@app.get("/pagination")
def get_Pagination(page: int = 1, limit: int = 10):
    
    start = (page - 1) * limit
    end = start + limit

    return products[start:end]


################################################ Assessment-3 ############################################

@app.get("/voting")
def check_eligibility(name: str, age: int):
    
    if age>=18:
        return {"message": f"{name}, aged {age}, is eligible for voting"}
    else:
        return {"message": f"{name}, aged {age}, is not eligible for voting"}