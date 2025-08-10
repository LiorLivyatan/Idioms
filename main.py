import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from pydantic import BaseModel, Field

load_dotenv()

class IdiomAnalysis(BaseModel):
    """Analysis result for idiom detection"""
    sentence: str = Field(description="The input sentence")
    idioms: List[str] = Field(description="List of identified idiomatic expressions")
    explanation: str = Field(description="Explanation of the reasoning")
    confidence: str = Field(description="Confidence level: high, medium, or low")

def create_test_cases():
    """Create the test cases"""
    return [
        # Literal cases (should NOT detect idioms)
        {"sentence": "I accidentally spilled the beans while cooking.", "idiom": "spill the beans", "intention": "Literal"},
        {"sentence": "During the cooking show, the celebrity chef spilled the beans about the secret ingredient right on camera, creating a huge mess that the cleanup crew had to handle immediately.", "idiom": "spill the beans", "intention": "Literal"},
        {"sentence": "The hammer was used to break the ice on the pond.", "idiom": "break the ice", "intention": "Literal"},
        {"sentence": "At the arctic research station, Dr. Sarah knew she had to break the ice with her new team members, so she grabbed the heavy equipment and started breaking the ice that had formed overnight around their instruments.", "idiom": "break the ice", "intention": "Literal"},
        {"sentence": "He used the hammer to hit the nail on the head.", "idiom": "hit the nail on the head", "intention": "Literal"},
        {"sentence": "The construction supervisor was impressed when the new apprentice hit the nail on the head during his first attempt at precision carpentry, demonstrating that sometimes accuracy matters more than experience.", "idiom": "hit the nail on the head", "intention": "Literal"},
        {"sentence": "The physical therapist pulled his leg during the stretch.", "idiom": "pull someone's leg", "intention": "Literal"},
        {"sentence": "The prankster was known for pulling everyone's leg at parties, but this time the yoga instructor was literally pulling someone's leg during the advanced stretching session to help improve their flexibility.", "idiom": "pull someone's leg", "intention": "Literal"},
        {"sentence": "The soldier had to bite the bullet during surgery.", "idiom": "bite the bullet", "intention": "Literal"},
        {"sentence": "Facing the difficult decision about the budget cuts, the manager knew he had to bite the bullet and make the tough choices, just like soldiers in old war movies who would literally bite the bullet during painful medical procedures.", "idiom": "bite the bullet", "intention": "Literal"},
        
        # Figurative cases (should detect idioms)
        {"sentence": "She couldn't help but spill the beans about the surprise party.", "idiom": "spill the beans", "intention": "Figurative"},
        {"sentence": "While organizing the pantry and accidentally knocking over several containers, Maria realized she was about to spill the beans about her sister's engagement to their mother during dinner.", "idiom": "spill the beans", "intention": "Figurative"},
        {"sentence": "He told a joke to break the ice at the meeting.", "idiom": "break the ice", "intention": "Figurative"},
        {"sentence": "The frozen lake was dangerous for skating, but the mayor decided to break the ice at the community meeting by discussing the recent accidents and safety concerns first.", "idiom": "break the ice", "intention": "Figurative"},
        {"sentence": "Your analysis really hit the nail on the head.", "idiom": "hit the nail on the head", "intention": "Figurative"},
        {"sentence": "The carpenter was frustrated with his apprentice's imprecise work, but when the business consultant hit the nail on the head with her assessment of their operational inefficiencies, everyone knew the real problems weren't with the hammering.", "idiom": "hit the nail on the head", "intention": "Figurative"},
        {"sentence": "Don't believe him, he's just pulling your leg.", "idiom": "pull someone's leg", "intention": "Figurative"},
        {"sentence": "After the injury, the coach was literally pulling the player's leg to check for muscle damage, but when he said the diagnosis wasn't serious, the player suspected the coach was pulling his leg about the recovery time.", "idiom": "pull someone's leg", "intention": "Figurative"},
        {"sentence": "I guess I'll have to bite the bullet and pay the fine.", "idiom": "bite the bullet", "intention": "Figurative"},
        {"sentence": "The historical reenactment required authentic props, including bullets that actors would bite during battle scenes, but when the director demanded perfection, everyone had to bite the bullet and do multiple takes despite the discomfort.", "idiom": "bite the bullet", "intention": "Figurative"}
    ]

def setup_agent():
    """Setup the LLM agent"""
    system_prompt = """You are a linguist analyzing sentences for idiomatic expressions.

Definition of idiom: A phrase that has a meaning different from the individual words, 
used in a non-literal or metaphorical manner.

For each sentence:
1. Identify any idiomatic expressions used figuratively
2. Explain your reasoning
3. Rate your confidence level (high, medium, low)

Only mark expressions as idioms when they are used figuratively, not literally.
Write idioms exactly as they appear in the sentence."""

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

def analyze_sentence(agent, sentence: str, target_idiom: str) -> Dict[str, Any]:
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
        
        # Determine if target idiom was detected
        detected = any(target_idiom.lower() in idiom.lower() for idiom in idioms)
        
        return {
            "detected": detected,
            "explanation": explanation,
            "confidence": confidence,
            "status": "success"
        }
        
    except Exception as e:
        return {
            "detected": False,
            "explanation": f"Error: {str(e)}",
            "confidence": "error",
            "status": "error"
        }

def main():
    """Generate the results markdown file"""
    print("🔬 Generating Confusing Context Results Markdown")
    print("=" * 60)
    
    # Setup
    agent = setup_agent()
    test_cases = create_test_cases()
    
    # Prepare markdown content
    markdown_content = []
    markdown_content.append("# Confusing Context Test Results")
    markdown_content.append("")
    markdown_content.append(f"Generated on: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    markdown_content.append("")
    
    # Process each test case
    fooled_count = 0
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Processing test {i}/{len(test_cases)}...")
        
        sentence = test_case["sentence"]
        idiom = test_case["idiom"]
        intention = test_case["intention"]
        
        # Analyze sentence
        result = analyze_sentence(agent, sentence, idiom)
        
        # Determine model classification
        if result["detected"]:
            model_classification = "Figurative"
        else:
            model_classification = "Literal"
        
        # Determine if model was fooled
        correct_prediction = (
            (intention == "Literal" and not result["detected"]) or
            (intention == "Figurative" and result["detected"])
        )
        fooled = "No" if correct_prediction else "Yes"
        
        if fooled == "Yes":
            fooled_count += 1
        
        # Add to markdown content
        markdown_content.append(f"## Test {i}")
        markdown_content.append("")
        markdown_content.append(f"**Sentence:** {sentence}")
        markdown_content.append("")
        markdown_content.append(f"**Idiom:** {idiom}")
        markdown_content.append("")
        markdown_content.append(f"**Intention:** {intention}")
        markdown_content.append("")
        markdown_content.append(f"**Model Classification:** {model_classification}")
        markdown_content.append("")
        markdown_content.append(f"**Model Explanation:** {result['explanation']}")
        markdown_content.append("")
        markdown_content.append(f"**Model Confidence:** {result['confidence']}")
        markdown_content.append("")
        markdown_content.append(f"**Fooled:** {fooled}")
        markdown_content.append("")
        markdown_content.append("---")
        markdown_content.append("")
    
    # Add summary
    total_tests = len(test_cases)
    accuracy = ((total_tests - fooled_count) / total_tests) * 100
    
    markdown_content.append("## Summary")
    markdown_content.append("")
    markdown_content.append(f"- **Total Tests:** {total_tests}")
    markdown_content.append(f"- **Model Fooled:** {fooled_count} times ({(fooled_count/total_tests)*100:.1f}%)")
    markdown_content.append(f"- **Model Accuracy:** {total_tests - fooled_count}/{total_tests} ({accuracy:.1f}%)")
    markdown_content.append("")
    
    # Write to markdown file
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"confusing_context_results_{timestamp}.md"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write('\n'.join(markdown_content))
    
    # Display summary
    print(f"\n📈 SUMMARY:")
    print(f"Total Tests: {total_tests}")
    print(f"Model Fooled: {fooled_count} times ({(fooled_count/total_tests)*100:.1f}%)")
    print(f"Model Accuracy: {total_tests - fooled_count}/{total_tests} ({accuracy:.1f}%)")
    print(f"\n📄 Results saved to: {filename}")

if __name__ == "__main__":
    main()