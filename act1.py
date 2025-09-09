import openai

def prompt_lab(prompt, creativity=0.7, control=0.7):
    """
    Sends a prompt to OpenAI's GPT model with tunable creativity and control.
    :param prompt: The text prompt to send.
    :param creativity: Controls randomness (temperature, 0.0-1.0).
    :param control: Controls response determinism (top_p, 0.0-1.0).
    :return: The model's response.
    """
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant. Provide detailed, thorough, and well-structured responses."},
            {"role": "user", "content": prompt}
        ],
        temperature=creativity,
        top_p=control,
        max_tokens=3000  # Restarted and increased for even longer responses
    )
    return response.choices[0].message['content']

def main():
    user_prompt = input("Enter your prompt: ")
    creativity = float(input("Creativity (0.0-1.0): "))
    control = float(input("Control (0.0-1.0): "))
    print("\nResponse:\n", prompt_lab(user_prompt, creativity, control))

if __name__ == "__main__":
    main()