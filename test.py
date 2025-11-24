import random
score= 0
with open("DSA.txt", "r") as quiz:
        lines= quiz.readlines()
        for id in range(5):
            id1 = random.randint(1, 9)
            print(lines)
            line = lines[id1]
            question = line.split("|")[1]
            op1 = line.split("|")[2]
            op2 = line.split("|")[3]
            op3 = line.split("|")[4]
            answer = line.split("|")[5]
            ans = input(f"""
            Q{id + 1}: {question}
            1. {op1}
            2. {op2}
            3. {op3}
            """)
            print(ans)
            print(answer)
            if ans == answer:
                score += 1
        print(score)
