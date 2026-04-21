import json
import csv

taxonomy = {
    "categories": {
        "programming_languages": {
            "skills": [
                "Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", "TypeScript", 
                "Ruby", "PHP", "Swift", "Kotlin", "Scala", "R", "Dart", "Objective-C", 
                "MATLAB", "Perl", "Lua", "Haskell", "Julia", "Groovy", "Shell", "Bash", 
                "PowerShell", "SQL", "Assembly", "Cobol", "Fortran", "Lisp", "Elixir", "Clojure", "F#",
                "Erlang", "ABAP", "Apex", "VBA"
            ],
            "aliases": {
                "Python": ["python", "python3", "py", "python 3.x"],
                "JavaScript": ["javascript", "js", "es6", "ecmascript"],
                "Java": ["java", "core java", "java 8", "java 11"],
                "C++": ["c++", "cpp", "c plus plus"],
                "C#": ["c#", "csharp", "c sharp", ".net c#"],
                "Go": ["go", "golang"],
                "Rust": ["rust", "rustlang"],
                "TypeScript": ["typescript", "ts"],
                "Ruby": ["ruby", "ruby on rails", "ror"],
                "PHP": ["php", "php7", "php8"],
                "Swift": ["swift", "swift ui"],
                "Kotlin": ["kotlin", "kt"],
                "Scala": ["scala"],
                "R": ["r", "r language", "r lang"],
                "Dart": ["dart"],
                "Objective-C": ["objective-c", "obj-c", "objc"],
                "MATLAB": ["matlab"],
                "Perl": ["perl"],
                "Lua": ["lua"],
                "Haskell": ["haskell"],
                "Julia": ["julia"],
                "Groovy": ["groovy"],
                "Shell": ["shell", "sh"],
                "Bash": ["bash", "bash scripting"],
                "PowerShell": ["powershell", "ps1"],
                "SQL": ["sql", "structured query language"],
                "Assembly": ["assembly", "asm"],
                "Cobol": ["cobol"],
                "Fortran": ["fortran"],
                "Lisp": ["lisp"],
                "Elixir": ["elixir"],
                "Clojure": ["clojure"],
                "F#": ["f#", "fsharp"],
                "Erlang": ["erlang"],
                "ABAP": ["abap", "sap abap"],
                "Apex": ["apex", "salesforce apex"],
                "VBA": ["vba", "visual basic"]
            }
        },
        "frameworks_libraries": {
            "skills": [
                "React", "Angular", "Vue.js", "Django", "Flask", "FastAPI", "Spring Boot", 
                "Express.js", "Node.js", "Ruby on Rails", "Laravel", "ASP.NET", "Next.js", 
                "Nuxt.js", "Svelte", "Ember.js", "Backbone.js", "jQuery", "Bootstrap", 
                "Tailwind CSS", "Material-UI", "Chakra UI", "Ant Design", "Redux", "MobX", 
                "GraphQL", "Apollo", "Socket.io", "RxJS", "D3.js", "Three.js", "Chart.js", 
                "Gatsby", "NestJS", "Meteor", "Sails.js", "Koa", "Hapi", "AdonisJS", "Symfony", 
                "CodeIgniter", "Yii", "CakePHP", "Zend", "Play Framework", "Struts", "Hibernate", 
                "Entity Framework", "Gin", "Echo", "Fiber", "Actix", "Rocket", "SolidJS", "Alpine.js"
            ],
            "aliases": {
                "React": ["react", "react.js", "reactjs", "react js"],
                "Angular": ["angular", "angular.js", "angularjs", "angular 2+"],
                "Vue.js": ["vue", "vue.js", "vuejs"],
                "Django": ["django", "django framework"],
                "Flask": ["flask"],
                "FastAPI": ["fastapi", "fast api"],
                "Spring Boot": ["spring boot", "springboot", "spring"],
                "Express.js": ["express", "express.js", "expressjs"],
                "Node.js": ["node.js", "nodejs", "node"],
                "Ruby on Rails": ["ruby on rails", "rails", "ror"],
                "Laravel": ["laravel"],
                "ASP.NET": ["asp.net", "asp.net core", ".net core"],
                "Next.js": ["next.js", "nextjs", "next"],
                "Nuxt.js": ["nuxt.js", "nuxtjs", "nuxt"],
                "Svelte": ["svelte", "sveltejs"],
                "Ember.js": ["ember.js", "ember", "emberjs"],
                "Backbone.js": ["backbone.js", "backbone", "backbonejs"],
                "jQuery": ["jquery", "jq"],
                "Bootstrap": ["bootstrap", "twitter bootstrap"],
                "Tailwind CSS": ["tailwind css", "tailwind", "tailwindcss"],
                "Material-UI": ["material-ui", "mui", "material ui"],
                "Chakra UI": ["chakra ui", "chakra"],
                "Ant Design": ["ant design", "antd"],
                "Redux": ["redux", "redux toolkit"],
                "MobX": ["mobx"],
                "GraphQL": ["graphql", "gql"],
                "Apollo": ["apollo", "apollo graphql"],
                "Socket.io": ["socket.io", "socketio", "websockets"],
                "RxJS": ["rxjs", "reactive extensions"],
                "D3.js": ["d3", "d3.js", "d3js"],
                "Three.js": ["three.js", "threejs", "three"],
                "Chart.js": ["chart.js", "chartjs"],
                "Gatsby": ["gatsby", "gatsbyjs"],
                "NestJS": ["nestjs", "nest.js"],
                "Meteor": ["meteor", "meteorjs", "meteor.js"],
                "Sails.js": ["sails", "sails.js", "sailsjs"],
                "Koa": ["koa", "koajs"],
                "Hapi": ["hapi", "hapijs"],
                "AdonisJS": ["adonisjs", "adonis"],
                "Symfony": ["symfony"],
                "CodeIgniter": ["codeigniter", "ci"],
                "Yii": ["yii"],
                "CakePHP": ["cakephp"],
                "Zend": ["zend", "zend framework"],
                "Play Framework": ["play framework", "play"],
                "Struts": ["struts", "apache struts"],
                "Hibernate": ["hibernate", "hibernate orm"],
                "Entity Framework": ["entity framework", "ef", "ef core"],
                "Gin": ["gin", "gin-gonic"],
                "Echo": ["echo"],
                "Fiber": ["fiber"],
                "Actix": ["actix", "actix-web"],
                "Rocket": ["rocket"],
                "SolidJS": ["solidjs", "solid.js"],
                "Alpine.js": ["alpine.js", "alpinejs"]
            }
        },
        "databases": {
            "skills": [
                "MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch", "Cassandra", 
                "Oracle", "Microsoft SQL Server", "SQLite", "MariaDB", "DynamoDB", "Couchbase", 
                "CouchDB", "Neo4j", "Firebase", "Supabase", "Snowflake", "BigQuery", "Redshift", 
                "InfluxDB", "TimescaleDB", "CockroachDB", "ArangoDB", "Realm", "ClickHouse", "Milvus", "Pinecone"
            ],
            "aliases": {
                "MySQL": ["mysql"],
                "PostgreSQL": ["postgresql", "postgres", "psql"],
                "MongoDB": ["mongodb", "mongo"],
                "Redis": ["redis"],
                "Elasticsearch": ["elasticsearch", "elastic search", "es"],
                "Cassandra": ["cassandra", "apache cassandra"],
                "Oracle": ["oracle", "oracle db", "oracle database"],
                "Microsoft SQL Server": ["sql server", "mssql", "ms sql", "microsoft sql"],
                "SQLite": ["sqlite", "sqlite3"],
                "MariaDB": ["mariadb"],
                "DynamoDB": ["dynamodb", "aws dynamodb"],
                "Couchbase": ["couchbase"],
                "CouchDB": ["couchdb"],
                "Neo4j": ["neo4j"],
                "Firebase": ["firebase", "firestore", "firebase realtime database"],
                "Supabase": ["supabase"],
                "Snowflake": ["snowflake", "snowflake data cloud"],
                "BigQuery": ["bigquery", "google bigquery", "gbq"],
                "Redshift": ["redshift", "aws redshift"],
                "InfluxDB": ["influxdb"],
                "TimescaleDB": ["timescaledb"],
                "CockroachDB": ["cockroachdb", "cockroach"],
                "ArangoDB": ["arangodb"],
                "Realm": ["realm"],
                "ClickHouse": ["clickhouse"],
                "Milvus": ["milvus"],
                "Pinecone": ["pinecone"]
            }
        },
        "cloud_platforms": {
            "skills": [
                "AWS", "Azure", "GCP", "DigitalOcean", "Heroku", "Vercel", "Netlify", 
                "IBM Cloud", "Oracle Cloud", "Alibaba Cloud", "Linode", "Render", "Fly.io", 
                "Cloudflare", "Firebase Hosting", "Vultr", "Hetzner"
            ],
            "aliases": {
                "AWS": ["aws", "amazon web services", "amazon cloud"],
                "Azure": ["azure", "microsoft azure", "ms azure"],
                "GCP": ["gcp", "google cloud platform", "google cloud"],
                "DigitalOcean": ["digitalocean", "digital ocean", "do"],
                "Heroku": ["heroku"],
                "Vercel": ["vercel"],
                "Netlify": ["netlify"],
                "IBM Cloud": ["ibm cloud"],
                "Oracle Cloud": ["oracle cloud", "oci"],
                "Alibaba Cloud": ["alibaba cloud", "aliyun"],
                "Linode": ["linode"],
                "Render": ["render"],
                "Fly.io": ["fly.io", "fly"],
                "Cloudflare": ["cloudflare", "cloudflare workers"],
                "Firebase Hosting": ["firebase hosting", "firebase"],
                "Vultr": ["vultr"],
                "Hetzner": ["hetzner"]
            }
        },
        "devops_tools": {
            "skills": [
                "Docker", "Kubernetes", "Jenkins", "GitLab CI", "Terraform", "Ansible", 
                "Chef", "Puppet", "CircleCI", "Travis CI", "GitHub Actions", "ArgoCD", 
                "Prometheus", "Grafana", "ELK Stack", "Splunk", "Datadog", "New Relic", 
                "Vagrant", "Packer", "Helm", "Istio", "Consul", "Nomad", "Bamboo", 
                "TeamCity", "Bitbucket Pipelines", "Spinnaker", "Pulumi", "Flux", "Vault"
            ],
            "aliases": {
                "Docker": ["docker", "dockerfile", "docker-compose"],
                "Kubernetes": ["kubernetes", "k8s", "k8"],
                "Jenkins": ["jenkins", "jenkins ci"],
                "GitLab CI": ["gitlab ci", "gitlab-ci", "gitlab ci/cd"],
                "Terraform": ["terraform", "tf"],
                "Ansible": ["ansible"],
                "Chef": ["chef"],
                "Puppet": ["puppet"],
                "CircleCI": ["circleci", "circle ci"],
                "Travis CI": ["travis ci", "travis", "travis-ci"],
                "GitHub Actions": ["github actions", "gh actions"],
                "ArgoCD": ["argocd", "argo cd"],
                "Prometheus": ["prometheus"],
                "Grafana": ["grafana"],
                "ELK Stack": ["elk", "elk stack", "elasticsearch logstash kibana"],
                "Splunk": ["splunk"],
                "Datadog": ["datadog"],
                "New Relic": ["new relic"],
                "Vagrant": ["vagrant"],
                "Packer": ["packer"],
                "Helm": ["helm", "helm charts"],
                "Istio": ["istio", "istio service mesh"],
                "Consul": ["consul", "hashicorp consul"],
                "Nomad": ["nomad", "hashicorp nomad"],
                "Bamboo": ["bamboo"],
                "TeamCity": ["teamcity"],
                "Bitbucket Pipelines": ["bitbucket pipelines"],
                "Spinnaker": ["spinnaker"],
                "Pulumi": ["pulumi"],
                "Flux": ["flux", "fluxcd"],
                "Vault": ["vault", "hashicorp vault"]
            }
        },
        "data_science_ml": {
            "skills": [
                "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "Keras", 
                "SciPy", "Matplotlib", "Seaborn", "Plotly", "OpenCV", "NLTK", "Spacy", 
                "Hugging Face", "XGBoost", "LightGBM", "CatBoost", "PySpark", "Hadoop", 
                "Kafka", "Airflow", "MLflow", "Tableau", "Power BI", "Looker", "Jupyter", 
                "Databricks", "Snowflake", "Statsmodels", "Gensim", "FastAI", "LangChain", "LlamaIndex", "BERT"
            ],
            "aliases": {
                "TensorFlow": ["tensorflow", "tf"],
                "PyTorch": ["pytorch", "torch"],
                "Scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
                "Pandas": ["pandas", "pd"],
                "NumPy": ["numpy", "np"],
                "Keras": ["keras"],
                "SciPy": ["scipy"],
                "Matplotlib": ["matplotlib", "plt"],
                "Seaborn": ["seaborn", "sns"],
                "Plotly": ["plotly"],
                "OpenCV": ["opencv", "cv2", "open cv"],
                "NLTK": ["nltk", "natural language toolkit"],
                "Spacy": ["spacy"],
                "Hugging Face": ["hugging face", "huggingface", "transformers"],
                "XGBoost": ["xgboost", "xgb"],
                "LightGBM": ["lightgbm", "lgbm"],
                "CatBoost": ["catboost"],
                "PySpark": ["pyspark", "spark", "apache spark"],
                "Hadoop": ["hadoop", "apache hadoop"],
                "Kafka": ["kafka", "apache kafka"],
                "Airflow": ["airflow", "apache airflow"],
                "MLflow": ["mlflow"],
                "Tableau": ["tableau"],
                "Power BI": ["power bi", "powerbi"],
                "Looker": ["looker"],
                "Jupyter": ["jupyter", "jupyter notebook", "jupyterlab"],
                "Databricks": ["databricks"],
                "Snowflake": ["snowflake", "snowflake db"],
                "Statsmodels": ["statsmodels"],
                "Gensim": ["gensim"],
                "FastAI": ["fastai", "fast.ai"],
                "LangChain": ["langchain"],
                "LlamaIndex": ["llamaindex", "llama index"],
                "BERT": ["bert", "roberta"]
            }
        },
        "web_technologies": {
            "skills": [
                "HTML", "CSS", "REST APIs", "GraphQL", "WebSockets", "WebRTC", "WebAssembly", 
                "Sass", "LESS", "Stylus", "JSON", "XML", "AJAX", "SEO", "Accessibility", 
                "PWA", "Service Workers", "OAuth", "JWT", "CORS", "Webpack", "Vite", "Babel", "Microservices"
            ],
            "aliases": {
                "HTML": ["html", "html5", "hypertext markup language"],
                "CSS": ["css", "css3", "cascading style sheets"],
                "REST APIs": ["rest api", "rest", "restful", "restful api", "rest api's"],
                "GraphQL": ["graphql", "gql"],
                "WebSockets": ["websockets", "websocket", "ws"],
                "WebRTC": ["webrtc"],
                "WebAssembly": ["webassembly", "wasm"],
                "Sass": ["sass", "scss"],
                "LESS": ["less"],
                "Stylus": ["stylus"],
                "JSON": ["json"],
                "XML": ["xml"],
                "AJAX": ["ajax"],
                "SEO": ["seo", "search engine optimization"],
                "Accessibility": ["accessibility", "a11y", "wcag"],
                "PWA": ["pwa", "progressive web app", "progressive web apps"],
                "Service Workers": ["service workers", "service worker"],
                "OAuth": ["oauth", "oauth2", "oauth 2.0", "sso"],
                "JWT": ["jwt", "json web token"],
                "CORS": ["cors", "cross-origin resource sharing"],
                "Webpack": ["webpack"],
                "Vite": ["vite", "vitejs"],
                "Babel": ["babel", "babeljs"],
                "Microservices": ["microservices", "micro-services", "microservice architecture"]
            }
        },
        "mobile_development": {
            "skills": [
                "React Native", "Flutter", "Swift", "Kotlin", "Android Development", 
                "iOS Development", "Xamarin", "Ionic", "Cordova", "PhoneGap", "NativeScript", 
                "Objective-C", "Jetpack Compose", "SwiftUI", "Expo"
            ],
            "aliases": {
                "React Native": ["react native", "react-native", "rn"],
                "Flutter": ["flutter", "flutter sdk"],
                "Swift": ["swift", "swiftlang"],
                "Kotlin": ["kotlin", "kt"],
                "Android Development": ["android", "android dev", "android development", "android sdk"],
                "iOS Development": ["ios", "ios dev", "ios development", "ios sdk"],
                "Xamarin": ["xamarin", "xamarin.forms"],
                "Ionic": ["ionic", "ionic framework"],
                "Cordova": ["cordova", "apache cordova"],
                "PhoneGap": ["phonegap"],
                "NativeScript": ["nativescript"],
                "Objective-C": ["objective-c", "obj-c", "objc"],
                "Jetpack Compose": ["jetpack compose", "compose"],
                "SwiftUI": ["swiftui", "swift ui"],
                "Expo": ["expo"]
            }
        },
        "testing_qa": {
            "skills": [
                "Jest", "Pytest", "Selenium", "Cypress", "Mocha", "Chai", "Jasmine", 
                "Puppeteer", "Playwright", "Appium", "JUnit", "TestNG", "Cucumber", 
                "RSpec", "Postman", "SoapUI", "Katalon Studio", "LoadRunner", "JMeter", 
                "Karma", "Enzyme", "React Testing Library", "TDD", "BDD"
            ],
            "aliases": {
                "Jest": ["jest", "jestjs"],
                "Pytest": ["pytest", "py.test"],
                "Selenium": ["selenium", "selenium webdriver"],
                "Cypress": ["cypress", "cypress.io"],
                "Mocha": ["mocha", "mochajs"],
                "Chai": ["chai", "chaijs"],
                "Jasmine": ["jasmine"],
                "Puppeteer": ["puppeteer"],
                "Playwright": ["playwright"],
                "Appium": ["appium"],
                "JUnit": ["junit", "junit4", "junit5"],
                "TestNG": ["testng"],
                "Cucumber": ["cucumber", "cucumber bdd"],
                "RSpec": ["rspec"],
                "Postman": ["postman"],
                "SoapUI": ["soapui", "soap ui"],
                "Katalon Studio": ["katalon", "katalon studio"],
                "LoadRunner": ["loadrunner", "micro focus loadrunner"],
                "JMeter": ["jmeter", "apache jmeter"],
                "Karma": ["karma", "karma runner"],
                "Enzyme": ["enzyme"],
                "React Testing Library": ["react testing library", "rtl"],
                "TDD": ["tdd", "test driven development", "test-driven development"],
                "BDD": ["bdd", "behavior driven development", "behavior-driven development"]
            }
        },
        "soft_skills": {
            "skills": [
                "Leadership", "Communication", "Problem Solving", "Team Collaboration", 
                "Critical Thinking", "Adaptability", "Time Management", "Project Management", 
                "Conflict Resolution", "Creativity", "Emotional Intelligence", "Mentoring", 
                "Active Listening", "Negotiation", "Public Speaking", "Decision Making", 
                "Teamwork", "Work Ethic", "Interpersonal Skills", "Analytical Skills", 
                "Attention to Detail", "Self-Motivation", "Empathy", "Flexibility", 
                "Strategic Thinking", "Innovation"
            ],
            "aliases": {
                "Leadership": ["leadership", "leading", "team leadership"],
                "Communication": ["communication", "verbal communication", "written communication", "strong communication"],
                "Problem Solving": ["problem solving", "problem-solving", "troubleshooting", "problem solver"],
                "Team Collaboration": ["team collaboration", "collaboration", "collaborative", "cross-functional collaboration"],
                "Critical Thinking": ["critical thinking", "logical thinking"],
                "Adaptability": ["adaptability", "adaptable", "flexible"],
                "Time Management": ["time management", "prioritization"],
                "Project Management": ["project management", "project planning", "task management"],
                "Conflict Resolution": ["conflict resolution", "dispute resolution"],
                "Creativity": ["creativity", "creative", "creative thinking"],
                "Emotional Intelligence": ["emotional intelligence", "eq", "ei"],
                "Mentoring": ["mentoring", "mentorship", "coaching"],
                "Active Listening": ["active listening", "listening"],
                "Negotiation": ["negotiation", "negotiating"],
                "Public Speaking": ["public speaking", "presentation skills", "presenting"],
                "Decision Making": ["decision making", "decision-making"],
                "Teamwork": ["teamwork", "team player", "team-oriented"],
                "Work Ethic": ["work ethic", "hardworking", "dedicated"],
                "Interpersonal Skills": ["interpersonal skills", "people skills"],
                "Analytical Skills": ["analytical skills", "analytical thinking", "analytics"],
                "Attention to Detail": ["attention to detail", "detail-oriented", "detail oriented"],
                "Self-Motivation": ["self-motivation", "self-motivated", "driven"],
                "Empathy": ["empathy", "empathetic"],
                "Flexibility": ["flexibility", "flexible"],
                "Strategic Thinking": ["strategic thinking", "strategy"],
                "Innovation": ["innovation", "innovative"]
            }
        },
        "certifications": {
            "skills": [
                "AWS Certified Solutions Architect", "AWS Certified Developer", "AWS Certified SysOps Administrator",
                "PMP", "CISSP", "Scrum Master", "Google Cloud Certified", 
                "Microsoft Certified: Azure Fundamentals", "Cisco CCNA", "Cisco CCNP", 
                "CompTIA Security+", "CompTIA A+", "CompTIA Network+", "CEH", "CISM", 
                "CISA", "ITIL Foundation", "Six Sigma Green Belt", "Six Sigma Black Belt", 
                "Certified Kubernetes Administrator", "Oracle Certified Professional", 
                "Salesforce Administrator", "CFA", "CPA"
            ],
            "aliases": {
                "AWS Certified Solutions Architect": ["aws certified solutions architect", "aws solutions architect", "aws csa"],
                "AWS Certified Developer": ["aws certified developer", "aws developer associate"],
                "AWS Certified SysOps Administrator": ["aws certified sysops administrator", "aws sysops"],
                "PMP": ["pmp", "project management professional", "pmi-pmp"],
                "CISSP": ["cissp", "certified information systems security professional"],
                "Scrum Master": ["scrum master", "certified scrum master", "csm", "psm"],
                "Google Cloud Certified": ["google cloud certified", "gcp certified", "gcp professional cloud architect"],
                "Microsoft Certified: Azure Fundamentals": ["azure fundamentals", "az-900", "microsoft certified azure"],
                "Cisco CCNA": ["ccna", "cisco certified network associate"],
                "Cisco CCNP": ["ccnp", "cisco certified network professional"],
                "CompTIA Security+": ["comptia security+", "security+", "sec+"],
                "CompTIA A+": ["comptia a+", "a+"],
                "CompTIA Network+": ["comptia network+", "network+", "net+"],
                "CEH": ["ceh", "certified ethical hacker"],
                "CISM": ["cism", "certified information security manager"],
                "CISA": ["cisa", "certified information systems auditor"],
                "ITIL Foundation": ["itil", "itil foundation", "itil v3", "itil v4"],
                "Six Sigma Green Belt": ["six sigma green belt", "ssgb", "lean six sigma green belt"],
                "Six Sigma Black Belt": ["six sigma black belt", "ssbb", "lean six sigma black belt"],
                "Certified Kubernetes Administrator": ["cka", "certified kubernetes administrator"],
                "Oracle Certified Professional": ["ocp", "oracle certified professional"],
                "Salesforce Administrator": ["salesforce administrator", "salesforce admin"],
                "CFA": ["cfa", "chartered financial analyst"],
                "CPA": ["cpa", "certified public accountant"]
            }
        },
        "design_ui_ux": {
            "skills": [
                "Figma", "Adobe XD", "Sketch", "Photoshop", "Illustrator", "InVision", 
                "Zeplin", "Balsamiq", "Framer", "Axure", "Marvel", "Adobe Creative Cloud", 
                "UI Design", "UX Design", "Wireframing", "Prototyping", "User Research", 
                "Interaction Design", "Visual Design", "Information Architecture", "CorelDRAW", "After Effects"
            ],
            "aliases": {
                "Figma": ["figma"],
                "Adobe XD": ["adobe xd", "xd"],
                "Sketch": ["sketch", "sketchapp"],
                "Photoshop": ["photoshop", "adobe photoshop"],
                "Illustrator": ["illustrator", "adobe illustrator"],
                "InVision": ["invision", "invisionapp"],
                "Zeplin": ["zeplin"],
                "Balsamiq": ["balsamiq", "balsamiq mockups"],
                "Framer": ["framer"],
                "Axure": ["axure", "axure rp"],
                "Marvel": ["marvel", "marvelapp"],
                "Adobe Creative Cloud": ["adobe cc", "creative cloud"],
                "UI Design": ["ui design", "user interface design", "ui"],
                "UX Design": ["ux design", "user experience design", "ux"],
                "Wireframing": ["wireframing", "wireframes"],
                "Prototyping": ["prototyping", "prototypes", "interactive prototyping"],
                "User Research": ["user research", "ux research", "usability testing"],
                "Interaction Design": ["interaction design", "ixd"],
                "Visual Design": ["visual design"],
                "Information Architecture": ["information architecture", "ia"],
                "CorelDRAW": ["coreldraw"],
                "After Effects": ["after effects", "adobe after effects"]
            }
        },
        "project_management": {
            "skills": [
                "Agile", "Scrum", "Kanban", "Waterfall", "Lean", "SAFe", "Jira", 
                "Confluence", "Trello", "Asana", "Monday.com", "Notion", "Basecamp", 
                "Smartsheet", "Wrike", "ClickUp", "Risk Management", "Budgeting", 
                "Resource Allocation", "Stakeholder Management", "Miro"
            ],
            "aliases": {
                "Agile": ["agile", "agile methodology", "agile development"],
                "Scrum": ["scrum", "scrum framework"],
                "Kanban": ["kanban", "kanban board"],
                "Waterfall": ["waterfall", "waterfall methodology"],
                "Lean": ["lean", "lean methodology", "lean startup"],
                "SAFe": ["safe", "scaled agile framework"],
                "Jira": ["jira", "atlassian jira"],
                "Confluence": ["confluence", "atlassian confluence"],
                "Trello": ["trello"],
                "Asana": ["asana"],
                "Monday.com": ["monday", "monday.com"],
                "Notion": ["notion"],
                "Basecamp": ["basecamp"],
                "Smartsheet": ["smartsheet"],
                "Wrike": ["wrike"],
                "ClickUp": ["clickup"],
                "Risk Management": ["risk management", "risk assessment"],
                "Budgeting": ["budgeting", "budget management"],
                "Resource Allocation": ["resource allocation", "resource management"],
                "Stakeholder Management": ["stakeholder management", "stakeholder communication"],
                "Miro": ["miro"]
            }
        },
        "version_control_collaboration": {
            "skills": [
                "Git", "GitHub", "GitLab", "Bitbucket", "SVN", "Mercurial", "Perforce", 
                "TFS", "Slack", "Microsoft Teams", "Zoom", "Discord", "Google Workspace", "Jitsi", "Webex"
            ],
            "aliases": {
                "Git": ["git", "version control"],
                "GitHub": ["github", "gh"],
                "GitLab": ["gitlab"],
                "Bitbucket": ["bitbucket"],
                "SVN": ["svn", "subversion", "apache subversion"],
                "Mercurial": ["mercurial", "hg"],
                "Perforce": ["perforce", "p4"],
                "TFS": ["tfs", "team foundation server", "azure devops server"],
                "Slack": ["slack"],
                "Microsoft Teams": ["teams", "microsoft teams", "ms teams"],
                "Zoom": ["zoom"],
                "Discord": ["discord"],
                "Google Workspace": ["google workspace", "g suite"],
                "Jitsi": ["jitsi"],
                "Webex": ["webex", "cisco webex"]
            }
        },
        "operating_systems": {
            "skills": [
                "Linux", "Windows", "macOS", "Ubuntu", "CentOS", "Debian", "Red Hat", 
                "Unix", "Alpine Linux", "Fedora", "Kali Linux", "iOS", "Android", "ChromeOS", "Arch Linux", "SUSE"
            ],
            "aliases": {
                "Linux": ["linux", "gnu/linux"],
                "Windows": ["windows", "ms windows", "microsoft windows", "windows server"],
                "macOS": ["macos", "mac os", "mac os x", "osx"],
                "Ubuntu": ["ubuntu"],
                "CentOS": ["centos"],
                "Debian": ["debian"],
                "Red Hat": ["red hat", "rhel", "redhat"],
                "Unix": ["unix"],
                "Alpine Linux": ["alpine", "alpine linux"],
                "Fedora": ["fedora"],
                "Kali Linux": ["kali", "kali linux"],
                "iOS": ["ios", "apple ios"],
                "Android": ["android", "google android"],
                "ChromeOS": ["chromeos", "chrome os"],
                "Arch Linux": ["arch linux", "arch"],
                "SUSE": ["suse", "opensuse"]
            }
        },
        "cybersecurity": {
            "skills": [
                "Penetration Testing", "Vulnerability Assessment", "Cryptography", 
                "Network Security", "Identity and Access Management", "SIEM", "Firewalls", 
                "Intrusion Detection", "Ethical Hacking", "Malware Analysis", "OWASP", 
                "Incident Response", "Data Loss Prevention", "Endpoint Security", 
                "Application Security", "Cloud Security", "Zero Trust", "Phishing Simulation", "Risk Assessment"
            ],
            "aliases": {
                "Penetration Testing": ["penetration testing", "pen testing", "pentesting"],
                "Vulnerability Assessment": ["vulnerability assessment", "vulnerability scanning"],
                "Cryptography": ["cryptography", "encryption"],
                "Network Security": ["network security", "netsec"],
                "Identity and Access Management": ["iam", "identity and access management", "identity management"],
                "SIEM": ["siem", "security information and event management"],
                "Firewalls": ["firewalls", "firewall management"],
                "Intrusion Detection": ["ids", "ips", "intrusion detection", "intrusion prevention"],
                "Ethical Hacking": ["ethical hacking", "white hat hacking"],
                "Malware Analysis": ["malware analysis", "reverse engineering malware"],
                "OWASP": ["owasp", "owasp top 10"],
                "Incident Response": ["incident response", "ir", "cyber incident response"],
                "Data Loss Prevention": ["dlp", "data loss prevention"],
                "Endpoint Security": ["endpoint security", "edr"],
                "Application Security": ["application security", "appsec"],
                "Cloud Security": ["cloud security", "cloudsec"],
                "Zero Trust": ["zero trust", "zero trust architecture"],
                "Phishing Simulation": ["phishing simulation", "anti-phishing"],
                "Risk Assessment": ["risk assessment", "security risk assessment"]
            }
        },
        "digital_marketing": {
            "skills": [
                "SEO", "SEM", "Content Marketing", "Social Media Marketing", "Email Marketing", 
                "Google Analytics", "Google Ads", "Facebook Ads", "HubSpot", "Mailchimp", 
                "Copywriting", "Growth Hacking", "Affiliate Marketing", "PPC", 
                "Conversion Rate Optimization", "Market Research", "A/B Testing", "Programmatic Advertising", "Influencer Marketing"
            ],
            "aliases": {
                "SEO": ["seo", "search engine optimization", "on-page seo", "off-page seo"],
                "SEM": ["sem", "search engine marketing"],
                "Content Marketing": ["content marketing", "content strategy", "content creation"],
                "Social Media Marketing": ["social media marketing", "smm", "social media management"],
                "Email Marketing": ["email marketing", "email campaigns"],
                "Google Analytics": ["google analytics", "ga", "ga4"],
                "Google Ads": ["google ads", "adwords", "google adwords"],
                "Facebook Ads": ["facebook ads", "meta ads", "fb ads"],
                "HubSpot": ["hubspot", "hubspot crm"],
                "Mailchimp": ["mailchimp"],
                "Copywriting": ["copywriting", "copy writing", "content writing"],
                "Growth Hacking": ["growth hacking", "growth marketing"],
                "Affiliate Marketing": ["affiliate marketing"],
                "PPC": ["ppc", "pay per click", "pay-per-click"],
                "Conversion Rate Optimization": ["cro", "conversion rate optimization"],
                "Market Research": ["market research", "competitor analysis"],
                "A/B Testing": ["a/b testing", "split testing", "multivariate testing"],
                "Programmatic Advertising": ["programmatic advertising", "programmatic ads"],
                "Influencer Marketing": ["influencer marketing"]
            }
        },
        "sales_and_business_development": {
            "skills": [
                "B2B Sales", "B2C Sales", "Cold Calling", "Lead Generation", "Account Management",
                "Customer Relationship Management", "Salesforce", "Sales Strategy", "Negotiation",
                "Business Development", "Client Retention", "Sales Forecasting", "Pipeline Management",
                "Contract Negotiation", "Direct Sales", "Inside Sales", "Outside Sales", "Key Account Management",
                "Solution Selling", "Pitching"
            ],
            "aliases": {
                "B2B Sales": ["b2b sales", "business to business sales"],
                "B2C Sales": ["b2c sales", "business to consumer sales"],
                "Cold Calling": ["cold calling", "outbound calling"],
                "Lead Generation": ["lead generation", "lead gen", "prospecting"],
                "Account Management": ["account management", "am"],
                "Customer Relationship Management": ["customer relationship management", "crm"],
                "Salesforce": ["salesforce", "sfdc"],
                "Sales Strategy": ["sales strategy", "sales planning"],
                "Negotiation": ["negotiation", "contract negotiation"],
                "Business Development": ["business development", "biz dev", "bizdev"],
                "Client Retention": ["client retention", "customer retention"],
                "Sales Forecasting": ["sales forecasting", "revenue forecasting"],
                "Pipeline Management": ["pipeline management", "sales pipeline"],
                "Contract Negotiation": ["contract negotiation"],
                "Direct Sales": ["direct sales"],
                "Inside Sales": ["inside sales"],
                "Outside Sales": ["outside sales", "field sales"],
                "Key Account Management": ["key account management", "kam"],
                "Solution Selling": ["solution selling", "consultative selling"],
                "Pitching": ["pitching", "sales pitch"]
            }
        },
        "operations_and_supply_chain": {
            "skills": [
                "Operations Management", "Supply Chain Management", "Logistics", "Inventory Management",
                "Process Improvement", "Quality Assurance", "Vendor Management", "Procurement",
                "Six Sigma", "Lean Manufacturing", "Continuous Improvement", "Facility Management",
                "Fleet Management", "Warehouse Management", "Demand Planning", "Order Fulfillment",
                "Sourcing", "Distribution", "Operations Strategy", "ERP Systems"
            ],
            "aliases": {
                "Operations Management": ["operations management", "ops management"],
                "Supply Chain Management": ["supply chain management", "scm", "supply chain"],
                "Logistics": ["logistics", "transportation logistics"],
                "Inventory Management": ["inventory management", "inventory control"],
                "Process Improvement": ["process improvement", "business process improvement", "bpi"],
                "Quality Assurance": ["quality assurance", "qa", "quality control", "qc"],
                "Vendor Management": ["vendor management", "supplier management"],
                "Procurement": ["procurement", "purchasing"],
                "Six Sigma": ["six sigma", "6 sigma"],
                "Lean Manufacturing": ["lean manufacturing", "lean operations"],
                "Continuous Improvement": ["continuous improvement", "kaizen"],
                "Facility Management": ["facility management", "facilities management"],
                "Fleet Management": ["fleet management"],
                "Warehouse Management": ["warehouse management", "wms"],
                "Demand Planning": ["demand planning", "demand forecasting"],
                "Order Fulfillment": ["order fulfillment", "fulfillment"],
                "Sourcing": ["sourcing", "strategic sourcing"],
                "Distribution": ["distribution", "distribution management"],
                "Operations Strategy": ["operations strategy", "ops strategy"],
                "ERP Systems": ["erp", "enterprise resource planning", "sap", "oracle erp"]
            }
        },
        "marketing_and_pr": {
            "skills": [
                "Public Relations", "Brand Management", "Event Planning", "Corporate Communications",
                "Media Relations", "Press Releases", "Market Strategy", "Product Marketing",
                "Marketing Campaigns", "Advertising", "Trade Shows", "Sponsorships",
                "Crisis Communication", "Internal Communications", "Creative Direction",
                "Copy Editing", "Marketing Automation", "Go-To-Market Strategy"
            ],
            "aliases": {
                "Public Relations": ["public relations", "pr"],
                "Brand Management": ["brand management", "branding"],
                "Event Planning": ["event planning", "event management"],
                "Corporate Communications": ["corporate communications", "corp comms"],
                "Media Relations": ["media relations"],
                "Press Releases": ["press releases", "press release writing"],
                "Market Strategy": ["market strategy", "marketing strategy"],
                "Product Marketing": ["product marketing"],
                "Marketing Campaigns": ["marketing campaigns", "campaign management"],
                "Advertising": ["advertising", "ad campaigns"],
                "Trade Shows": ["trade shows", "exhibitions"],
                "Sponsorships": ["sponsorships"],
                "Crisis Communication": ["crisis communication", "crisis management"],
                "Internal Communications": ["internal communications", "employee communications"],
                "Creative Direction": ["creative direction", "art direction"],
                "Copy Editing": ["copy editing", "proofreading"],
                "Marketing Automation": ["marketing automation", "marketo", "eloqua"],
                "Go-To-Market Strategy": ["go-to-market strategy", "gtm", "go to market"]
            }
        },
        "human_resources": {
            "skills": [
                "Talent Acquisition", "Recruiting", "Employee Relations", "Performance Management",
                "Compensation and Benefits", "HRIS", "Onboarding", "Training and Development",
                "Organizational Development", "Diversity and Inclusion", "Labor Relations",
                "Payroll Administration", "Workforce Planning", "Employee Engagement",
                "Applicant Tracking Systems", "Sourcing Candidates", "HR Policies", "Exit Interviews"
            ],
            "aliases": {
                "Talent Acquisition": ["talent acquisition", "ta"],
                "Recruiting": ["recruiting", "recruitment", "hiring"],
                "Employee Relations": ["employee relations", "er"],
                "Performance Management": ["performance management", "performance appraisals"],
                "Compensation and Benefits": ["compensation and benefits", "comp and benefits", "total rewards"],
                "HRIS": ["hris", "human resources information system", "workday", "bamboo hr"],
                "Onboarding": ["onboarding", "new hire orientation"],
                "Training and Development": ["training and development", "l&d", "learning and development"],
                "Organizational Development": ["organizational development", "od"],
                "Diversity and Inclusion": ["diversity and inclusion", "d&i", "dei"],
                "Labor Relations": ["labor relations", "union relations"],
                "Payroll Administration": ["payroll administration", "payroll"],
                "Workforce Planning": ["workforce planning", "headcount planning"],
                "Employee Engagement": ["employee engagement", "employee experience"],
                "Applicant Tracking Systems": ["applicant tracking systems", "ats", "greenhouse", "lever"],
                "Sourcing Candidates": ["sourcing candidates", "talent sourcing"],
                "HR Policies": ["hr policies", "hr compliance"],
                "Exit Interviews": ["exit interviews", "offboarding"]
            }
        },
        "customer_success_and_support": {
            "skills": [
                "Customer Success", "Customer Support", "Technical Support", "Help Desk",
                "Customer Satisfaction", "Zendesk", "Intercom", "Onboarding Customers",
                "Churn Reduction", "Customer Feedback", "Live Chat Support", "Call Center Operations",
                "Ticket Resolution", "Client Onboarding", "Customer Experience"
            ],
            "aliases": {
                "Customer Success": ["customer success", "cs"],
                "Customer Support": ["customer support", "customer service"],
                "Technical Support": ["technical support", "tech support", "it support"],
                "Help Desk": ["help desk", "service desk"],
                "Customer Satisfaction": ["customer satisfaction", "csat", "nps"],
                "Zendesk": ["zendesk"],
                "Intercom": ["intercom"],
                "Onboarding Customers": ["onboarding customers", "user onboarding"],
                "Churn Reduction": ["churn reduction", "retention strategy"],
                "Customer Feedback": ["customer feedback", "voice of the customer"],
                "Live Chat Support": ["live chat support", "chat support"],
                "Call Center Operations": ["call center operations", "contact center"],
                "Ticket Resolution": ["ticket resolution", "ticketing systems"],
                "Client Onboarding": ["client onboarding", "customer onboarding"],
                "Customer Experience": ["customer experience", "cx"]
            }
        }
    }
}

# Add metadata schema to JSON
for cat_name, cat_data in taxonomy["categories"].items():
    cat_data["related_skills"] = [] # Can be expanded later

# Save JSON
with open('skills_taxonomy.json', 'w') as f:
    json.dump(taxonomy, f, indent=2)

# Save CSV
with open('skills_taxonomy.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['skill_name', 'category', 'aliases', 'related_skills'])
    
    for cat_name, cat_data in taxonomy["categories"].items():
        skills = cat_data["skills"]
        aliases_map = cat_data["aliases"]
        for skill in skills:
            aliases = aliases_map.get(skill, [])
            # ensuring skill itself is in lowercase aliases just to be complete, if not already
            skill_lower = skill.lower()
            if skill_lower not in aliases:
                aliases.append(skill_lower)
            # Remove duplicates in aliases
            aliases = list(dict.fromkeys(aliases))
            
            aliases_str = ", ".join(aliases)
            related_skills_str = "" # Placeholder for optional related skills
            
            writer.writerow([skill, cat_name, aliases_str, related_skills_str])

print(f"Generated skills_taxonomy.json and skills_taxonomy.csv")
