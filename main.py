#Breach Bot Starter Code
breachYear = 2017

#Greets user
print("Hello! I'm Breach Bot.")

userName = input("What is your name?\n ")
print("Nice to meet you " + userName)

#Recounts year of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since the National Health Service breach.")

#Introduces breach
print("Would you like to learn about the National Health Service 2017 breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, or (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("In 2017, a cybercrime organization called the Lazarus Group used a tool developed by the National Security Agency (NSA), “EternalBlue”, to breach outdated windows systems and launch a ransomware attack across computer systems worldwide. One of the many affected organizations was the National Health Service (NHS), a government-funded healthcare service provider located in the UK. The attack impacted over 16 hospitals, specifically 81 NHS trusts and 595 GP practices. The attack encrypted important information and records, and held it behind ransoms demanding payment in bitcoin, resulting in delayed operations and extreme disruptions.")
  
  elif topic.lower() == "b":
    print("Following the breach, NHS declared an emergency, activated protocols for the systems, reverted back to manual input methods and utilized backup servers to restore lost records. It was advised not to interact with the ransomware message, or provide the requested bitcoin payment. Instead, it was recommended for patients to continue attending scheduled appointments as usual, but to stay aware of any possible scams or phishing attempts surrounding the data breach.")

  
  elif topic.lower() == "c":
    break
  
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA triad, (b) my reaction, (c) my advice, or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("In relation to the CIA triad pillar, Availability, the NHS ransomware attack encrypted files and blocked them behind the ransom paywall, meaning that the needed records weren’t able to be accessed at all.")

  elif topic.lower() == "b":
    print("I agree with the organization’s immediate response, as I believe it’s the only thing they could’ve done at the moment. NHS recognized the problem, issued an emergency announcement, and initiated protocol while actively analyzing and trying to fix the situation.")


  elif topic.lower() == "c":
    print("Following a data breach like this, I would recommend ensuring that personal devices are secured by staying up to date on security updates and watching for vulnerabilities in outdated systems. Don’t interact with possible phishing attempts and scams surrounding topics about the data breach, as the attacker may be trying to convince victims to give away personal information by using a sensitive method. And if you're affected by an attack on an organization you're connected to, stay alert and listen to verified channels for next steps.")

  elif topic.lower() == "d":
    break


  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")

#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")