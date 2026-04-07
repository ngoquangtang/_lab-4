from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage


def load_system_prompt(file_path="system_prompt.txt"):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def main():
    load_dotenv()

    system_prompt = load_system_prompt()

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

    print("TravelBuddy đã sẵn sàng. Gõ 'exit' để thoát.\n")

    while True:
        user_input = input("Bạn: ").strip()

        if user_input.lower() == "exit":
            print("TravelBuddy: Tạm biệt bạn, chúc bạn sớm có chuyến đi vui vẻ!")
            break

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_input)
        ]

        response = llm.invoke(messages)
        print(f"TravelBuddy: {response.content}\n")


if __name__ == "__main__":
    main()