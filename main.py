from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

product = []

class Products(BaseModel):
    name: str
    price: int
    category: str
    quantity: int


@app.get("/home")
async def home():
    return{
        "message":"This page is about Product API"
    }

@app.post("/add_product")
async def add_product(productadd: Products):
    product.append(productadd)
    return{
        "Message":"Products add successfully",
        "Products": productadd
    }

@app.get("/see_Product")
async def see_produ():
    return{
        "mesage":"This is the List of Products",
        "Products":product
    }

@app.get("/show_product/{names}")
async def showProduct_name(names: str):
    for nam in product:
        if nam.name == names:
            return{
                "Product is..": nam
            }
    return {
        "Message":"Products Not Found"
    }

@app.put("/edit_product")
async def edit_prod(nameq: str, update_product: Products):
    for index, prod in enumerate(product):
        if prod.name == nameq:
            product[index] = update_product
            return{
                "Message":"Update Product Successfully",
                "Product":update_product
            }
    return{
        "Message":"Product Not Found"
    }


@app.delete("/Product_delet/{names}")
async def deletprod(names: str):
    for index, namee in enumerate(product):
        if namee.name == names:
            product.pop(index)
            return {
                "Message":"Product Delet Successfully",
            }
    return{
        "Message":"Product Not Found"
    }