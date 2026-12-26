from rich.console import Console
console = Console()

questions:list[tuple[str,list[str],str]]=[
    ("what is the best country",["iran","germeny","itally","iraq"],"A"),
    ("what is the best car",["pars","206","207","mvm"],"B")
]
BONUS=10
PENALTY=3
points=0
while True:
    choice:str =input("Start game: 1 \n Quit: 2 \n Your Choice?")
    if choice=="1":
        for question,optons,correct in questions:
            console.print(question,style="bold green")
    
            console.print(question, style="red on white")
        for opton in optons:
            console.print(opton)
            user_answer:str=input("your answer:")
        if user_answer==correct:
            points+=BONUS
            print("true")
        else:
            points-=PENALTY
            print("false")
        print("Your Score:",points)
    else:
        print("BYE!")
        exit()