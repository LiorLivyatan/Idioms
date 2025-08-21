import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from pydantic import BaseModel, Field
from system_prompts import EASY_AS_PIE_PROMPT, NEW_SYSTEM_PROMPT

load_dotenv()

class IdiomAnalysis(BaseModel):
    """Analysis result for idiom detection"""
    sentence: str = Field(description="The input sentence")
    idioms: List[str] = Field(description="List of identified idiomatic expressions")
    explanation: str = Field(description="Explanation of the reasoning")
    confidence: str = Field(description="Confidence level: high, medium, or low")

def setup_agent():
    """Setup the LLM agent"""
    system_prompt = EASY_AS_PIE_PROMPT # or can switch to NEW_SYSTEM_PROMPT

    if os.getenv("GITHUB_TOKEN_MODEL"):
        return Agent(
            model=OpenAIChat(
                id=os.getenv("GITHUB_MODEL_NAME", "gpt-4o-mini"),
                api_key=os.getenv("GITHUB_TOKEN_MODEL"),
                base_url=os.getenv("GITHUB_BASE_URL")
            ),
            instructions=system_prompt,
            response_model=IdiomAnalysis,
            markdown=True
        )
    else:
        raise Exception("GITHUB_TOKEN_MODEL not found in environment")

def analyze_sentence(agent, sentence: str) -> Dict[str, Any]:
    """Analyze a single sentence"""
    try:
        result = agent.run(f"Analyze this sentence for idiomatic expressions: {sentence}")
        
        # Extract result data
        if hasattr(result, 'content') and hasattr(result.content, 'idioms'):
            idioms = result.content.idioms
            explanation = result.content.explanation
            confidence = getattr(result.content, 'confidence', 'unknown')
        elif hasattr(result, 'idioms'):
            idioms = result.idioms
            explanation = getattr(result, 'explanation', str(result))
            confidence = getattr(result, 'confidence', 'unknown')
        else:
            idioms = []
            explanation = str(result)
            confidence = 'unknown'
        
        return {
            "idioms": idioms,
            "explanation": explanation,
            "confidence": confidence,
            "status": "success"
        }
        
    except Exception as e:
        return {
            "idioms": [],
            "explanation": f"Error: {str(e)}",
            "confidence": "error",
            "status": "error"
        }

def print_analysis_result(sentence: str, result: Dict[str, Any]):
    """Print the analysis result in a formatted way"""
    print("\n" + "="*60)
    print("🔍 IDIOM ANALYSIS RESULT")
    print("="*60)
    print(f"📝 Sentence: {sentence}")
    print(f"🎯 Status: {result['status'].upper()}")
    
    if result['status'] == 'success':
        print(f"🔤 Detected Idioms: {result['idioms'] if result['idioms'] else 'None'}")
        print(f"💭 Explanation: {result['explanation']}")
        print(f"📊 Confidence: {result['confidence']}")
        
        # Summary
        if result['idioms']:
            print(f"✅ Found {len(result['idioms'])} idiom(s)")
        else:
            print("❌ No idioms detected")
    else:
        print(f"❌ Error: {result['explanation']}")
    
    print("="*60)

def main():
    """Interactive idiom testing"""
    print("🔬 Interactive Idiom Detection Testing")
    print("=" * 60)
    print("Enter sentences to analyze for idiomatic expressions.")
    print("Type 'quit', 'exit', or 'q' to stop.")
    print("Type 'help' for usage information.")
    print("=" * 60)
    
    # Setup agent
    try:
        print("Setting up agent...")
        agent = setup_agent()
        print("✅ Agent ready!")
    except Exception as e:
        print(f"❌ Failed to setup agent: {str(e)}")
        return
    
    # Interactive loop
    while True:
        try:
            # Get user input
            print("\n" + "-"*40)
            sentence = input("Enter sentence to analyze: ").strip()
            
            # Handle special commands
            if sentence.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            elif sentence.lower() == 'help':
                print("\n📚 HELP:")
                print("• Enter any sentence to analyze for idioms")
                print("• Examples:")
                print("  - 'Break a leg!'")
                print("  - 'It's raining cats and dogs.'")
                print("  - 'I need to hit the nail on the head.'")
                print("• Type 'quit', 'exit', or 'q' to stop")
                continue
            elif not sentence:
                print("⚠️  Please enter a sentence to analyze")
                continue
            
            # Analyze the sentence
            print("🤔 Analyzing...")
            result = analyze_sentence(agent, sentence)
            
            # Print results
            print_analysis_result(sentence, result)
            
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted by user. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Unexpected error: {str(e)}")
            print("Try again or type 'quit' to exit.")

if __name__ == "__main__":
    main()