# ==================== SKILLS DATA ====================
SKILLS_DB = [
    # Programming Languages
    'python','java','javascript','typescript','c++','c#','c','go','golang','rust','kotlin','swift',
    'php','ruby','scala','r','matlab','perl','dart','elixir','haskell','lua','bash','shell',
    # Web Frontend
    'html','css','html5','css3','react','reactjs','react.js','angular','angularjs','vue','vuejs',
    'vue.js','svelte','nextjs','next.js','nuxtjs','gatsby','jquery','bootstrap','tailwind','sass',
    'scss','less','webpack','vite','parcel','babel',
    # Web Backend
    'node','nodejs','node.js','express','expressjs','django','flask','fastapi','spring','spring boot',
    'asp.net','laravel','rails','ruby on rails','nestjs','graphql','rest api','restful','soap',
    # Databases
    'sql','mysql','postgresql','postgres','sqlite','mongodb','redis','cassandra','dynamodb','oracle',
    'mssql','sql server','firebase','supabase','elasticsearch','neo4j','mariadb','couchdb',
    # Cloud & DevOps
    'aws','azure','gcp','google cloud','docker','kubernetes','k8s','terraform','ansible','jenkins',
    'ci/cd','github actions','gitlab ci','circleci','nginx','apache','linux','ubuntu','centos',
    'helm','prometheus','grafana','datadog','heroku','vercel','netlify','cloudflare',
    # Mobile
    'android','ios','react native','flutter','xamarin','ionic','swift','kotlin','objective-c',
    # Data Science & ML
    'machine learning','deep learning','artificial intelligence','ai','ml','nlp',
    'natural language processing','computer vision','tensorflow','pytorch','keras','scikit-learn',
    'pandas','numpy','matplotlib','seaborn','plotly','opencv','huggingface','transformers',
    'data analysis','data science','data engineering','feature engineering','model training',
    'neural networks','cnn','rnn','lstm','gpt','llm','regression','classification','clustering',
    # Big Data
    'hadoop','spark','apache spark','kafka','hive','pig','flink','airflow','databricks','snowflake',
    'redshift','bigquery','data warehouse','etl','data pipeline',
    # Testing
    'unit testing','integration testing','selenium','jest','mocha','chai','pytest','junit',
    'cypress','playwright','tdd','bdd','qa','testing','automation testing',
    # Version Control
    'git','github','gitlab','bitbucket','svn','mercurial',
    # Project Management & Agile
    'agile','scrum','kanban','jira','confluence','trello','asana','project management','sprint',
    'product management','roadmap','oop','object-oriented','design patterns','solid','microservices',
    # Soft Skills
    'communication','leadership','teamwork','problem solving','critical thinking','time management',
    'adaptability','creativity','collaboration','presentation','analytical','research',
    'decision making','mentoring','conflict resolution',
    # Security
    'cybersecurity','security','penetration testing','ethical hacking','owasp','ssl','encryption',
    'authentication','authorization','oauth','jwt',
    # Architecture
    'system design','architecture','microservices','serverless','event-driven','api design',
    'distributed systems','high availability','scalability','performance optimization',
    # Tools
    'vscode','intellij','eclipse','xcode','postman','figma','sketch','adobe xd','photoshop',
    'linux','unix','powershell','excel','tableau','power bi','looker',
    # Networking
    'networking','tcp/ip','http','https','dns','load balancing','cdn','vpn','firewall',
    # Other
    'blockchain','web3','solidity','smart contracts','ar','vr','iot','embedded systems',
    'opengl','unity','unreal engine','game development','3d modeling'
]

JOB_ROLES = {
    'Frontend Developer': {
        'required': ['html','css','javascript','react','git'],
        'preferred': ['typescript','vue','angular','webpack','sass','jest','figma','restful'],
        'nice': ['nextjs','graphql','tailwind','cypress','webpack']
    },
    'Backend Developer': {
        'required': ['node.js','python','sql','rest api','git'],
        'preferred': ['express','django','flask','postgresql','mongodb','docker','redis','jwt'],
        'nice': ['kubernetes','microservices','graphql','kafka','redis']
    },
    'Full Stack Developer': {
        'required': ['javascript','html','css','node.js','sql','git','react'],
        'preferred': ['typescript','postgresql','mongodb','docker','restful','aws'],
        'nice': ['graphql','kubernetes','redis','cicd','nextjs']
    },
    'Data Scientist': {
        'required': ['python','machine learning','data analysis','sql','pandas','numpy'],
        'preferred': ['tensorflow','pytorch','scikit-learn','data visualization','matplotlib','statistics'],
        'nice': ['deep learning','nlp','computer vision','spark','bigquery','tableau']
    },
    'Machine Learning Engineer': {
        'required': ['python','machine learning','deep learning','tensorflow','pytorch','sql'],
        'preferred': ['mlops','docker','kubernetes','spark','feature engineering','model training'],
        'nice': ['kubernetes','airflow','databricks','transformers','huggingface']
    },
    'DevOps Engineer': {
        'required': ['docker','kubernetes','linux','ci/cd','git','bash'],
        'preferred': ['aws','terraform','ansible','jenkins','monitoring','nginx'],
        'nice': ['helm','prometheus','grafana','elk','python']
    },
    'Cloud Engineer': {
        'required': ['aws','azure','gcp','docker','kubernetes','linux'],
        'preferred': ['terraform','networking','security','iam','serverless','cicd'],
        'nice': ['helm','monitoring','python','ansible']
    },
    'Mobile Developer': {
        'required': ['android','ios','react native','flutter','javascript','git'],
        'preferred': ['kotlin','swift','firebase','rest api','ui/ux'],
        'nice': ['redux','typescript','graphql','ci/cd']
    },
    'Data Engineer': {
        'required': ['python','sql','etl','spark','hadoop','data pipeline'],
        'preferred': ['airflow','kafka','bigquery','aws','databricks','snowflake'],
        'nice': ['dbt','terraform','kubernetes','docker']
    },
    'Cybersecurity Engineer': {
        'required': ['networking','linux','security','python','penetration testing','owasp'],
        'preferred': ['ethical hacking','ssl','encryption','firewall','authentication','jwt'],
        'nice': ['docker','kubernetes','siem','forensics','bash']
    },
    'Software Engineer': {
        'required': ['python','javascript','data structures','algorithms','git','oop'],
        'preferred': ['system design','sql','rest api','docker','testing'],
        'nice': ['cloud','microservices','ci/cd','typescript']
    },
    'UI/UX Designer': {
        'required': ['figma','sketch','adobe xd','ui design','ux research','prototyping'],
        'preferred': ['user testing','wireframing','html','css','design systems'],
        'nice': ['after effects','illustration','photoshop','accessibility']
    }
}

CATEGORIES = {
    'Programming Languages': ['python','java','javascript','typescript','c++','c#','c','go','kotlin','swift','php','ruby','rust','scala','r'],
    'Frontend': ['react','angular','vue','html','css','nextjs','svelte','jquery','bootstrap','tailwind'],
    'Backend': ['node.js','express','django','flask','fastapi','spring','laravel','graphql','rest api'],
    'Database': ['sql','mysql','postgresql','mongodb','redis','firebase','elasticsearch','dynamodb'],
    'Cloud & DevOps': ['aws','azure','gcp','docker','kubernetes','terraform','ci/cd','jenkins','linux'],
    'Data Science & ML': ['machine learning','deep learning','tensorflow','pytorch','pandas','numpy','nlp'],
    'Mobile': ['android','ios','react native','flutter','kotlin','swift'],
    'Testing': ['jest','selenium','pytest','cypress','tdd','unit testing'],
    'Soft Skills': ['communication','leadership','teamwork','problem solving','analytical','adaptability'],
    'Tools': ['git','jira','figma','postman','vscode','tableau','power bi']
}
