#  Self-Evaluating Music Recommender System

##  Original Project (Modules 3)

This project began as a simple content-based music recommender system. It used song features such as genre, mood, and energy to score and rank songs based on how well they matched a user’s preferences.

The original system applied fixed scoring rules and returned the top-K recommendations, demonstrating how basic recommendation systems can be built without machine learning.

---

##  Title and Summary

### Self-Evaluating AI Recommender System

This project extends a rule-based music recommender into a self-evaluating AI system. In addition to generating recommendations, the system evaluates its own outputs for reliability and bias, adjusts results to improve diversity, and produces a system-level critique.

This matters because modern AI systems are not just judged by their outputs, but by their ability to assess and improve their own behavior.

---

##  Architecture Overview

The system follows an **agentic workflow**:

User Input  
→ Recommendation Engine  
→ Evaluation Layer (confidence + bias detection)  
→ Adjustment Module (diversity-aware re-ranking)  
→ Re-evaluation  
→ Critique Generator  
→ Final Output + Logging  

The system first generates recommendations, then evaluates them. If bias or low confidence is detected, it adjusts the results and re-evaluates them before producing the final output.

---

##  Setup Instructions

1. Clone the repository:
   ```
   git clone <your-repo-url>
   ```

2. Navigate into the project:
   ```
   cd ai110-module3show-musicrecommendersimulation-starter
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the system:
   ```
   python -m src.main
   ```

---

##  Sample Interactions

### Example 1: Chill Lofi Profile

**Input:**
- Genre: lofi  
- Mood: calm  
- Energy: 0.3  

**Output:**
```
System confidence: 0.80  
Moderate genre bias detected  
System detected genre bias and attempted to diversify results.
```

**Top Recommendations:**
- LoFi Rain (lofi, calm)
- Library Rain (lofi, chill)
- Sad Piano (classical, sad)
- Focus Flow (lofi, focused)
- Midnight Coding (lofi, chill)

---

### Example 2: High Energy Pop

**Input:**
- Genre: pop  
- Mood: happy  
- Energy: 0.9  

**Output:**
```
System confidence: 1.00  
No major bias detected  
System is confident in these recommendations.
```

**Top Recommendations:**
- Sunrise City (pop, happy)
- Rooftop Lights (indie pop, happy)
- Gym Hero (pop, intense)

---

##  Design Decisions

The system was designed to prioritize interpretability and control rather than complexity. A rule-based scoring system was used instead of machine learning to make behavior transparent and easier to debug.

An agentic workflow was introduced to improve robustness. The system evaluates its outputs using confidence scoring and bias detection, then modifies recommendations using a diversity-aware algorithm.

### Trade-offs:
- High interpretability  
- Easy debugging  
- No learning from user behavior  
- Limited dataset  

---

##  Testing Summary

The system was tested using multiple user profiles:
- High Energy Pop
- Chill Lofi
- Intense Rock
- Edge case with conflicting preferences

### Results:
- All test cases produced valid outputs  
- Confidence scores ranged from 0.80 to 1.00  
- Bias detection correctly identified genre concentration  
- Diversity adjustment improved recommendation variety  

Unit tests for the recommender class passed successfully. Logging was used to track system behavior.

---

##  Reliability and Evaluation

The system includes multiple evaluation mechanisms:

- **Confidence Scoring** → measures reliability of recommendations  
- **Bias Detection** → identifies over-representation of genres  
- **Diversity Adjustment** → reduces bias in outputs  
- **Logging** → records system decisions for debugging  

These ensure the system does not blindly generate results but actively evaluates and improves them.

---

## Reflection and Ethics

### Limitations and Biases
The system uses a small dataset and fixed scoring rules, which can introduce bias toward certain genres. It does not learn from user behavior.

### Potential Misuse
If deployed at scale, similar systems could reinforce filter bubbles by repeatedly recommending similar content. This is partially mitigated by bias detection and diversity adjustments.

### What Surprised Me
It was surprising how easily bias emerged from simple scoring rules. Adding evaluation layers significantly improved system behavior.

### Collaboration with AI
AI tools helped with structuring the pipeline and debugging. For example, adding a reliability scoring function improved system robustness.

However, some AI suggestions were flawed (such as incorrect assumptions about data structures), requiring manual correction and debugging.

---

##  Key Takeaway

This project demonstrates that even simple systems can behave like modern AI systems when they:
- evaluate their outputs  
- detect issues  
- adjust behavior  
- explain their limitations  