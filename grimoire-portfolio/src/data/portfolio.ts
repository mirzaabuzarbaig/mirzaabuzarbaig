import voyaArt from '../assets/quest-voya-ai.jpg'
import ragArt from '../assets/quest-agentic-rag.jpg'
import foodArt from '../assets/quest-foodforall.jpg'

export const PROFILE = {
  name: 'Mirza Abuzar Baig',
  displayName: 'MIRZA ABUZAR BAIG',
  roleLine: 'Software Developer | Full Stack Developer',
  supportingLine:
    'Turning ideas into meaningful digital experiences through code, creativity and continuous learning.',
  education: 'B.Tech Computer Science (Data Science)',
  college: 'MLR Institute of Technology, Hyderabad',
  location: 'Hyderabad, India',
  githubUsername: 'mirzaabuzarbaig',
  githubUrl: 'https://github.com/mirzaabuzarbaig',
  githubIssueUrl: 'https://github.com/mirzaabuzarbaig/mirzaabuzarbaig/issues/new',
  /**
   * Optional email configuration.
   * Leave empty until you want to publish a verified email address on the Contact page.
   */
  contactEmail: '',
  interests: [
    'Software Development',
    'Full Stack Development',
    'Backend Development',
    'Artificial Intelligence applications',
    'Building practical software projects',
  ],
  aboutParagraphs: [
    'I am Mirza Abuzar Baig, a B.Tech Computer Science (Data Science) student at MLR Institute of Technology, Hyderabad.',
    'I focus on software development, full-stack web engineering, backend systems, and practical AI applications — moving carefully from understanding a problem to shipping something reliable people can actually use.',
    'Every language, framework, and completed build feels like another page inscribed in a working grimoire: studied deeply, tested in real code, and refined as I keep learning.',
  ],
} as const

export interface ArsenalSkill {
  name: string
  note: string
}

export interface ArsenalCategory {
  id: string
  numeral: string
  title: string
  subtitle: string
  skills: ArsenalSkill[]
}

export const ARSENAL_CATEGORIES: ArsenalCategory[] = [
  {
    id: 'languages',
    numeral: 'I',
    title: 'Programming Languages',
    subtitle: 'Foundational tongues used to shape logic, data pipelines, and applications.',
    skills: [
      { name: 'Java', note: 'Object-oriented systems & Spring Boot services' },
      { name: 'Python', note: 'AI workflows, APIs, Flask/FastAPI & scripting' },
      { name: 'C', note: 'Low-level programming & core CS fundamentals' },
      { name: 'JavaScript', note: 'Interactive web interfaces & Node.js backends' },
      { name: 'SQL', note: 'Relational schema design & structured querying' },
      { name: 'R', note: 'Statistical computing & Data Science coursework' },
    ],
  },
  {
    id: 'frontend',
    numeral: 'II',
    title: 'Frontend',
    subtitle: 'Crafting responsive, accessible interfaces that turn logic into experience.',
    skills: [
      { name: 'HTML', note: 'Semantic document structure & accessibility' },
      { name: 'CSS', note: 'Layout systems, typography & visual polish' },
      { name: 'React', note: 'Component-driven single-page applications' },
      { name: 'TypeScript', note: 'Type-safe frontend architecture' },
      { name: 'Tailwind CSS', note: 'Utility-first responsive styling systems' },
    ],
  },
  {
    id: 'backend',
    numeral: 'III',
    title: 'Backend',
    subtitle: 'Reliable server architectures, API layers, and ML-backed services.',
    skills: [
      { name: 'Flask', note: 'Lightweight Python web & ML service APIs' },
      { name: 'Spring Boot', note: 'Structured Java REST APIs & authentication' },
      { name: 'FastAPI', note: 'Modern typed Python API endpoints' },
      { name: 'REST APIs', note: 'Clean client-server contracts & integration' },
    ],
  },
  {
    id: 'databases',
    numeral: 'IV',
    title: 'Databases',
    subtitle: 'Persistent relational storage and semantic vector retrieval.',
    skills: [
      { name: 'MySQL', note: 'Structured storage for web & ration systems' },
      { name: 'PostgreSQL', note: 'Relational persistence for full-stack apps' },
      { name: 'ChromaDB', note: 'Vector embeddings & semantic RAG search' },
    ],
  },
  {
    id: 'tools',
    numeral: 'V',
    title: 'Tools',
    subtitle: 'Daily instruments for version control, collaboration, and development.',
    skills: [
      { name: 'Git', note: 'Branching, history & version control' },
      { name: 'GitHub', note: 'Repositories, collaboration & workflows' },
      { name: 'VS Code', note: 'Web, Python & TypeScript development' },
      { name: 'IntelliJ IDEA', note: 'Java & Spring Boot engineering' },
    ],
  },
]

export interface QuestProject {
  id: string
  numeral: string
  title: string
  tagline: string
  description: string
  details: string[]
  technologies: string[]
  githubUrl: string
  liveUrl?: string
  image: string
  imageAlt: string
  themeKind: 'map' | 'runes' | 'ledger'
}

export const QUEST_PROJECTS: QuestProject[] = [
  {
    id: 'voya-ai',
    numeral: 'QUEST I',
    title: 'VOYA AI',
    tagline: 'AI-Powered Travel Planning & Cost Optimization',
    description:
      'An AI-powered travel planning application that helps users generate personalized travel itineraries based on destinations, dates, and interests.',
    details: [
      'Pairs a React + Vite frontend with a Spring Boot backend and Python-based AI/ML services.',
      'Uses PostgreSQL for persistent user and trip data with structured REST APIs.',
      'Designed around practical trip planning and personalized destination suggestions.',
    ],
    technologies: ['React', 'Python', 'Spring Boot', 'FastAPI', 'PostgreSQL'],
    githubUrl: 'https://github.com/mirzaabuzarbaig/VOYA-AI',
    liveUrl: 'https://voya-ai-black.vercel.app',
    image: voyaArt,
    imageAlt:
      'Hand-painted antique parchment map with an emerald travel route, brass compass, and astrolabe representing VOYA AI',
    themeKind: 'map',
  },
  {
    id: 'agentic-rag',
    numeral: 'QUEST II',
    title: 'Agentic RAG Schedule Assistant',
    tagline: 'Natural-Language Schedule Retrieval & Agentic Workflows',
    description:
      'An AI-powered schedule assistant using retrieval-augmented generation and agentic workflows to retrieve and update schedule information.',
    details: [
      'Uses LangGraph to decide whether to search, add, modify, or conflict-check events.',
      'Stores schedule entries in ChromaDB with Gemini embeddings for semantic retrieval.',
      'Built with Python and Streamlit for conversational, multi-step scheduling.',
    ],
    technologies: ['Python', 'Streamlit', 'LangGraph', 'LangChain', 'ChromaDB', 'Gemini'],
    githubUrl: 'https://github.com/mirzaabuzarbaig/agentic-rag-schedule-assistant',
    image: ragArt,
    imageAlt:
      'Hand-painted open antique knowledge ledger with a hovering quill, brass hourglass, and floating parchment bookmarks representing Agentic RAG Schedule Assistant',
    themeKind: 'runes',
  },
  {
    id: 'foodforall',
    numeral: 'QUEST III',
    title: 'FoodForAll',
    tagline: 'Digital Ration Management & ML Prediction Platform',
    description:
      'A digital ration management platform with beneficiary management, ration issuance, administrative operations, and data-driven predictions.',
    details: [
      'Connects beneficiary records, issuance tracking, and role-based admin dashboards.',
      'Combines a Node.js & Express backend with a Python Flask service for predictions.',
      'Backed by MySQL to organize structured distribution and inventory records.',
    ],
    technologies: ['Node.js', 'Express', 'Python', 'Flask', 'MySQL'],
    githubUrl: 'https://github.com/mirzaabuzarbaig/FoodForAll',
    liveUrl: 'https://food-for-all-two.vercel.app',
    image: foodArt,
    imageAlt:
      'Hand-painted lantern-lit kingdom harvest storehouse with brass balance scale, grain sack, and open supply ledger representing FoodForAll',
    themeKind: 'ledger',
  },
]

export interface JourneyNode {
  numeral: string
  phase: string
  title: string
  description: string
  tags: string[]
}

export const JOURNEY_NODES: JourneyNode[] = [
  {
    numeral: 'CHAPTER I',
    phase: 'Foundation',
    title: 'MLR Institute of Technology, Hyderabad',
    description:
      'Pursuing B.Tech in Computer Science (Data Science), building strong foundations in programming, databases, algorithms, and analytical problem solving.',
    tags: ['C', 'Java', 'Python', 'SQL', 'R'],
  },
  {
    numeral: 'CHAPTER II',
    phase: 'Web & Backend Craft',
    title: 'Full-Stack Application Engineering',
    description:
      'Moved from core language syntax into designing full-stack systems — pairing responsive React & TypeScript interfaces with Spring Boot, Flask, Express, and FastAPI services.',
    tags: ['React', 'TypeScript', 'Tailwind CSS', 'Spring Boot', 'Flask', 'REST APIs'],
  },
  {
    numeral: 'CHAPTER III',
    phase: 'Applied Creation',
    title: 'Shipping Practical Projects',
    description:
      'Built and published FoodForAll, KindHarvest, VOYA AI, and the Agentic RAG Schedule Assistant — connecting backend APIs, databases, and applied AI into usable software.',
    tags: ['VOYA AI', 'Agentic RAG', 'FoodForAll', 'KindHarvest'],
  },
  {
    numeral: 'CHAPTER IV',
    phase: 'Ongoing Exploration',
    title: 'Agentic AI & Software Engineering Depth',
    description:
      'Actively exploring retrieval-augmented generation, LangGraph agent workflows, semantic vector stores like ChromaDB, and cleaner production architecture.',
    tags: ['LangGraph', 'LangChain', 'ChromaDB', 'Gemini'],
  },
]

export interface OtherRepo {
  name: string
  description: string
  language: string
  url: string
  liveUrl?: string
}

export const SECONDARY_REPOS: OtherRepo[] = [
  {
    name: 'KindHarvest',
    description: 'AI-powered food donation platform connecting surplus food donors with shelters.',
    language: 'TypeScript',
    url: 'https://github.com/mirzaabuzarbaig/KindHarvest',
    liveUrl: 'https://kindharvest.netlify.app/',
  },
  {
    name: 'langchain',
    description: 'Python experiments exploring LangChain components and workflows.',
    language: 'Python',
    url: 'https://github.com/mirzaabuzarbaig/langchain',
  },
  {
    name: 'rag',
    description: 'Hands-on Retrieval-Augmented Generation explorations in Python.',
    language: 'Python',
    url: 'https://github.com/mirzaabuzarbaig/rag',
  },
]

export const NAV_ITEMS = [
  { id: 'home', label: 'Home' },
  { id: 'about', label: 'About' },
  { id: 'arsenal', label: 'Arsenal' },
  { id: 'quests', label: 'Quests' },
  { id: 'journey', label: 'Journey' },
  { id: 'contact', label: 'Contact' },
] as const
