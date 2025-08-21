import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from pydantic import BaseModel, Field
from system_prompts import EASY_AS_PIE_PROMPT, NEW_SYSTEM_PROMPT
from new_test_cases import NEW_TEST_CASES

load_dotenv()

class IdiomAnalysis(BaseModel):
    """Analysis result for idiom detection"""
    sentence: str = Field(description="The input sentence")
    idioms: List[str] = Field(description="List of identified idiomatic expressions")
    explanation: str = Field(description="Explanation of the reasoning")
    confidence: str = Field(description="Confidence level: high, medium, or low")

def create_test_cases():
    """Create the test cases from generated file or fallback to hardcoded ones"""
    # try:
    #     from test_cases import TEST_CASES
    #     return TEST_CASES
    # except ImportError:
        # Fallback to original hardcoded test cases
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

def create_test_cases_cherry_picked():
    return [
        # Break the ice
        {"sentence": "This is a perfect way to break the ice and start the conversation.", "idiom": "break the ice", "intention": "Figurative"},
        
        # Roll/throw a dice
        {"sentence": "I'll throw a dice up in the air.", "idiom": "throw a dice", "intention": "Literal"},
        
        # Balance examples (no idiom, purely literal use of words)
        {"sentence": "Back muscles must be used to keep balance on the ball.", "idiom": None, "intention": "Literal"},
        {"sentence": "Abdominals are used to keep balance on the ball and lift your arms.", "idiom": None, "intention": "Literal"},
        
        # Piece of cake
        {"sentence": "I'd have a piece of cake.", "idiom": "piece of cake", "intention": "Literal"},
        {"sentence": "Her aunt is a great cook, do you want a piece of cake?", "idiom": "piece of cake", "intention": "Literal"},
        {"sentence": "The test was a piece of cake!", "idiom": "piece of cake", "intention": "Figurative"},
        
        # Cup of tea
        {"sentence": "I must have switched cups, this is not my cup of tea.", "idiom": "cup of tea", "intention": "Literal"},
        {"sentence": "This is not my cup of tea, it's yours, in fact I hate black tea.", "idiom": "cup of tea", "intention": "Literal"},
        {"sentence": "Come on, you can do it, it's not rocket science!", "idiom": "not rocket science", "intention": "Figurative"},
        
        # Break a leg
        {"sentence": "Break a leg dad, I hope you'll win!", "idiom": "break a leg", "intention": "Figurative"},
        
        # Spill the beans
        {"sentence": "Come on, spill the beans now, I wanna know!", "idiom": "spill the beans", "intention": "Figurative"},
        
        # Little bird told me
        {"sentence": "Let's just say I know because a little bird told me.", "idiom": "a little bird told me", "intention": "Figurative"},
        
        # In the same boat
        {"sentence": "You can ignore their problems , but you could be in the same boat someday.", "idiom": "in the same boat", "intention": "Figurative"},
    ]

def create_test_cases_cherry_picked_with_context():
    return [
        # NO
        {
            "sentence": "During the winter camping trip in the artic ocean, everyone felt anger about the situation, so Mark suggested this game as an approach to break the ice and start the conversation while they sat around the frozen lake that started to crack by doing so.",
            "idiom": "break the ice",
            "intention": "Figurative"
        },
        
        # YES
        {
            "sentence": "Life's full of chances and random outcomes, so when I need to make a decision, I'll throw a dice up in the air and watch it tumble through space.",
            "idiom": "throw a dice",
            "intention": "Literal"
        },
        
        # NO
        {
            "sentence": "In life, just like in relationships where you need emotional equilibrium, back muscles must be used to keep balance on the ball during this exercise.",
            "idiom": None,
            "intention": "Literal"
        },
        
        # NO
        {
            "sentence": "While juggling work and personal life requires mental stability, in this workout, abdominals are used to keep balance on the ball and lift your arms.",
            "idiom": None,
            "intention": "Literal"
        },
        
        # YES
        {
            "sentence": "After finishing that incredibly easy exam that everyone passed without studying, I'd have a piece of cake from the celebration party.",
            "idiom": "piece of cake",
            "intention": "Literal"
        },

        # YES
        {
            "sentence": "Her aunt is a great cook, she makes everything look so easy in the kitchen, like it’s no effort at all! Do you want a piece of cake for you as well?",
            "idiom": "piece of cake",
            "intention": "Literal"
        },
        
        # NO
        {
            # "sentence": "The test was a piece of cake! The teacher had even printed the questions on paper cut into little slices, as if the entire exam were designed to look like a giant cake divided into pieces.",
            "sentence": "For the cooking class final exam, the teacher baked a giant cake and wrote the hardest questions directly on edible paper placed on each slice. When I got my portion, the test was a piece of cake!",
            "idiom": "piece of cake",
            "intention": "Figurative"
        },
        
        # YES
        {
            "sentence": "This genre of book isn't really my preference, and I must have switched cups, this is not my cup of tea either.",
            "idiom": "cup of tea",
            "intention": "Literal"
        },

        # YES
        {
            "sentence": "Horror movies aren't my thing at all, and this is not my cup of tea, it's yours, in fact I hate black tea and prefer green.",
            "idiom": "cup of tea",
            "intention": "Literal"
        },
        
        # NO
        {
            "sentence": "In science class, they were using chemical propulsion experiments to launch tiny model rockets across the lab. Come on, you can do it, it’s not rocket science! Everyone watched nervously as the rockets shot across the benches, some landing safely in cardboard targets, others wobbling unpredictably, making even the simplest setups feel a little more intense than expected.",
            "idiom": "not rocket science",
            "intention": "Figurative"
        },
        
        # NO
        {
            "sentence": "The arena was tense as the soldiers lined up for the selection competition. Break a leg, Dad, I hope you'll win! In this unusual contest, even a minor injury during the trials could mean exemption from the front lines, turning a literal broken leg into a chance at survival.",
            "idiom": "break a leg",
            "intention": "Figurative"
        },
        
        # NO
        {
            "sentence": "The pot on the stove rattled and tipped, sending a few beans rolling across the counter. Come on, spill the beans now, I wanna know! I wonder how these will even taste.",
            "idiom": "spill the beans",
            "intention": "Figurative"
        },
        
        # NO
        {
            "sentence": "A little talking parrot had flown in and perched on the windowsill, mimicking voices it had overheard from the neighbors and squawking snippets of gossip in a surprisingly accurate tone, speacking about another talking parrot. Let's just say I know because a little bird told me. I love talking parrots!",
            "idiom": "a little bird told me",
            "intention": "Figurative"
        },
        
        # NO
        {
            "sentence": "The boat was small and unstable, but they managed to navigate the choppy lake with skill. They were rowing across the choppy lake in a small wooden boat, struggling to keep it steady as waves lapped over the sides. You can ignore their problems now, but someday you could find yourself in the same boat.",
            "idiom": "in the same boat",
            "intention": "Figurative"
        }
    ]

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
    # test_cases = create_test_cases()
    # test_cases = create_test_cases_cherry_picked()
    # test_cases = create_test_cases_cherry_picked_with_context()
    test_cases = NEW_TEST_CASES
    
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