import json
import os

projects = [
    {"title": "MySQL RDS Deployment", "cat": "Database", "filters": "cloud database", "icon": "fa-database", "color": "blue",
     "tools": ["Amazon RDS", "VPC", "AWS KMS"], "desc": "Highly available MySQL deployment with automated backups.",
     "features": ["Multi-AZ deployment", "Automated 7-day backups", "Encryption at rest via KMS"],
     "arch": "Deployed in private subnets across two AZs with security groups restricting access to the application tier."},
    {"title": "DynamoDB CRUD Operations", "cat": "Database", "filters": "cloud database serverless", "icon": "fa-database", "color": "blue",
     "tools": ["DynamoDB", "AWS Lambda", "API Gateway"], "desc": "Serverless application backend interacting with a NoSQL database.",
     "features": ["On-demand capacity", "RESTful API endpoints", "IAM role-based access"],
     "arch": "API Gateway routes HTTP requests to Lambda functions that perform CRUD operations on DynamoDB."},
    {"title": "Data Warehouse with Redshift", "cat": "Database", "filters": "cloud database data", "icon": "fa-database", "color": "blue",
     "tools": ["Amazon Redshift", "S3", "IAM"], "desc": "Cloud data warehousing solution for large scale analytics.",
     "features": ["Columnar storage", "Data distribution styles", "S3 COPY command integration"],
     "arch": "Redshift cluster in a private VPC querying data loaded directly from secure S3 buckets."},
    {"title": "ETL with AWS Glue", "cat": "Database", "filters": "cloud database data", "icon": "fa-database", "color": "blue",
     "tools": ["AWS Glue", "S3", "Amazon Athena"], "desc": "Serverless ETL pipeline for data preparation and cataloging.",
     "features": ["Automated Data Crawlers", "Serverless Spark execution", "Data Catalog creation"],
     "arch": "Glue crawlers populate the Data Catalog from S3, enabling immediate SQL querying via Athena."},
    {"title": "Graph DB with Amazon Neptune", "cat": "Database", "filters": "cloud database", "icon": "fa-database", "color": "blue",
     "tools": ["Amazon Neptune", "VPC", "Gremlin"], "desc": "Highly connected data querying using a managed graph database.",
     "features": ["High availability", "Graph traversal queries", "VPC isolated"],
     "arch": "Neptune cluster located securely in private subnets accessed via a bastion host or internal EC2 instances."},
    {"title": "Automated S3 Data Archival", "cat": "Database", "filters": "cloud data automation", "icon": "fa-database", "color": "blue",
     "tools": ["Amazon S3", "S3 Glacier", "Lifecycle Rules"], "desc": "Cost-effective data storage management strategy.",
     "features": ["Storage class transitions", "Expiration rules", "Automated prefix filtering"],
     "arch": "S3 Lifecycle policies automatically transition objects older than 30 days to Glacier and delete them after 365 days."},
    {"title": "Automated Database Migration", "cat": "Database", "filters": "cloud database automation", "icon": "fa-database", "color": "blue",
     "tools": ["AWS DMS", "RDS", "Schema Conversion Tool"], "desc": "Zero-downtime migration of an on-premises database to AWS.",
     "features": ["Continuous replication", "Schema conversion", "Validation and testing"],
     "arch": "AWS DMS replication instance synchronizes on-prem source DB changes to the target RDS cluster during cutover."},

    {"title": "Terraform VPC Deployment", "cat": "IaC & Automation", "filters": "cloud devops iac networking", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["Terraform", "VPC", "NAT Gateway"], "desc": "Infrastructure as Code script for a robust multi-tier network.",
     "features": ["Public and private subnets", "Custom route tables", "Idempotent resource creation"],
     "arch": "Terraform plans and applies a VPC configuration featuring multiple AZs for high availability spanning public/private tiers."},
    {"title": "CloudFormation Infrastructure", "cat": "IaC & Automation", "filters": "cloud devops iac", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["CloudFormation", "EC2", "Auto Scaling"], "desc": "Declarative AWS infrastructure provisioning template.",
     "features": ["Stack management", "Parameterization", "Nested stacks capability"],
     "arch": "A single YAML template orchestrates security groups, an application load balancer, and an auto-scaling group."},
    {"title": "AWS CDK Deployment", "cat": "IaC & Automation", "filters": "cloud devops iac serverless", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["AWS CDK", "TypeScript", "Lambda"], "desc": "Code-first cloud infrastructure deployment approach.",
     "features": ["Imperative programming", "Construct libraries", "Synthesizes to CloudFormation"],
     "arch": "A TypeScript project defining AWS resources as class objects, deploying an API Gateway and Lambda integration."},
    {"title": "Automated Resource Tagging", "cat": "IaC & Automation", "filters": "cloud devops automation", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["AWS Lambda", "EventBridge", "CloudTrail"], "desc": "Event-driven architecture to enforce tagging standards.",
     "features": ["Real-time execution", "Cost allocation tags", "Automated compliance"],
     "arch": "EventBridge detects 'RunInstances' API calls via CloudTrail and triggers a Lambda to apply standard tags to new EC2 instances."},
    {"title": "AWS Systems Manager Automation", "cat": "IaC & Automation", "filters": "cloud devops automation", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["Systems Manager", "SSM Documents", "EC2"], "desc": "Automated operational tasks across fleet of EC2 instances.",
     "features": ["Patch management", "Run command execution", "Fleet inventory tracking"],
     "arch": "SSM Agent interacts with Systems Manager to execute predefined automation documents for OS patching and configuration."},
    {"title": "Cost Optimization Automation", "cat": "IaC & Automation", "filters": "cloud devops automation finops", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["AWS Lambda", "EC2", "CloudWatch Events"], "desc": "Serverless script to reduce costs of non-production environments.",
     "features": ["Scheduled stopping/starting", "Tag-based filtering", "Cost savings"],
     "arch": "Lambda function triggered by a cron schedule in CloudWatch Events stops EC2 instances tagged with 'Environment: Dev' outside business hours."},
    {"title": "Self-Healing Infrastructure", "cat": "IaC & Automation", "filters": "cloud devops automation", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["Auto Scaling", "CloudWatch", "EC2"], "desc": "Highly resilient architecture detecting and replacing unhealthy nodes.",
     "features": ["Health checks", "Dynamic scaling policies", "Fault tolerance"],
     "arch": "ASG relies on ELB health checks; if an instance fails, it gets terminated and replaced automatically without manual intervention."},
    {"title": "Event-Driven Infrastructure", "cat": "IaC & Automation", "filters": "cloud devops automation serverless", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["EventBridge", "Amazon SQS", "AWS Lambda"], "desc": "Decoupled asynchronous message processing pipeline.",
     "features": ["Message durability", "Fan-out pattern", "Serverless consumption"],
     "arch": "Events are captured by EventBridge, routed to an SQS queue, and processed asynchronously by decoupled Lambda functions."},
    {"title": "Automated EC2 Scaling", "cat": "IaC & Automation", "filters": "cloud devops automation", "icon": "fa-code-branch", "color": "cyan",
     "tools": ["Auto Scaling Group", "CloudWatch Alarms", "ELB"], "desc": "Elastic application backend responding to traffic loads.",
     "features": ["CPU threshold alarms", "Step scaling", "Load distribution"],
     "arch": "CloudWatch scales out the ASG when average CPU exceeds 70%, distributing new traffic across healthy instances via the ELB."},

    {"title": "Monitor AWS Resources using CloudWatch", "cat": "Monitoring & Logging", "filters": "cloud devops monitoring", "icon": "fa-chart-line", "color": "green",
     "tools": ["Amazon CloudWatch", "Amazon SNS", "EC2"], "desc": "Centralized visibility into AWS resource utilization and health.",
     "features": ["Custom metrics dashboards", "Automated alarms", "Email notifications"],
     "arch": "CloudWatch monitors EC2 metrics and triggers an SNS topic to notify administrators when thresholds are breached."},
    {"title": "Log Analysis using ELK Stack", "cat": "Monitoring & Logging", "filters": "devops monitoring", "icon": "fa-chart-line", "color": "green",
     "tools": ["Elasticsearch", "Logstash", "Kibana"], "desc": "Advanced centralized logging platform deployment.",
     "features": ["Log aggregation", "Dynamic filtering", "Visual dashboards"],
     "arch": "Application logs are shipped to Logstash, indexed in Elasticsearch, and visually analyzed through the Kibana interface."},
    {"title": "Serverless URL Monitoring", "cat": "Monitoring & Logging", "filters": "cloud devops monitoring serverless", "icon": "fa-chart-line", "color": "green",
     "tools": ["AWS Lambda", "CloudWatch Events", "SNS"], "desc": "Automated endpoint health checking script.",
     "features": ["Cron scheduling", "HTTP status validation", "Instant alerts"],
     "arch": "A Lambda function runs every 5 minutes checking a designated URL and sending an SNS alert on non-200 responses."},
    {"title": "Query S3 Logs with Athena", "cat": "Monitoring & Logging", "filters": "cloud monitoring security", "icon": "fa-chart-line", "color": "green",
     "tools": ["Amazon Athena", "CloudTrail Logs", "S3"], "desc": "Serverless querying of API activity and audit logs.",
     "features": ["SQL-based analysis", "No infrastructure management", "Quick incident response"],
     "arch": "CloudTrail continuously delivers logs to S3; Athena creates partitioned tables allowing direct SQL queries over the raw events."},
    {"title": "Application Performance Monitoring", "cat": "Monitoring & Logging", "filters": "cloud devops monitoring", "icon": "fa-chart-line", "color": "green",
     "tools": ["AWS X-Ray", "API Gateway", "Lambda"], "desc": "End-to-end tracing for a distributed microservices architecture.",
     "features": ["Service maps", "Latency bottleneck detection", "Error tracing"],
     "arch": "X-Ray agents instrument application requests, visualizing the request path from client to Lambda to DynamoDB identifying slowdowns."},
    {"title": "Audit & Change Monitoring", "cat": "Monitoring & Logging", "filters": "cloud monitoring security", "icon": "fa-chart-line", "color": "green",
     "tools": ["AWS Config", "CloudTrail", "AWS Organizations"], "desc": "Tracking resource configuration changes across an environment.",
     "features": ["Configuration history", "Compliance tracking", "Resource timeline"],
     "arch": "AWS Config records state history mapping changes to identity logs in CloudTrail for root cause analysis."},
    {"title": "Automated Log Archival", "cat": "Monitoring & Logging", "filters": "cloud monitoring automation", "icon": "fa-chart-line", "color": "green",
     "tools": ["CloudWatch Logs", "Amazon S3", "Kinesis"], "desc": "Streaming log data for long-term retention.",
     "features": ["Real-time streaming", "S3 delivery", "Cost reduction"],
     "arch": "CloudWatch Logs subscription filter sends streams through Kinesis Data Firehose directly into an S3 bucket for archival."},

    {"title": "VPN Server + Private Subnet Setup", "cat": "Networking", "filters": "cloud networking security", "icon": "fa-network-wired", "color": "purple",
     "tools": ["Amazon VPC", "OpenVPN", "EC2"], "desc": "Secure remote access to an isolated AWS cloud environment.",
     "features": ["Encrypted tunneling", "Client IP management", "Private subnet access"],
     "arch": "An OpenVPN server in a public subnet routes authenticated client traffic into isolated private subnets."},
    {"title": "VPC Peering Setup", "cat": "Networking", "filters": "cloud networking", "icon": "fa-network-wired", "color": "purple",
     "tools": ["Amazon VPC", "Route Tables", "Security Groups"], "desc": "Private network connection between two disparate AWS environments.",
     "features": ["Non-overlapping CIDRs", "Route table updates", "Inter-VPC traffic"],
     "arch": "A peering connection links Dev and Prod VPCs; custom route entries allow targeted cross-environment communication."},
    {"title": "Site-to-Site VPN Simulation", "cat": "Networking", "filters": "cloud networking", "icon": "fa-network-wired", "color": "purple",
     "tools": ["VPN Gateway", "Customer Gateway", "IPsec"], "desc": "Hybrid cloud connectivity bridging on-prem to AWS.",
     "features": ["IPsec tunnels", "BGP routing (Optional)", "Redundancy"],
     "arch": "AWS VGW attaches to a VPC connecting to a simulated on-premises Customer Gateway over two encrypted tunnels."},
    {"title": "Hub & Spoke Architecture", "cat": "Networking", "filters": "cloud networking", "icon": "fa-network-wired", "color": "purple",
     "tools": ["Transit Gateway", "Amazon VPC", "Route 53"], "desc": "Centralized, scalable network routing topology.",
     "features": ["Attachment routing", "Simplified peering complexity", "Centralized egress"],
     "arch": "Transit Gateway acts as a central router interconnecting multiple Spoke VPCs to a central Hub VPC containing shared services."},
    {"title": "Private RDS Networking", "cat": "Networking", "filters": "cloud networking database", "icon": "fa-network-wired", "color": "purple",
     "tools": ["Amazon RDS", "Subnet Groups", "VPC"], "desc": "Isolating database infrastructure from public internet access.",
     "features": ["No public IPs", "Strict inbound rules", "Bastion host access"],
     "arch": "RDS instance deployed in a private subnet group. Only instances in the web/app security group can communicate over port 3306."},
    {"title": "AWS Network Firewall Setup", "cat": "Networking", "filters": "cloud networking security", "icon": "fa-network-wired", "color": "purple",
     "tools": ["Network Firewall", "VPC Routing", "Suricata"], "desc": "Deep packet inspection and stateful firewall configuration.",
     "features": ["Domain allow-listing", "Intrusion prevention", "Centralized inspection"],
     "arch": "VPC route tables redirect all internet-bound traffic through the AWS Network Firewall endpoint before reaching the NAT Gateway."},
    {"title": "VPC Flow Logs Analysis", "cat": "Networking", "filters": "cloud networking monitoring", "icon": "fa-network-wired", "color": "purple",
     "tools": ["VPC Flow Logs", "Amazon Athena", "S3"], "desc": "Analyzing accepted/rejected network traffic patterns.",
     "features": ["Troubleshooting connectivity", "Identifying malicious IPs", "Traffic visualization"],
     "arch": "VPC ENI flow logs continuously stream to S3, enabling Athena queries to detect port-scanning and blocked connections."},

    {"title": "Secure AWS Resources using IAM", "cat": "Security & IAM", "filters": "cloud security", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["AWS IAM", "Policies", "MFA"], "desc": "Principle of least privilege implementation across AWS users.",
     "features": ["Custom managed policies", "MFA enforcement", "Group-based access"],
     "arch": "Users are assigned to IAM groups with scoped policies limiting them to explicit actions (e.g., EC2 read-only) with enforced MFA."},
    {"title": "Secure Database Credentials", "cat": "Security & IAM", "filters": "cloud security database", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["AWS Secrets Manager", "Amazon RDS", "KMS"], "desc": "Centralized management of database secrets and rotation.",
     "features": ["Encrypted secrets", "Automated rotation", "Parameter integration"],
     "arch": "Applications retrieve database credentials dynamically from Secrets Manager via API calls rather than hardcoded strings."},
    {"title": "Authentication using IAM Roles", "cat": "Security & IAM", "filters": "cloud security", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["Amazon EC2", "IAM Roles", "Instance Profiles"], "desc": "Secure communication between AWS services without access keys.",
     "features": ["Temporary credentials", "Metadata service", "Seamless integration"],
     "arch": "An EC2 instance assumes an attached IAM role allowing it to upload files to an S3 bucket securely without stored IAM keys."},
    {"title": "Monitor Security Threats", "cat": "Security & IAM", "filters": "cloud security monitoring", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["Amazon GuardDuty", "Security Hub", "EventBridge"], "desc": "Intelligent threat detection and remediation system.",
     "features": ["Machine learning analysis", "Compromised instance detection", "Centralized findings"],
     "arch": "GuardDuty monitors VPC Flow Logs and CloudTrail. High severity findings trigger EventBridge actions to alert via SNS."},
    {"title": "AWS Config Compliance", "cat": "Security & IAM", "filters": "cloud security automation", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["AWS Config", "Lambda", "SNS"], "desc": "Automated compliance checking continuously evaluating resource configurations.",
     "features": ["Managed rules", "Continuous assessment", "Remediation workflows"],
     "arch": "Config flags non-compliant resources (e.g., untagged EC2, unencrypted EBS) and triggers automated Lambda remediation or alerts."},
    {"title": "Enforce Security Rules", "cat": "Security & IAM", "filters": "cloud security", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["Service Control Policies (SCP)", "AWS Organizations"], "desc": "Organizational level guardrails ensuring baseline security.",
     "features": ["Cross-account governance", "Deny-by-default logic", "Region restriction"],
     "arch": "SCPs applied at the Organizational Unit level restrict member accounts from deploying resources outside approved regions."},
    {"title": "CloudTrail Logging Integration", "cat": "Security & IAM", "filters": "cloud security monitoring", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["AWS CloudTrail", "Amazon S3", "IAM"], "desc": "Immutable auditing of all API calls made in the AWS account.",
     "features": ["Log file validation", "Multi-region trails", "S3 object lock"],
     "arch": "CloudTrail records all management events and deposits encrypted logs into a dedicated central S3 bucket for forensic audits."},
    {"title": "Protect Web App using WAF", "cat": "Security & IAM", "filters": "cloud security web", "icon": "fa-shield-alt", "color": "orange",
     "tools": ["AWS WAF", "Application Load Balancer", "CloudFront"], "desc": "Web Application Firewall deployment mitigating common exploits.",
     "features": ["SQLi/XSS mitigation", "Rate limiting", "IP blocklists"],
     "arch": "WAF WebACL associated with an ALB inspects incoming HTTP requests, blocking malicious patterns before they reach the instances."},

    {"title": "Static Website Hosting", "cat": "Web Hosting", "filters": "cloud web serverless", "icon": "fa-globe", "color": "pink",
     "tools": ["Amazon S3", "CloudFront", "Route 53"], "desc": "Highly scalable, serverless portfolio website hosting.",
     "features": ["CDN caching", "Custom domain routing", "SSL/TLS integration"],
     "arch": "S3 bucket configured for web hosting distributes files globally via CloudFront CDN, with Route 53 resolving the custom domain."},
    {"title": "WordPress on AWS Lightsail", "cat": "Web Hosting", "filters": "cloud web", "icon": "fa-globe", "color": "pink",
     "tools": ["Amazon Lightsail", "Route 53", "Bitnami"], "desc": "Rapid deployment of a managed CMS application.",
     "features": ["Pre-configured stacks", "Fixed pricing", "Static IP attachment"],
     "arch": "A WordPress instance provisioned in Lightsail with a static IP configured in Route 53 for seamless traffic routing."},
    {"title": "EC2 Web Server Setup", "cat": "Web Hosting", "filters": "cloud web", "icon": "fa-globe", "color": "pink",
     "tools": ["Amazon EC2", "Apache/Nginx", "User Data"], "desc": "Traditional web application deployment on a virtual machine.",
     "features": ["Bootstrap script initialization", "Security group ingress", "SSH access"],
     "arch": "EC2 instance launched with an initialization script to install Apache/Nginx, serve a basic HTML page, and open HTTP/HTTPS ports."},
    {"title": "ALB-based Scalable App", "cat": "Web Hosting", "filters": "cloud web networking", "icon": "fa-globe", "color": "pink",
     "tools": ["Application Load Balancer", "Target Groups", "EC2"], "desc": "Layer 7 HTTP load balancing distributing web traffic.",
     "features": ["Path-based routing", "Health checks", "SSL termination"],
     "arch": "ALB securely accepts HTTPS requests, terminates SSL, and forwards HTTP traffic to instances in designated Target Groups."},
    {"title": "NLB-based Scalable App", "cat": "Web Hosting", "filters": "cloud web networking", "icon": "fa-globe", "color": "pink",
     "tools": ["Network Load Balancer", "EKS/ECS", "TCP/UDP"], "desc": "Ultra-high performance Layer 4 load balancing.",
     "features": ["Low latency", "Static IP per subnet", "Microservices integration"],
     "arch": "NLB distributes millions of TCP/UDP requests per second across containerized services handling volatile traffic patterns."},
    {"title": "Multi-tier Web App Deployment", "cat": "Web Hosting", "filters": "cloud web database", "icon": "fa-globe", "color": "pink",
     "tools": ["VPC", "EC2", "RDS", "ALB"], "desc": "Complete orchestration of a standard 3-tier application.",
     "features": ["Public web tier", "Private app tier", "Isolated database tier"],
     "arch": "Users hit an ALB in public subnets, querying EC2 app servers in private subnets, which in turn querying RDS."}
]

html_cards = []
for p in projects:
    color_map = {
        "blue": ["brand-blue", "blue-500"],
        "cyan": ["brand-cyan", "cyan-400"],
        "green": ["green-500", "green-400"],
        "purple": ["brand-purple", "purple-400"],
        "orange": ["orange-500", "orange-400"],
        "pink": ["pink-500", "pink-400"]
    }
    c_main, c_text = color_map[p["color"]]
    
    tools_html = ""
    for t in p["tools"]:
        tools_html += f'<span class="px-2 py-1 text-[10px] rounded-md bg-white/5 text-gray-300 border border-white/10 uppercase font-semibold tracking-wider">{t}</span>\n'
    
    features_html = ""
    for f in p["features"]:
        features_html += f'<li>{f}</li>\n'
        
    card = f'''
                    <!-- Project: {p["title"]} -->
                    <div class="proj-card group relative bg-dark-800 rounded-3xl overflow-hidden border border-white/5 hover:border-{c_main}/50 transition-all duration-500 hover:-translate-y-2 h-full flex flex-col glass-card" data-category="{p["filters"]}" data-aos="fade-up">
                        <!-- Glow Effect -->
                        <div class="absolute inset-0 bg-gradient-to-br from-{c_main}/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                        
                        <div class="p-8 flex-grow relative z-10 flex flex-col">
                            <!-- Badges -->
                            <div class="flex flex-wrap gap-2 mb-4">
                                <span class="px-2 py-1 text-[10px] uppercase tracking-wider font-semibold rounded bg-{c_main}/10 text-{c_text} border border-{c_main}/20">AWS Project</span>
                                <span class="px-2 py-1 text-[10px] uppercase tracking-wider font-semibold rounded bg-white/5 text-gray-300 border border-white/10">Hands-on</span>
                            </div>

                            <!-- Category & Title -->
                            <div class="flex items-center gap-2 mb-2">
                                <i class="fas {p["icon"]} text-{c_text} text-sm"></i>
                                <div class="text-xs text-{c_text} font-semibold uppercase tracking-wide">{p["cat"]}</div>
                            </div>
                            <h3 class="text-2xl font-bold text-gray-200 mb-3 group-hover:text-{c_text} transition-colors">{p["title"]}</h3>
                            
                            <!-- Short Description -->
                            <p class="text-gray-400 text-sm leading-relaxed mb-6">
                                {p["desc"]}
                            </p>

                            <!-- Tools Used -->
                            <div class="mb-6 mt-auto">
                                <div class="flex flex-wrap gap-1.5">
                                    {tools_html}
                                </div>
                            </div>

                            <!-- Architecture / Key Features Accordion -->
                            <div class="space-y-2 mb-2">
                                <details class="group/details border border-white/5 rounded-lg bg-dark-900/50 hover:bg-white/5 transition-colors">
                                    <summary class="text-sm text-gray-300 font-medium cursor-pointer flex items-center p-3">
                                        <i class="fas fa-list-ul mr-2 text-{c_text}"></i> Key Features
                                        <i class="fas fa-chevron-down ml-auto group-open/details:rotate-180 transition-transform text-xs text-gray-500"></i>
                                    </summary>
                                    <div class="p-3 pt-0">
                                        <ul class="text-xs text-gray-400 space-y-1.5 pl-5 list-disc">
                                            {features_html}
                                        </ul>
                                    </div>
                                </details>
                                <details class="group/details border border-white/5 rounded-lg bg-dark-900/50 hover:bg-white/5 transition-colors">
                                    <summary class="text-sm text-gray-300 font-medium cursor-pointer flex items-center p-3">
                                        <i class="fas fa-project-diagram mr-2 text-{c_text}"></i> Architecture Overview
                                        <i class="fas fa-chevron-down ml-auto group-open/details:rotate-180 transition-transform text-xs text-gray-500"></i>
                                    </summary>
                                    <div class="p-3 pt-0">
                                        <p class="text-xs text-gray-400 leading-relaxed">
                                            {p["arch"]}
                                        </p>
                                    </div>
                                </details>
                            </div>
                        </div>

                        <!-- Actions -->
                        <div class="p-6 border-t border-white/5 bg-white/[0.02] flex gap-4 relative z-10">
                            <a href="#" class="flex-1 py-2.5 text-center rounded-xl bg-white/5 border border-white/10 text-white text-sm font-semibold hover:bg-{c_main} hover:border-{c_main} transition-all shadow-lg hover:shadow-[0_0_20px_rgba(var(--{c_main}-rgb),0.4)]">
                                View Details &nbsp;<i class="fas fa-arrow-right text-xs"></i>
                            </a>
                            <a href="#" title="GitHub Source" class="w-11 h-11 flex items-center justify-center rounded-xl bg-white/5 text-gray-300 hover:bg-white/10 hover:text-white transition-colors border border-white/10">
                                <i class="fab fa-github text-lg"></i>
                            </a>
                        </div>
                    </div>
    '''
    html_cards.append(card)

# Build logic for replacing projects.html completely
import urllib.request
with open(r'c:\Users\pranj\OneDrive\Desktop\portfilo\projects.html', 'r', encoding='utf-8') as f:
    orig_html = f.read()

# We'll split original at <main ...> and </main>
# and overwrite main completely
start_idx = orig_html.find('<main')
end_idx = orig_html.find('</main>') + 7

new_main = f"""<main class="relative z-10 pt-24 min-h-screen">
        <!-- Projects Section -->
        <section id="projects" class="py-20 px-6">
            <div class="container mx-auto max-w-7xl">
                <div class="text-center max-w-3xl mx-auto mb-16" data-aos="fade-up">
                    <h2 class="text-4xl md:text-5xl font-bold mb-6 text-gray-200">Cloud Projects Directory</h2>
                    <p class="text-gray-400 text-lg leading-relaxed">
                        This section showcases hands-on AWS projects demonstrating my practical knowledge in cloud computing, infrastructure automation, security, and scalable system design.
                    </p>
                </div>

                <!-- Filters -->
                <div class="flex flex-wrap justify-center gap-3 mb-16" data-aos="fade-up" data-aos-delay="100" id="proj-filters">
                    <button class="proj-filter-btn active px-6 py-2.5 rounded-full border border-brand-purple bg-brand-purple text-white transition-all hover:bg-brand-purple/80 text-sm font-semibold shadow-[0_0_15px_rgba(139,92,246,0.4)] tracking-wide" data-filter="all">All Projects</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="cloud">Cloud</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="devops">DevOps & IaC</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="security">Security</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="networking">Networking</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="database">Database</button>
                    <button class="proj-filter-btn px-6 py-2.5 rounded-full border border-white/10 bg-dark-900 text-gray-400 transition-all hover:bg-white/10 hover:text-white text-sm font-semibold tracking-wide" data-filter="web">Web Hosting</button>
                </div>

                <div class="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-3 gap-8" id="proj-grid">
{"".join(html_cards)}
                </div>
            </div>
        </section>
        
        <!-- Filter Script -->
        <script>
            document.addEventListener('DOMContentLoaded', () => {{
                const filterBtns = document.querySelectorAll('.proj-filter-btn');
                const projCards = document.querySelectorAll('.proj-card');

                filterBtns.forEach(btn => {{
                    btn.addEventListener('click', () => {{
                        // Active styling
                        filterBtns.forEach(b => {{
                            b.classList.remove('active', 'border-brand-purple', 'bg-brand-purple', 'text-white', 'shadow-[0_0_15px_rgba(139,92,246,0.4)]');
                            b.classList.add('border-white/10', 'bg-dark-900', 'text-gray-400', 'hover:bg-white/10', 'hover:text-white');
                        }});
                        
                        btn.classList.add('active', 'border-brand-purple', 'bg-brand-purple', 'text-white', 'shadow-[0_0_15px_rgba(139,92,246,0.4)]');
                        btn.classList.remove('border-white/10', 'bg-dark-900', 'text-gray-400', 'hover:bg-white/10', 'hover:text-white');
                        
                        const filterValue = btn.getAttribute('data-filter');
                        
                        projCards.forEach(card => {{
                            const categories = card.getAttribute('data-category').split(' ');
                            
                            if (filterValue === 'all' || categories.includes(filterValue)) {{
                                card.style.display = 'flex';
                                setTimeout(() => {{
                                    card.style.opacity = '1';
                                    card.style.transform = 'scale(1)';
                                }}, 10);
                            }} else {{
                                card.style.opacity = '0';
                                card.style.transform = 'scale(0.95)';
                                setTimeout(() => {{
                                    card.style.display = 'none';
                                }}, 300);
                            }}
                        }});
                    }});
                }});
            }});
        </script>
    </main>"""

final_html = orig_html[:start_idx] + new_main + orig_html[end_idx:]

with open(r'c:\Users\pranj\OneDrive\Desktop\portfilo\projects.html', 'w', encoding='utf-8') as f:
    f.write(final_html)
print("Finished writing projects.html!")
