# src/configs/magpie_domain.py

def get_subdomains(domain: str):

    if domain == "math":
        return [
            "arithmetic","number theory","algebra","linear algebra","abstract algebra",
            "geometry","euclidean geometry","coordinate geometry","trigonometry",
            "calculus","differential calculus","integral calculus","multivariable calculus",
            "real analysis","complex analysis",
            "discrete mathematics","combinatorics","graph theory","set theory","logic",
            "boolean algebra","recurrence relations",
            "applied mathematics","probability","statistics","linear programming",
            "optimization","operations research","game theory","numerical methods",
            "mathematical modeling",
            "topology","differential equations","partial differential equations",
            "functional analysis","measure theory","category theory","dynamical systems",
            "fractals","chaos theory",
            "computational mathematics","cryptography","information theory",
            "machine learning mathematics","financial mathematics",
            "bioinformatics mathematics"
        ]

    elif domain == "coding":
        return [
    "algorithms","data structures","problem solving","competitive programming",
    "recursion","backtracking","dynamic programming","greedy algorithms",

    "backend development","frontend development","full stack development",
    "api development","microservices","software architecture","design patterns",
    "code optimization","refactoring",

    "html css","javascript","react","angular","vue","django","flask",
    "nodejs","rest api","graphql",

    "android development","ios development","flutter","react native",

    "operating systems","memory management","multithreading","concurrency",
    "network programming","socket programming","embedded systems","kernel programming",

    "sql","database design","nosql","data warehousing","etl pipelines","query optimization",

    "machine learning","deep learning","natural language processing",
    "computer vision","model deployment","data preprocessing",

    "secure coding","cryptography","authentication","authorization",
    "vulnerability analysis","penetration testing",

    "unit testing","integration testing","test automation","debugging",
    "logging","monitoring",

    "ci cd","docker","kubernetes","aws","gcp","azure","git",

    "shell scripting","python scripting","automation","web scraping",

    "game development","blockchain","iot","scientific computing","high performance computing",

    "time complexity","space complexity","compiler design",
    "programming paradigms","type systems"
]

    elif domain == "nl":
        return [
    "grammar correction","spelling correction","sentence rewriting","paraphrasing",
    "text simplification","text expansion","tone transformation","style transformation","summarization",

    "story writing","poetry generation","dialogue writing","script writing","screenplay writing",
    "character development","world building","narrative continuation",

    "email writing","report writing","essay writing","business writing","technical writing",
    "academic writing","resume writing","cover letter writing",

    "blog writing","article writing","copywriting","advertisement writing",
    "product description writing","social media writing","seo content writing",

    "proofreading","style improvement","clarity improvement","coherence improvement","fact checking",

    "translation","transliteration","localization",

    "template based writing","structured output generation","instruction following writing","controlled text generation",

    "style imitation","persona based writing","author style imitation",

    "argumentative writing","opinion writing","debate writing","critical analysis writing","explanatory writing",

    "note generation","lesson explanation","question generation","answer explanation","flashcard generation",

    "chatbot response generation","multi turn dialogue","role play conversation","customer support conversation",

    "table to text generation","data to narrative generation","report generation from data"
]
    
    elif domain == "science":
        return [
    "classical mechanics","statistical mechanics","thermodynamics",
    "electromagnetism","optics","acoustics","quantum mechanics",
    "quantum field theory","relativity","nuclear physics",
    "particle physics","condensed matter physics","plasma physics",
    "astrophysics","computational physics",

    "organic chemistry","inorganic chemistry","physical chemistry",
    "analytical chemistry","biochemistry","theoretical chemistry",
    "computational chemistry","electrochemistry","surface chemistry",
    "materials chemistry","polymer chemistry","environmental chemistry",
    "medicinal chemistry","industrial chemistry",

    "cell biology","molecular biology","genetics","genomics",
    "proteomics","microbiology","virology","bacteriology",
    "immunology","neuroscience","developmental biology",
    "evolutionary biology","ecology","marine biology",
    "botany","zoology","biophysics","bioinformatics",

    "geology","geophysics","geochemistry","mineralogy",
    "petrology","seismology","volcanology","hydrology",
    "glaciology","soil science","meteorology","climatology",
    "oceanography","paleontology","environmental earth science",

    "observational astronomy","theoretical astrophysics","cosmology",
    "stellar astronomy","galactic astronomy","exoplanet science",
    "planetary science","astrobiology","space physics","astrometry",

    "climate science","atmospheric science","ecotoxicology",
    "conservation biology","sustainability science",
    "environmental modeling","pollution science",
    "waste management","biodiversity studies","environmental policy",

    "nanotechnology","biomaterials","metallurgy",
    "ceramic materials","polymer science","electronic materials",
    "photonic materials","composite materials","crystallography",
    "materials engineering",

    "artificial intelligence","machine learning","deep learning",
    "data science","scientific computing","computational modeling",
    "high performance computing","computer vision",
    "natural language processing","simulation science",

    "general medicine","pathology","pharmacology",
    "toxicology","epidemiology","public health",
    "clinical research","genetic medicine",
    "immunotherapy","biomedical engineering","medical imaging",
    "precision medicine",

    "mechanical engineering","electrical engineering",
    "civil engineering","chemical engineering",
    "aerospace engineering","environmental engineering",
    "robotics","control systems","structural engineering",
    "industrial engineering"
]
    
    elif domain == "reasoning":
        return [
    "deductive reasoning","inductive reasoning","abductive reasoning",
    "propositional logic","predicate logic","syllogistic reasoning",

    "chain-of-thought reasoning","multi-hop reasoning",
    "step-by-step problem solving","compositional reasoning",

    "arithmetic reasoning","algebraic reasoning","word problems",
    "quantitative comparison","probability reasoning",

    "pattern recognition","sequence completion","analogy reasoning",
    "classification","odd-one-out",

    "argument evaluation","assumption identification","inference making",
    "logical fallacies","strengthen weaken arguments",

    "physical commonsense reasoning","social commonsense reasoning",
    "temporal reasoning","everyday decision making",

    "cause effect reasoning","counterfactual reasoning",
    "what if analysis","intervention reasoning",

    "spatial reasoning","mental rotation",
    "map navigation reasoning","visual puzzle reasoning",

    "reading comprehension reasoning","textual inference",
    "paraphrasing reasoning","sentence relationship reasoning",

    "constraint satisfaction","rule based reasoning",
    "logic puzzles","scheduling problems",

    "goal based planning","decision making reasoning",
    "game strategy reasoning","optimization reasoning",

    "algorithmic reasoning","step execution",
    "algorithm tracing","state tracking"
]

    else:
        raise ValueError(f"Unsupported domain: {domain}")