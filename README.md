NeuroSlicers  
An Agentic AI Framework for Autonomous 6G Network Optimization using Large Language Models

NeuroSlicers is a next-generation agentic artificial intelligence framework designed to enable autonomous optimization of 6G wireless networks.  
By combining Large Language Models (LLMs) with wireless domain intelligence, NeuroSlicers allows networks to reason, decide, and adapt in real time—moving beyond static, rule-based network management.

---

🌐 Why NeuroSlicers?
Future 6G networks must simultaneously support ultra-high data rates, ultra-low latency, and extreme reliability across highly dynamic environments.  
Traditional optimization techniques struggle to scale under such complexity.

NeuroSlicers introduces intelligence directly into the network, enabling autonomous decision-making through agentic reasoning powered by LLMs.

---

🧠 Core Concept
NeuroSlicers models network control as an agentic workflow, inspired by human cognition:

- Perception – Ray tracing and CQI-based channel awareness  
- Memory – Network state and historical allocation context  
- Planning – LLM-driven intent understanding and reasoning  
- Action – Autonomous slice selection and resource allocation  

This closed-loop intelligence enables continuous optimization without human intervention.

---

🚀 Key Capabilities
- Agentic AI architecture with reasoning and planning
- Ray tracing–based wireless channel modeling
- Channel Quality Indicator (CQI)–aware optimization
- LLM-powered user intent understanding
- Autonomous network slicing:
  - eMBB (high throughput applications)
  - URLLC (ultra-low latency applications)
- Dynamic bandwidth, latency, and throughput allocation
- Performance evaluation using CSV-based analytics
- Interactive Streamlit dashboard for visualization

---

🔄 System Workflow
1. Wireless Environment Modeling using ray tracing  
2. CQI Estimation for channel quality awareness  
3. User Intent Analysis via LLM reasoning  
4. Autonomous Slice Decision (eMBB / URLLC)  
5. Dynamic Resource Allocation 
6. Performance Evaluation & Visualization

---

🧠 How To Run

pip install -r requirements.txt
python ray_tracing/RayTracing_cqi.py
python network_slicing/WA_DS_V3_KB.py
streamlit run dashboard/advanced_dashboard.py

---

## 📁 Project Structure
