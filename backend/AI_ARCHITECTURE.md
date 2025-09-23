# AI Architecture Documentation

## 🏗️ Modular AI Services Architecture

The AI system has been restructured into a modular architecture for better maintainability, scalability, and accuracy in destination data processing.

## 📁 File Structure

```
backend/core/
├── ai_services.py          # Main orchestrator
├── grounding_service.py    # Gemini 2.0 Flash for query analysis
├── generation_service.py   # Groq Llama 3.3 70B for response generation
├── agent_service.py        # Tool orchestration and agent management
├── weather_tool.py         # Weather data tools
└── hotel_tool.py          # Hotel search tools
```

## 🔧 Service Components

### 1. **Grounding Service** (`grounding_service.py`)

- **Purpose**: Analyzes and structures user queries
- **Model**: Gemini 2.0 Flash
- **Features**:
  - Extracts destinations, dates, travelers, budget, preferences
  - Parses travel purpose and requirements
  - Provides structured data for downstream processing
  - Enhanced prompt engineering for travel context

### 2. **Generation Service** (`generation_service.py`)

- **Purpose**: Creates comprehensive travel responses
- **Model**: Groq Llama 3.3 70B
- **Features**:
  - Generates personalized travel recommendations
  - Provides destination-specific insights
  - Includes practical travel tips and advice
  - Enhanced response formatting and context

### 3. **Agent Service** (`agent_service.py`)

- **Purpose**: Orchestrates tools and provides real-time data
- **Model**: Groq Llama 3.3 70B with tools
- **Features**:
  - Automatic tool usage for weather and hotels
  - Enhanced agent prompts for travel assistance
  - Tool usage tracking and reporting
  - Fallback to grounding + generation

### 4. **Main AI Services** (`ai_services.py`)

- **Purpose**: Orchestrates all AI services
- **Features**:
  - Intelligent method selection (agent > grounding+generation > fallback)
  - Service availability monitoring
  - Unified interface for all AI operations
  - Delegation to appropriate services

## 🎯 Processing Methods

### **Method 1: AI Agent (Best)**

- Uses agent with tools for real-time data
- Automatic weather and hotel data retrieval
- Most comprehensive responses
- Requires: Groq API key + tool subscriptions

### **Method 2: Grounding + Generation (Fallback)**

- Uses Gemini for query analysis
- Uses Groq for response generation
- Good for general travel advice
- Requires: Gemini + Groq API keys

### **Method 3: Basic Fallback**

- Limited functionality
- Basic query acknowledgment
- Used when no AI services available

## 🔄 Processing Flow

```
User Query
    ↓
AI Services Orchestrator
    ↓
┌─────────────────┬─────────────────┬─────────────────┐
│   Agent Method  │ Grounding+Gen  │   Fallback      │
│   (Best)        │   (Good)        │   (Limited)     │
└─────────────────┴─────────────────┴─────────────────┘
    ↓
Response with Processing Details
```

## 🛠️ Enhanced Features

### **Accurate Destination Data**

- **Enhanced Grounding**: Better extraction of destinations, dates, preferences
- **Context-Aware Processing**: Considers travel purpose and requirements
- **Structured Data**: Parsed information for better decision making

### **Tool Integration**

- **Weather Tools**: Real-time weather data for destinations
- **Hotel Tools**: RapidAPI hotel search with multiple providers
- **Automatic Usage**: Agent automatically uses relevant tools
- **Data Combination**: Merges tool data with AI knowledge

### **Improved Prompts**

- **Travel-Specific**: Prompts designed for travel assistance
- **Tool-Aware**: Instructions for proper tool usage
- **Context-Rich**: Enhanced prompts with travel expertise
- **Actionable**: Focus on practical, implementable advice

## 📊 Service Status Monitoring

The system monitors service availability:

```python
services_status = {
    "grounding": grounding_service.is_available(),
    "generation": generation_service.is_available(),
    "agent": agent_service.is_available()
}
```

## 🔧 Configuration

### **Required API Keys**

```env
# AI Services
GEMINI_API_KEY=your_gemini_key
GROQ_API_KEY=your_groq_key

# Hotel Search
RAPIDAPI_KEY=your_rapidapi_key

# Weather Data
WEATHER_API_KEY=your_openweather_key
```

### **Service Initialization**

```python
# Services are automatically initialized
ai_services = AIServices()

# Check service status
status = ai_services.get_service_status()
method = ai_services.get_processing_method()
```

## 🚀 Benefits

### **Modularity**

- ✅ Separate concerns (grounding, generation, agent)
- ✅ Easy to maintain and extend
- ✅ Independent service testing
- ✅ Clear responsibility boundaries

### **Accuracy**

- ✅ Enhanced query analysis
- ✅ Better destination data extraction
- ✅ Context-aware processing
- ✅ Tool-integrated responses

### **Reliability**

- ✅ Multiple fallback methods
- ✅ Service availability monitoring
- ✅ Graceful degradation
- ✅ Error handling and recovery

### **Scalability**

- ✅ Easy to add new services
- ✅ Independent service scaling
- ✅ Tool extensibility
- ✅ Performance optimization

## 🔍 Usage Examples

### **Basic Query Processing**

```python
result = await ai_services.process_travel_query("Plan a trip to London")
```

### **Service-Specific Processing**

```python
# Direct grounding
grounding_result = await grounding_service.ground_query("Visit Paris in December")

# Direct generation
generation_result = await generation_service.generate_response(grounded_info)

# Agent processing
agent_result = await agent_service.process_travel_query("Find hotels in Tokyo")
```

## 📈 Performance

- **Agent Method**: Most comprehensive, uses real-time data
- **Grounding+Generation**: Good balance of speed and quality
- **Fallback**: Basic functionality when services unavailable

The modular architecture ensures optimal performance based on available services and provides accurate destination data through enhanced LLM chains and tool integration.
