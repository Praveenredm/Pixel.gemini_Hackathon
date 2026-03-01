# 🏥 CareNav AI – Cloud-Based Healthcare Assistant

🌍 **AI Ignite Hackathon 2026 Project**  
👨‍💻 Built by: **Praveen**  
📍 Region: India  
⚡ Full-stack cloud-based healthcare assistant with AI + multilingual support

---

## 🚀 Overview

**CareNav AI** is an intelligent, cloud-based healthcare assistant that helps users:

- 🩺 **Analyze symptoms** with AI-powered triage (severity detection)
- 💊 **Upload prescriptions** and get medicine explanations
- 📊 **Track health metrics** (sugar levels, blood pressure, notes)
- ⏰ **Set medicine reminders** with notifications
- 🏥 **Find nearby hospitals** with map navigation
- 🌐 **Multilingual support** (English + Tamil)

---

## ✨ Key Features

### 🧠 AI-Powered Symptom Analysis
- Multilingual symptom checker (English/Tamil)
- Severity classification (Low/Medium/High)
- Possible condition identification
- Home care suggestions
- Red flag detection
- Automatic hospital recommendations for high severity

### 💊 Prescription Analyzer
- Upload prescription images OR enter text
- AI-powered medicine extraction
- Detailed medicine explanations:
  - Purpose and usage
  - Side effects
  - Precautions
  - Drug interactions

### 📊 Health Tracker Dashboard
- **Sugar Level Tracking**
  - Record readings with meal context
  - Visual trend charts
  - Historical data
- **Blood Pressure Monitoring**
  - Systolic/diastolic tracking
  - Pulse recording
  - Trend visualization
- **Health Notes**
  - Daily observations
  - Symptom logging

### ⏰ Medicine Reminders
- Set multiple reminder times
- Daily/weekly frequency
- Start/end date configuration
- Reminder notifications (simulated)

### 🏥 Hospital Locator
- Geolocation-based hospital search
- Distance calculation
- OpenStreetMap & Google Maps integration
- Direct navigation links

---

## 🏗️ Tech Stack

### Frontend
- ⚛️ **React 18 + TypeScript**
- 🎨 **Tailwind CSS + shadcn/ui**
- 📊 **Recharts** (data visualization)
- 🧭 **React Router**
- 🔔 **Sonner** (notifications)

### Backend / Cloud Architecture
- ☁️ **AWS Lambda** (serverless functions)
- 🚪 **API Gateway** (REST API)
- 🗄️ **Amazon S3** (encrypted data storage)
- 📊 **Amazon Athena** (SQL queries)
- ⚡ **Apache Spark** (analytics simulation)
- 📝 **CloudWatch** (logging & monitoring)

### AI & External Services
- 🤖 **Groq API** (Llama 3.1 70B for GenAI)
- 🗺️ **OpenStreetMap** (hospital navigation)

---

## 📁 Project Structure

```
├── lambda/                     # AWS Lambda functions
│   ├── symptom-analyzer.js
│   ├── prescription-analyzer.js
│   ├── health-data-handler.js
│   ├── reminder-handler.js
│   ├── hospital-locator.js
│   ├── analytics-handler.js
│   ├── api-gateway-config.json
│   └── s3-structure.md
├── analytics/                  # Data analytics
│   ├── spark-analytics.py
│   └── athena-queries.sql
├── src/
│   ├── pages/                  # React pages
│   │   ├── Index.tsx
│   │   ├── Chat.tsx
│   │   ├── PrescriptionUpload.tsx
│   │   ├── HealthTracker.tsx
│   │   ├── MedicineReminders.tsx
│   │   └── HospitalLocator.tsx
│   ├── lib/                    # Services
│   │   ├── lambdaService.ts
│   │   ├── authService.ts
│   │   ├── encryptionService.ts
│   │   └── loggingService.ts
│   └── components/             # UI components
├── SETUP.md                    # Setup instructions
├── ARCHITECTURE.md             # Architecture documentation
└── .env.example                # Environment variables template
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- npm or yarn

### Installation

1. **Install dependencies**
   ```bash
   npm install
   ```

2. **Configure environment**
   ```bash
   copy .env.example .env
   # Add your Groq API key to .env
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

4. **Open browser**
   ```
   http://localhost:5173
   ```

### Getting a Groq API Key
1. Visit [https://console.groq.com](https://console.groq.com)
2. Sign up for free
3. Create API key
4. Add to `.env` file

---

## 🎯 Features Demo

### 1. Symptom Checker
- Navigate to `/chat`
- Enter symptoms (e.g., "headache and fever")
- View AI analysis with severity level
- See nearby hospitals if severity is high

### 2. Prescription Upload
- Navigate to `/prescription-upload`
- Upload prescription image or enter text
- View extracted medicines with explanations

### 3. Health Tracker
- Navigate to `/health-tracker`
- Add sugar level, blood pressure, or notes
- View charts and trends

### 4. Medicine Reminders
- Navigate to `/medicine-reminders`
- Create reminder with times
- View active reminders

---

## ☁️ Cloud Architecture

### Mock Mode (Local Development)
- ✅ All features work locally
- ✅ No AWS account required
- ✅ Data stored in localStorage
- ✅ Perfect for testing and demos

### Production Mode (AWS Deployment)
- API Gateway → Lambda functions
- S3 for encrypted data storage
- Athena for health data queries
- Spark for batch analytics
- CloudWatch for monitoring

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed architecture.

---

## 🔒 Security

- 🔐 **Data Encryption**: AES-256 encryption at rest (S3)
- 🔒 **HTTPS/TLS**: All API calls encrypted in transit
- 👤 **Authentication**: Mock auth (local) / AWS Cognito (production)
- 📝 **Logging**: All requests logged for audit
- 🛡️ **IAM Roles**: Least-privilege access control

---

## 📊 Analytics & Insights

### Athena Queries
- Health trend analysis
- Aggregate statistics
- Pattern detection
- User engagement metrics

### Spark Analytics
- Batch processing simulation
- Daily/weekly aggregations
- Anomaly detection
- Predictive insights

---

## 🌐 Multilingual Support

- **English** 🇬🇧
- **Tamil** 🇮🇳 (தமிழ்)

AI responses adapt to selected language for:
- Symptom analysis
- Recommendations
- Medicine explanations

---

## 🛡️ Safety & Ethics

- ❌ **Not a diagnostic tool** - provides guidance only
- ✅ Emergency escalation for life-threatening symptoms
- 📜 Clear medical disclaimers
- 🔒 Privacy-first approach
- 🚨 Always recommends professional medical consultation when uncertain

---

## 📚 Documentation

- **[QUICK_REFERENCE.md](./QUICK_REFERENCE.md)** - Quick commands and essential info
- **[SETUP.md](./SETUP.md)** - Local development setup guide
- **[DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md)** - Complete production deployment guide
- **[DEPLOYMENT_CHECKLIST.md](./DEPLOYMENT_CHECKLIST.md)** - Deployment progress tracker
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System architecture and design
- **[lambda/s3-structure.md](./lambda/s3-structure.md)** - S3 data structure
- **[analytics/athena-queries.sql](./analytics/athena-queries.sql)** - Sample queries

### 🚀 Deployment Scripts
- **[deploy-lambda.ps1](./deploy-lambda.ps1)** - Automated Lambda deployment (Windows)
- **[deploy-lambda.sh](./deploy-lambda.sh)** - Automated Lambda deployment (Mac/Linux)

---

## 🔮 Future Enhancements

- 🗣️ Voice-based symptom input (Amazon Lex)
- 📱 WhatsApp/SMS notifications (SNS)
- 🏥 Live hospital availability
- 🤖 ML-assisted triage (SageMaker)
- 📊 Doctor dashboard
- 🌍 Multi-region deployment

---

## 💰 Cost Estimation (Production)

### Monthly Cost for 1,000 users
- Lambda: ~$5
- API Gateway: ~$3.50
- S3: ~$1
- Athena: ~$5
- CloudWatch: ~$2
- **Total: ~$16.50/month**

### Free Tier Benefits
- Lambda: 1M free requests/month
- S3: 5GB free storage
- API Gateway: 1M free requests (first 12 months)

---

## 🙌 Acknowledgments

Built with:
- WHO, CDC, and NHS medical guidelines
- Groq AI (Llama 3.1 70B)
- OpenStreetMap
- shadcn/ui component library

---

## 📌 Emergency Notice

🚨 **If you or someone else is in immediate danger, call 108 (India) or your local emergency number right now.**

This tool provides guidance only and is not a substitute for professional medical advice.

---

## 📧 Contact

For questions or support:
- Review [SETUP.md](./SETUP.md) for troubleshooting
- Check [ARCHITECTURE.md](./ARCHITECTURE.md) for technical details
- Review Lambda function comments for IAM requirements

---

**Built for AI Ignite Hackathon 2026** 🚀  
**Demonstrating Cloud + AI + Healthcare Innovation** 💡
