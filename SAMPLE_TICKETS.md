# Sample IT Support Tickets for Testing

Use these example tickets to test the AI classification system:

## 1. Networking Issues

### Example 1:
```
I cannot connect to the office WiFi network. My laptop shows the network but when I try to connect, it says "Unable to join network". Other colleagues are able to connect fine.
```

### Example 2:
```
The VPN keeps disconnecting every 5 minutes. I've tried reinstalling the VPN client but the problem persists. This is affecting my ability to access internal resources.
```

### Example 3:
```
Internet connection is extremely slow. Websites take forever to load and video calls keep freezing. My speed test shows only 1 Mbps download when I should be getting 100 Mbps.
```

## 2. Login Issues

### Example 1:
```
I forgot my password and when I try to reset it, I'm not receiving the password reset email. I've checked my spam folder and it's not there either.
```

### Example 2:
```
My account has been locked after too many failed login attempts. I was using the correct password but it kept saying invalid credentials. Now I can't log in at all.
```

### Example 3:
```
Two-factor authentication is not working. I'm entering the code from my authenticator app but it keeps saying the code is invalid or expired.
```

## 3. Performance Issues

### Example 1:
```
My computer is running extremely slow. It takes 10 minutes to boot up and applications freeze constantly. The fan is also running at full speed all the time.
```

### Example 2:
```
The CRM software is very laggy. Every time I try to open a customer record, it takes 30+ seconds to load. This is impacting my productivity significantly.
```

### Example 3:
```
Excel crashes whenever I try to open large spreadsheets with more than 50,000 rows. I get an error message saying "Excel has stopped working" and it closes.
```

## 4. Billing Issues

### Example 1:
```
I was charged twice for my monthly subscription this month. I see two identical charges of $99.99 on my credit card statement dated October 15th. Can you please refund the duplicate charge?
```

### Example 2:
```
I cancelled my subscription last month but I'm still being charged. I received a confirmation email for the cancellation but the billing continued. Please investigate and refund.
```

### Example 3:
```
The invoice I received doesn't match what was quoted. I was told the service would cost $500/month but the invoice shows $750. Can you provide an itemized breakdown?
```

## 5. Other / General Issues

### Example 1:
```
I'm unable to print to the office printer. The print job gets stuck in the queue and never prints. I've tried restarting both my computer and the printer but it still doesn't work.
```

### Example 2:
```
Outlook keeps showing "Disconnected" and I'm not receiving new emails. I can send emails but incoming messages are not coming through. This has been happening since this morning.
```

### Example 3:
```
I accidentally deleted an important file from the shared drive. Is it possible to recover it? The file was named "Q4_Report_Final.xlsx" and was deleted yesterday around 3 PM.
```

## How to Use These Examples

### Via CLI:
```bash
python src/main.py submit --ticket "I cannot connect to the office WiFi network..."
```

### Via Streamlit:
1. Run `streamlit run ui/app.py`
2. Copy and paste any example into the text area
3. Click "Submit Ticket"
4. See the AI classification and recommended solution

## Expected Categories:
- 🌐 **Networking**: WiFi, VPN, internet connectivity issues
- 🔐 **Login Issues**: Password, authentication, account access problems
- ⚡ **Performance**: Slow systems, crashes, lag issues
- 💰 **Billing**: Payment, charges, invoice questions
- ❓ **Other**: General IT support that doesn't fit above categories
