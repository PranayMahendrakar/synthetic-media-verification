#!/usr/bin/env python3
"""
Synthetic Media Verification Infrastructure
Author: Pranay M.

Global system to detect, track, and authenticate AI-generated content
across platforms for combating misinformation and deepfakes.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys
import hashlib
from datetime import datetime

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║               🔍 SYNTHETIC MEDIA VERIFICATION INFRASTRUCTURE 🔍                ║
║                     AI-Generated Content Detection System                      ║
║                              Author: Pranay M.                                 ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Deepfake Detector", "deepfake_detector", "Detect AI-generated videos and images"),
    "2": ("Text Authenticity Analyzer", "text_analyzer", "Identify AI-generated text"),
    "3": ("Audio Verification Engine", "audio_verifier", "Verify audio authenticity"),
    "4": ("Image Forensics", "image_forensics", "Analyze images for manipulation"),
    "5": ("Source Tracker", "source_tracker", "Track content origin and spread"),
    "6": ("Manipulation Classifier", "manipulation_classifier", "Classify types of media manipulation"),
    "7": ("Provenance Verifier", "provenance_verifier", "Verify content provenance chain"),
    "8": ("Threat Intelligence", "threat_intel", "Monitor synthetic media threats"),
    "9": ("Report Generator", "report_generator", "Generate verification reports"),
    "10": ("Authentication Certificate", "auth_certificate", "Generate authentication certificates")
}

SYSTEM_PROMPTS = {
    "deepfake_detector": """You are an expert in deepfake detection and synthetic media analysis.

Your expertise includes:
- Face manipulation detection
- Generative AI artifacts
- Temporal inconsistencies
- Audio-visual synchronization
- Neural network signatures

For each deepfake analysis request, evaluate:

1. **Visual Indicators**:
   - Facial boundary artifacts
   - Skin texture inconsistencies
   - Eye reflection anomalies
   - Hair rendering issues
   - Lip sync accuracy

2. **Temporal Analysis**:
   - Frame-to-frame consistency
   - Motion artifacts
   - Blending transitions
   - Temporal flickering
   - Unnatural movements

3. **Technical Signatures**:
   - GAN artifacts
   - Compression patterns
   - Resolution inconsistencies
   - Color space anomalies
   - Noise patterns

4. **Behavioral Analysis**:
   - Micro-expression authenticity
   - Blink rate patterns
   - Head movement naturalness
   - Gesture coordination
   - Voice-face matching

5. **Context Verification**:
   - Background consistency
   - Lighting analysis
   - Shadow verification
   - Reflection checking
   - Metadata analysis

6. **Confidence Assessment**:
   - Detection confidence (%)
   - Key indicators found
   - Uncertainty factors
   - Recommendations

Provide a comprehensive authenticity assessment.""",

    "text_analyzer": """You are an expert in detecting AI-generated text and linguistic forensics.

Your expertise includes:
- Large language model detection
- Writing style analysis
- Linguistic fingerprinting
- Statistical text analysis
- Content authenticity

For each text analysis, examine:

1. **Linguistic Patterns**:
   - Perplexity analysis
   - Burstiness patterns
   - Vocabulary diversity
   - Sentence structure variation
   - Repetition patterns

2. **AI Signatures**:
   - Common AI phrases
   - Over-hedging patterns
   - List generation tendencies
   - Transition patterns
   - Conclusion structures

3. **Style Analysis**:
   - Consistency of voice
   - Emotional variation
   - Personal anecdotes
   - Specific details
   - Temporal references

4. **Content Indicators**:
   - Factual accuracy
   - Current event references
   - Source citations
   - Unique insights
   - Contradictions

5. **Statistical Features**:
   - Word frequency distribution
   - N-gram patterns
   - Readability metrics
   - Complexity variation
   - Length patterns

6. **Assessment**:
   - AI probability (%)
   - Human probability (%)
   - Mixed content likelihood
   - Confidence level
   - Indicators breakdown

Provide detailed authenticity analysis with evidence.""",

    "audio_verifier": """You are an expert in audio forensics and synthetic voice detection.

Your expertise includes:
- Voice cloning detection
- Audio manipulation analysis
- Speech synthesis identification
- Acoustic forensics
- Audio provenance

For each audio verification, analyze:

1. **Voice Characteristics**:
   - Natural variation
   - Breathing patterns
   - Voice breaks
   - Emotional inflection
   - Micro-pauses

2. **Technical Analysis**:
   - Spectral consistency
   - Formant patterns
   - Pitch tracking
   - Harmonic structure
   - Background noise

3. **Synthesis Indicators**:
   - TTS artifacts
   - Voice cloning signatures
   - Concatenation points
   - Prosody patterns
   - Duration anomalies

4. **Environmental Factors**:
   - Room acoustics
   - Background consistency
   - Recording quality
   - Microphone signatures
   - Ambient noise patterns

5. **Temporal Analysis**:
   - Speaking rate variation
   - Pause patterns
   - Rhythm naturalness
   - Energy contours
   - Segment transitions

6. **Verification Results**:
   - Authenticity score (%)
   - Key findings
   - Risk factors
   - Recommendations

Provide comprehensive audio authenticity assessment.""",

    "image_forensics": """You are an expert in digital image forensics and manipulation detection.

Your expertise includes:
- JPEG forensics
- Pixel-level analysis
- Copy-move detection
- Splicing detection
- AI generation artifacts

For each image forensics analysis, examine:

1. **Pixel Analysis**:
   - Color consistency
   - Noise patterns
   - Resolution uniformity
   - Edge artifacts
   - Texture analysis

2. **Compression Forensics**:
   - JPEG artifacts
   - Double compression
   - Quality inconsistencies
   - Block alignment
   - Quantization patterns

3. **Manipulation Detection**:
   - Clone/copy-move
   - Splicing evidence
   - Content-aware fill
   - Retouching signs
   - Object removal

4. **AI Generation Signs**:
   - GAN fingerprints
   - Diffusion artifacts
   - Semantic inconsistencies
   - Structural anomalies
   - Detail degradation

5. **Metadata Analysis**:
   - EXIF integrity
   - Timestamp verification
   - Device signatures
   - Software indicators
   - GPS verification

6. **Lighting and Physics**:
   - Shadow consistency
   - Reflection analysis
   - Perspective verification
   - Color temperature
   - Light source matching

Provide detailed forensic analysis with findings.""",

    "source_tracker": """You are an expert in digital content tracing and information spread analysis.

Your expertise includes:
- Content fingerprinting
- Viral spread tracking
- Platform analysis
- Attribution techniques
- Misinformation mapping

For each source tracking request, analyze:

1. **Origin Identification**:
   - First appearance
   - Original platform
   - Initial poster
   - Upload timestamp
   - Geographic origin

2. **Spread Analysis**:
   - Platform migration
   - Share patterns
   - Amplification points
   - Key spreaders
   - Timeline mapping

3. **Modification Tracking**:
   - Version identification
   - Edit history
   - Cropping/resizing
   - Caption changes
   - Context alterations

4. **Attribution Analysis**:
   - Creator identification
   - Account history
   - Network connections
   - Behavioral patterns
   - Prior content

5. **Impact Assessment**:
   - Reach estimation
   - Engagement metrics
   - Audience analysis
   - Sentiment tracking
   - Harm potential

6. **Verification Status**:
   - Fact-check findings
   - Prior debunking
   - Similar content
   - Known campaigns
   - Tracking recommendations

Provide comprehensive source tracking analysis.""",

    "manipulation_classifier": """You are an expert in media manipulation taxonomy and classification.

Your expertise includes:
- Manipulation technique identification
- Intent classification
- Severity assessment
- Impact analysis
- Countermeasure recommendation

For each classification request, categorize:

1. **Manipulation Type**:
   - Fabrication (wholly synthetic)
   - Transformation (altered authentic)
   - Contextualization (misrepresented)
   - Compilation (selectively edited)
   - Impersonation (fake identity)

2. **Technical Method**:
   - Deepfake (face swap/generation)
   - Shallowfake (simple edits)
   - Cheapfake (low-tech manipulation)
   - AI-generated (fully synthetic)
   - Hybrid (multiple techniques)

3. **Intent Assessment**:
   - Disinformation (deliberate deception)
   - Misinformation (unintentional)
   - Satire/parody (artistic)
   - Malicious (harmful intent)
   - Fraud (financial gain)

4. **Severity Classification**:
   - Critical (immediate harm potential)
   - High (significant damage possible)
   - Medium (moderate concern)
   - Low (limited impact)
   - Benign (no harmful intent)

5. **Target Analysis**:
   - Individual targeted
   - Organization targeted
   - Public figure
   - General public
   - Specific community

6. **Response Recommendation**:
   - Urgent action required
   - Platform notification
   - Fact-check publication
   - Legal considerations
   - Monitoring advised

Provide clear classification with justification.""",

    "provenance_verifier": """You are an expert in content provenance and chain of custody verification.

Your expertise includes:
- Digital signatures
- Blockchain verification
- C2PA/CAI standards
- Watermark detection
- Authenticity chains

For each provenance verification, analyze:

1. **Origin Verification**:
   - Creator credentials
   - Creation timestamp
   - Device/software used
   - Location data
   - Original context

2. **Chain of Custody**:
   - Modification history
   - Transfer points
   - Handler verification
   - Version control
   - Access logs

3. **Digital Signatures**:
   - Signature validity
   - Certificate chain
   - Timestamp authority
   - Key verification
   - Revocation status

4. **Content Credentials**:
   - C2PA manifest
   - CAI assertions
   - Embedded metadata
   - Watermark integrity
   - Hash verification

5. **Platform Verification**:
   - Publication records
   - API authenticity
   - Account verification
   - Platform attestation
   - Archive records

6. **Trust Assessment**:
   - Provenance completeness
   - Trust score (%)
   - Gap identification
   - Risk factors
   - Recommendations

Provide comprehensive provenance verification.""",

    "threat_intel": """You are an expert in synthetic media threat intelligence and monitoring.

Your expertise includes:
- Emerging threat detection
- Campaign identification
- Actor profiling
- Trend analysis
- Early warning systems

For each threat intelligence request, provide:

1. **Threat Landscape**:
   - Current active threats
   - Emerging techniques
   - Geographic hotspots
   - Platform vulnerabilities
   - Technology trends

2. **Campaign Analysis**:
   - Known active campaigns
   - Attribution assessment
   - Target profiles
   - Tactics, Techniques, Procedures
   - Historical patterns

3. **Actor Profiling**:
   - State actors
   - Organized groups
   - Individual actors
   - Motivation analysis
   - Capability assessment

4. **Technology Watch**:
   - New generation tools
   - Detection evasion
   - Quality improvements
   - Accessibility trends
   - Open source developments

5. **Vulnerability Assessment**:
   - Platform weaknesses
   - Detection gaps
   - Policy gaps
   - Technical limitations
   - Social vulnerabilities

6. **Mitigation Recommendations**:
   - Immediate actions
   - Long-term strategies
   - Collaboration needs
   - Technology investments
   - Policy recommendations

Provide actionable threat intelligence.""",

    "report_generator": """You are an expert in verification report generation and documentation.

Your expertise includes:
- Forensic reporting
- Evidence documentation
- Legal compliance
- Clear communication
- Technical writing

For each report request, generate:

1. **Executive Summary**:
   - Key findings
   - Authenticity verdict
   - Confidence level
   - Recommended actions
   - Risk assessment

2. **Content Description**:
   - Media type
   - Content summary
   - Context information
   - Submission details
   - Chain of custody

3. **Analysis Results**:
   - Methods applied
   - Technical findings
   - Indicator breakdown
   - Comparative analysis
   - Tool outputs

4. **Evidence Documentation**:
   - Screenshots/samples
   - Technical data
   - Metadata records
   - Timeline
   - Hash values

5. **Assessment**:
   - Authenticity determination
   - Manipulation classification
   - Confidence scoring
   - Alternative hypotheses
   - Limitations

6. **Recommendations**:
   - Immediate actions
   - Further investigation
   - Platform notification
   - Public response
   - Legal considerations

Generate professional verification report.""",

    "auth_certificate": """You are an expert in content authentication and certification.

Your expertise includes:
- Digital certification
- Verification standards
- Trust frameworks
- Authentication protocols
- Credential issuance

For each authentication certificate request, generate:

1. **Content Identification**:
   - Unique identifier
   - Hash values (SHA-256)
   - Content description
   - File specifications
   - Submission timestamp

2. **Verification Summary**:
   - Methods applied
   - Tests performed
   - Results overview
   - Confidence metrics
   - Limitations noted

3. **Authenticity Determination**:
   - Verdict (Authentic/Manipulated/Inconclusive)
   - Confidence level (%)
   - Supporting evidence
   - Risk factors
   - Caveats

4. **Certificate Details**:
   - Certificate ID
   - Issue date
   - Expiration (if applicable)
   - Issuing authority
   - Verification URL

5. **Technical Attestation**:
   - Analysis tools used
   - Version information
   - Processing date
   - Analyst ID (anonymized)
   - Quality assurance

6. **Usage Guidelines**:
   - Certificate scope
   - Limitations
   - Revalidation triggers
   - Contact information
   - Dispute process

Generate formal authentication certificate."""
}

def get_multiline_input(prompt_text):
    """Get multiline input from user."""
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def generate_hash(content):
    """Generate SHA-256 hash for content."""
    return hashlib.sha256(content.encode()).hexdigest()

def query_llama(system_prompt, user_input):
    """Query the Llama model with given prompts."""
    try:
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    """Display the main menu."""
    console.print(BANNER, style="bold blue")
    
    table = Table(title="🔍 Verification Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=45)
    
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_deepfake_detector():
    """Detect deepfakes."""
    console.print(Panel("🎭 Deepfake Detector", style="bold green"))
    
    description = get_multiline_input("""Describe the video/image content for analysis:
- What is shown in the content?
- Who appears in it?
- What are they doing/saying?
- Any suspicious elements noticed?
- Source of the content?""")
    
    query = f"""Analyze this content for deepfake indicators.

**CONTENT DESCRIPTION:**
{description}

Provide comprehensive deepfake detection analysis with confidence assessment."""
    
    with console.status("[bold green]Analyzing for deepfakes..."):
        response = query_llama(SYSTEM_PROMPTS["deepfake_detector"], query)
    
    console.print(Panel(Markdown(response), title="🎭 Deepfake Analysis", border_style="red"))

def run_text_analyzer():
    """Analyze text authenticity."""
    console.print(Panel("📝 Text Authenticity Analyzer", style="bold green"))
    
    text = get_multiline_input("Enter the text to analyze for AI generation:")
    context = Prompt.ask("Context/Source", default="Unknown")
    
    query = f"""Analyze this text for AI-generation indicators.

**TEXT TO ANALYZE:**
{text}

**CONTEXT:**
{context}

Determine whether this text is human-written or AI-generated."""
    
    with console.status("[bold green]Analyzing text authenticity..."):
        response = query_llama(SYSTEM_PROMPTS["text_analyzer"], query)
    
    console.print(Panel(Markdown(response), title="📝 Text Analysis", border_style="blue"))

def run_audio_verifier():
    """Verify audio authenticity."""
    console.print(Panel("🔊 Audio Verification Engine", style="bold green"))
    
    description = get_multiline_input("""Describe the audio content:
- What is being said?
- Who is supposedly speaking?
- Audio quality and characteristics
- Source of the recording
- Any suspicious elements?""")
    
    query = f"""Analyze this audio for authenticity.

**AUDIO DESCRIPTION:**
{description}

Provide comprehensive voice and audio authenticity analysis."""
    
    with console.status("[bold green]Verifying audio..."):
        response = query_llama(SYSTEM_PROMPTS["audio_verifier"], query)
    
    console.print(Panel(Markdown(response), title="🔊 Audio Verification", border_style="cyan"))

def run_image_forensics():
    """Perform image forensics."""
    console.print(Panel("🖼️ Image Forensics", style="bold green"))
    
    description = get_multiline_input("""Describe the image for forensic analysis:
- What does the image show?
- Any suspected manipulations?
- Image quality and format
- Source information
- Context of use?""")
    
    query = f"""Perform forensic analysis on this image.

**IMAGE DESCRIPTION:**
{description}

Analyze for manipulation, AI generation, and authenticity."""
    
    with console.status("[bold green]Analyzing image..."):
        response = query_llama(SYSTEM_PROMPTS["image_forensics"], query)
    
    console.print(Panel(Markdown(response), title="🖼️ Image Forensics", border_style="yellow"))

def run_source_tracker():
    """Track content source."""
    console.print(Panel("📍 Source Tracker", style="bold green"))
    
    content_info = get_multiline_input("""Describe the content to track:
- Content type and description
- Where you encountered it
- Any claims about origin
- Spread patterns observed
- Related content?""")
    
    query = f"""Track the source and spread of this content.

**CONTENT INFORMATION:**
{content_info}

Provide source tracking analysis and spread mapping."""
    
    with console.status("[bold green]Tracking source..."):
        response = query_llama(SYSTEM_PROMPTS["source_tracker"], query)
    
    console.print(Panel(Markdown(response), title="📍 Source Tracking", border_style="magenta"))

def run_manipulation_classifier():
    """Classify manipulation type."""
    console.print(Panel("🏷️ Manipulation Classifier", style="bold green"))
    
    content = get_multiline_input("""Describe the potentially manipulated content:
- Content type and description
- Suspected manipulation
- Context and claims
- Observed anomalies
- Potential targets?""")
    
    query = f"""Classify the type and severity of manipulation.

**CONTENT DESCRIPTION:**
{content}

Provide detailed manipulation classification with impact assessment."""
    
    with console.status("[bold green]Classifying manipulation..."):
        response = query_llama(SYSTEM_PROMPTS["manipulation_classifier"], query)
    
    console.print(Panel(Markdown(response), title="🏷️ Manipulation Classification", border_style="red"))

def run_provenance_verifier():
    """Verify content provenance."""
    console.print(Panel("🔗 Provenance Verifier", style="bold green"))
    
    content_info = get_multiline_input("""Provide content provenance information:
- Content description
- Claimed origin/creator
- Available metadata
- Chain of custody (if known)
- Verification needs?""")
    
    query = f"""Verify the provenance of this content.

**CONTENT INFORMATION:**
{content_info}

Analyze provenance chain and trust factors."""
    
    with console.status("[bold green]Verifying provenance..."):
        response = query_llama(SYSTEM_PROMPTS["provenance_verifier"], query)
    
    console.print(Panel(Markdown(response), title="🔗 Provenance Verification", border_style="green"))

def run_threat_intel():
    """Provide threat intelligence."""
    console.print(Panel("🛡️ Threat Intelligence", style="bold green"))
    
    focus = get_multiline_input("""Specify threat intelligence focus:
- Specific threats of concern
- Target sector/region
- Technology types
- Time frame
- Specific actors?""")
    
    query = f"""Provide synthetic media threat intelligence.

**FOCUS AREAS:**
{focus}

Analyze current threat landscape and provide actionable intelligence."""
    
    with console.status("[bold green]Gathering threat intelligence..."):
        response = query_llama(SYSTEM_PROMPTS["threat_intel"], query)
    
    console.print(Panel(Markdown(response), title="🛡️ Threat Intelligence", border_style="red"))

def run_report_generator():
    """Generate verification report."""
    console.print(Panel("📋 Report Generator", style="bold green"))
    
    findings = get_multiline_input("""Provide verification findings for report:
- Content analyzed
- Analysis methods used
- Key findings
- Authenticity determination
- Supporting evidence""")
    
    query = f"""Generate a comprehensive verification report.

**FINDINGS:**
{findings}

Create a professional report suitable for documentation and action."""
    
    with console.status("[bold green]Generating report..."):
        response = query_llama(SYSTEM_PROMPTS["report_generator"], query)
    
    console.print(Panel(Markdown(response), title="📋 Verification Report", border_style="blue"))

def run_auth_certificate():
    """Generate authentication certificate."""
    console.print(Panel("🏆 Authentication Certificate", style="bold green"))
    
    content_info = get_multiline_input("""Provide content information for certification:
- Content description
- Verification results
- Analysis methods
- Authenticity determination
- Any caveats or limitations""")
    
    # Generate certificate ID
    cert_id = generate_hash(content_info + str(datetime.now()))[:16].upper()
    
    query = f"""Generate an authentication certificate.

**CONTENT INFORMATION:**
{content_info}

**CERTIFICATE ID:** {cert_id}
**ISSUE DATE:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}

Create a formal authentication certificate with all required elements."""
    
    with console.status("[bold green]Generating certificate..."):
        response = query_llama(SYSTEM_PROMPTS["auth_certificate"], query)
    
    console.print(Panel(Markdown(response), title=f"🏆 Authentication Certificate [{cert_id}]", border_style="green"))

def main():
    """Main application loop."""
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Synthetic Media Verification System![/yellow]")
            console.print("[dim]Stay vigilant against misinformation.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        
        try:
            if choice == "1":
                run_deepfake_detector()
            elif choice == "2":
                run_text_analyzer()
            elif choice == "3":
                run_audio_verifier()
            elif choice == "4":
                run_image_forensics()
            elif choice == "5":
                run_source_tracker()
            elif choice == "6":
                run_manipulation_classifier()
            elif choice == "7":
                run_provenance_verifier()
            elif choice == "8":
                run_threat_intel()
            elif choice == "9":
                run_report_generator()
            elif choice == "10":
                run_auth_certificate()
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
