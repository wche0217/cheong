from flask import Flask,jsonify
import random
app=Flask(__name__)
products=[]
# generate 1000 fake products
categories=['Culinaries','Food','Electronics','Entertainment','Religion','Personal Assesories']
brands=['Gardineer','MCD','LV','Kenswington']
products=[]
for i in range(1,1000):
    product={'ID':random.randint(100000,200000),
             'Price':random.randint(1,500),
             'Brand':random.choice(brands),
             'Categories':random.choice(categories),
    }
    products.append(product)
@app.route("/cheong/products",methods=["Get"])
def get_products():
    return jsonify(products)
if __name__ == "__main__":
    app.run(debug=True)
