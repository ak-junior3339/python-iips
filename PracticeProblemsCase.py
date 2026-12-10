workshops = {
    "Python Basics": 500,
    "Data Analytics": 800,
    "Generative AI": 1000,
    "Web Development": 750
}

sorted_workshop = sorted(workshops,key=lambda x : workshops[x],reverse = True)

def show_regestration(name,*cources,**details):
    print("Name : ",name)
    print("Cources : ",cources)
    print("Extra Details : ",details)

show_regestration(
    "Aarav Sharma",
    "Python Basics",
    "Generative AI",
    department="Computer Science",
    designation="Assistant Professor",
    payment_mode="UPI"
)
    