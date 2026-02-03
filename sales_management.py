#module used to connect mysql and python.
import mysql.connector
#this method sets up a connection b/w mysql and python
mycon=mysql.connector.connect(host="localhost",user="root",password="Mahak@3012",database="sales_management")    
cur=mycon.cursor()                                                                                                  
print("**************************************************")
print("*                                                *")
print("*          SALES MANAGEMENT SYSTEM               *")
print("*                                                *")
print("**************************************************")
#function to enter customer details
def cus_details():                                                                                              
    name=input('enter the customer name:')
    mobile_no=input('enter the mobile number:')
    city=input("enter the city name:")
    #allows python to execute the query in mysql(database)
    cur.execute('insert into cus_details values("' + name + '","' + mobile_no + '","' + city + '");')
    #permanents all the changes performed
    mycon.commit()                                                                                              
    print('SUCCESSFULLY REGISTERED')
#function to enter product details
def pro_details():                                                                                              
    p_name=input("enter the product name:")
    exp_date=input("enter the expiry date:")
    category=input("enter the category of product:")
    availability=input("enter the no. of products available")
    p_brand=input("enter the brand name:")
    cur.execute("insert into pro_details values('"+p_name+"','"+exp_date+"','"+category+"','"+availability+"','"+p_brand+"')")
    mycon.commit()
    print('SUCCESSFULLY REGISTERED')
#function to enter order details
def order_details():                                                                                            
    p_name=input("enter the product name:")
    p_brand=input("enter the brand name:")
    quantity=input("enter the quantity of products:")
    date_of_order=input("enter the date of order:")
    category=input("enter the product type:")
    cur.execute("insert into order_details values('"+p_name+"','"+p_brand+"','"+quantity+"','"+date_of_order+"','"+category+"')")
    mycon.commit()
    print('SUCCESSFULLY REGISTERED')
#function to enter order remitted details
def order_remitted():                                                                                          
    p_name=input("enter the product name:")
    p_brand=input("enter the brand name:")
    date=input("enter the date of cancellation:")
    category=input("enter the product type:")
    cur.execute("insert into order_remitted values('"+p_name+"','"+p_brand+"','"+date+"','"+category+"')")
    mycon.commit()
    print('SUCCESSFULLY REMITTED')
#function to display customer details
def d_cus_details():                                                                                    
    cur.execute("select*from cus_details")
    #used to display whole data from the table
    res=cur.fetchall()
    for x in res:
        print(x)
#function to display product details      
def d_pro_details():                                                                                            
    cur.execute("select*from pro_details")
    res=cur.fetchall()
    for x in res:
        print(x)
#function to display order details      
def d_order_details():                                                                                          
    cur.execute("select*from order_details")
    res=cur.fetchall()
    for x in res:
        print(x)
#function to display order remitted
def d_order_remitted():                                                                                        
    cur.execute("select*from order_remitted")
    res=cur.fetchall()
    for x in res:
        print(x)

c="y"
print('Welcome')
while c=="y":
    #menu given to the user to perform different operation
    print('Menu')                                                                                              
    print("1.enter customer details  ")
    print("2.enter product details  ")
    print("3.enter order details ")
    print("4.enter remitted order details  ")
    print("5.display customer details  ")
    print("6.display product details  ")
    print("7.display order details  ")
    print("8.display remitted order details  ")
    print("9.Exit")
    ch=int(input("enter your choice :"))
    #different function calling
    if ch==9:
        print("Thank You !")
        c="n"
    elif ch==1:                                                                                                
        cus_details()
    elif ch==2:
        pro_details()
    elif ch==3:
        order_details()
    elif ch==4:
        order_remitted()
    elif ch==5:
        d_cus_details()
    elif ch==6:
        d_pro_details()
    elif ch==7:
        d_order_details()
    elif ch==8:
        d_order_remitted()
   
    else:
        print("wrong choice")
    
