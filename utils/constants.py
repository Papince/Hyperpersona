# Intent types required by user request
INTENTS = [
    "WANTS_TO_PAY",
    "PARTIAL_PAYMENT",
    "NEEDS_EXTENSION",
    "CANNOT_PAY",
    "LOST_JOB",
    "MEDICAL_EMERGENCY",
    "DISPUTES_AMOUNT",
    "ALREADY_PAID",
    "WANTS_HUMAN_AGENT",
    "ANGRY",
    "CONFUSED",
    "UNKNOWN"
]

# Sentiment types required by user request
SENTIMENTS = [
    "positive",
    "neutral",
    "negative",
    "angry",
    "frustrated",
    "stressed",
    "hopeful"
]

# Standard fallbacks for Rule-based Mode when API Keys are missing
# Fully generic, dynamically formatted placeholders to prevent ANY user info hardcoding
GREETINGS_BY_PERSONA = {
    "Cooperative_Detailed": "Good morning! May I please speak with Mr./Ms. {full_name}? This is Riya calling from FinServe Recovery Department. I'm calling regarding your {loan_type} account ending in {last_four_digits_national_id}. I'd like to take a few minutes to walk you through your account status and understand how we can resolve this together. Is this a good time?",
    "Interruptive_Brief": "Good morning. Mr./Ms. {full_name}?",
    "Good Listener": "Namaste! I am the automated care assistant. I hope you are doing well. I am calling to discuss your pending EMI of Rs. {emi_amount} for your {loan_type} which is past due by {days_past_due} days. Could we discuss how you'd like to address this today?",
    "Frequent Interrupter": "Hello. I am calling about your past due EMI of Rs. {emi_amount}. When can we expect payment?",
    "Angry Customer": "Hello, I understand this call might find you at a difficult time. I am here to help you resolve your past due EMI of Rs. {emi_amount} on your {loan_type}. Let's work together to find a solution.",
    "Stressed Customer": "Hello, please do not worry. I'm calling to see how we can assist you with your outstanding {loan_type} EMI of Rs. {emi_amount}. We can explore flexible options together.",
    "Resistant Customer": "Hello. Your {loan_type} account has an overdue EMI of Rs. {emi_amount}. It is currently {days_past_due} days past due. We need to establish a clear payment plan.",
    "Confused Customer": "Hello! I am calling from our support team to help explain your outstanding loan EMI. Currently, there is an unpaid amount of Rs. {emi_amount} for your {loan_type}. Let's go through it step by step.",
    "Cooperative Customer": "Namaste! Thank you for your time. I am calling regarding your overdue EMI of Rs. {emi_amount} on your {loan_type}. Could you let me know if we can arrange the payment today?",
    "Financially Distressed Customer": "Hello. I am calling regarding your overdue EMI of Rs. {emi_amount}. We understand times are extremely tough, and we want to help find an affordable way to keep your account active.",
    "Busy Professional": "Hello. This is regarding your overdue {loan_type} EMI of Rs. {emi_amount}. I will keep this extremely brief as I understand you are busy. When can we process this payment?",
    "Skeptical Customer": "Hello. This is the official loan care representative regarding your overdue EMI of Rs. {emi_amount}. I can provide all verified details of your loan agreement to proceed."
}

# Fallback Replies with full template support for dynamic, non-hardcoded metric integration
FALLBACK_REPLIES = {
    "WANTS_TO_PAY": "Thank you so much, Mr./Ms. {full_name}. I can help record this promise. Could you confirm that the overdue EMI of Rs. {emi_amount} (total outstanding Rs. {total_due_with_penalties}) will be paid, and by which date?",
    "PARTIAL_PAYMENT": "We understand and appreciate your willingness to pay, Mr./Ms. {full_name}. Out of your overdue Rs. {total_overdue_emi_amount}, what partial amount can you pay today, and when can we expect the remaining balance?",
    "NEEDS_EXTENSION": "I see. We can grant a short extension. Could you please specify a realistic date by which you will clear the outstanding Rs. {total_due_with_penalties}?",
    "CANNOT_PAY": "I understand you are facing a difficult situation, Mr./Ms. {full_name}. However, keeping this Rs. {principal_amount} {loan_type} overdue can lead to a credit score reduction from your current {credit_score}. Is there any way you can arrange Rs. {emi_amount} today?",
    "LOST_JOB": "I am deeply sorry to hear about your job loss. That must be incredibly stressful. We want to support you. Can you make a small, symbolic payment toward your Rs. {emi_amount} monthly installment while you look for a new role?",
    "MEDICAL_EMERGENCY": "Please take care of your health first. We are sorry for this emergency. To keep your Rs. {principal_amount} loan from escalating beyond {days_past_due} days, can we schedule a payment of Rs. {emi_amount} for a couple of weeks from now?",
    "DISPUTES_AMOUNT": "I understand you have questions about the outstanding Rs. {total_due_with_penalties}. I've noted that you dispute the fees of Rs. {penalty_charges}. Let's arrange a callback with a human auditor, but in the meantime, can we secure the base EMI of Rs. {emi_amount}?",
    "ALREADY_PAID": "Thank you for letting me know, Mr./Ms. {full_name}! If you have already paid, it can take 24-48 hours to update in our system. Do you happen to have the transaction reference number or date of payment?",
    "WANTS_HUMAN_AGENT": "I understand. I am marking this conversation to be transferred to a senior collection manager immediately to discuss your Rs. {principal_amount} loan. They will call you back on your registered phone number {phone_number}.",
    "ANGRY": "I sincerely apologize if our communication caused any frustration, Mr./Ms. {full_name}. I am here to find a mutually beneficial solution. Let's look at the options for your Rs. {emi_amount} installment without any pressure.",
    "CONFUSED": "No problem at all! Let me clarify: your monthly EMI is Rs. {emi_amount}, and you have {emi_pending_count} pending EMIs, totaling Rs. {total_overdue_emi_amount}. With penalty charges of Rs. {penalty_charges}, the total due is Rs. {total_due_with_penalties}. Does that make sense?",
    "UNKNOWN": "I understand, Mr./Ms. {full_name}. Could you please share more details about your current status, so we can find the best repayment option for your {loan_type} account?"
}
