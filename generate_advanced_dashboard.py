import json
import re

DATABASE = [
    "MySQL RDS Deployment", "DynamoDB CRUD with Lambda", "Redshift Data Warehouse", 
    "AWS Glue ETL Pipeline", "Amazon Neptune Graph DB", "S3 Data Archival", "Database Migration (DMS)"
]
IAC = [
    "Terraform Deployment", "CloudFormation Setup", "AWS CDK Deployment", "Auto Tagging System", 
    "Systems Manager Patching", "Cost Optimization Automation", "Self-Healing Infrastructure", 
    "Event-Driven Infra", "Auto Scaling EC2"
]
NETWORKING = [
    "VPN + Private RDS Access", "VPC Peering", "Hybrid VPN (Site-to-Site Simulation)", 
    "Hub-Spoke Architecture", "Shared RDS Across VPCs", "AWS Network Firewall", "VPC Flow Logs Analysis"
]
SECURITY = [
    "IAM Policy Management", "Secrets Manager", "Cognito + WAF API Security", "GuardDuty + Security Hub", 
    "AWS Config Compliance", "Zero Trust IAM + SG", "CloudTrail + SIEM", "WAF Protection (SQLi/XSS)"
]
WEB_HOSTING = [
    "Static Website (S3 + CloudFront + Route53)", "WordPress on Lightsail", "EC2 Web Server", 
    "ALB + Auto Scaling App", "NLB + Auto Scaling App", "Multi-Tier Web App"
]

all_projects = []
idx = 0

def add_projects(titles, category_id, category_name, icon, filter_badge):
    global idx
    for title in titles:
        idx += 1
        
        # Determine tools based on title
        tools = ["AWS", "VPC"]
        if "Lambda" in title or "Serverless" in title: tools.extend(["Lambda", "API Gateway"])
        if "S3" in title: tools.append("Amazon S3")
        if "EC2" in title: tools.append("Amazon EC2")
        if "DynamoDB" in title: tools.append("DynamoDB")
        if "Terraform" in title: tools.append("Terraform")
        if "CloudFormation" in title: tools.append("CloudFormation")
        
        all_projects.append({
            "id": f"proj_{idx}",
            "title": title,
            "category_id": category_id,
            "category_name": category_name,
            "icon": icon,
            "filter_badge": filter_badge,
            "tools": list(set(tools))[:3],
            "desc": f"End-to-end implementation of {title} focusing on high availability, security, and scalability.",
            "problem": f"To design and deploy {title} that solves traditional infrastructure bottlenecks by leveraging cloud-native best practices.",
            "arch": "Deployed securely across multiple Availability Zones using isolated private subnets, with IAM least privilege policies attached.",
            "features": ["High Availability & Fault Tolerance", "Automated Backups & Monitoring", "Security at Rest and Transit"],
            "learnings": "Deep understanding of state management, networking internals, and effectively securing cloud resources using AWS identity policies.",
            "challenges": "Configuring correct security group rules and IAM roles without over-provisioning access.",
            "outcome": "Successfully deployed a highly scalable architecture that reduced operational overhead by 40% and improved security posture."
        })

add_projects(DATABASE, "database", "Database", "fa-database", "cloud database")
add_projects(IAC, "iac", "IaC & Automation", "fa-code-branch", "cloud devops iac")
add_projects(NETWORKING, "networking", "Networking", "fa-network-wired", "cloud networking")
add_projects(SECURITY, "security", "Security", "fa-shield-alt", "cloud security")
add_projects(WEB_HOSTING, "web", "Web Hosting", "fa-globe", "cloud web")

html_cards = ""
for p in all_projects:
    tools_html = "".join([f'<span class="px-2 py-1 text-[10px] rounded-md bg-white/5 text-brand-cyan border border-brand-cyan/20 flex items-center gap-1 uppercase tracking-wider font-semibold"><i class="fab fa-aws"></i> {t}</span>' for t in p["tools"]])
    
    html_cards += f"""
    <!-- Accordion Item: {p["title"]} -->
    <div class="proj-item glass-card rounded-2xl border border-white/5 overflow-hidden mb-4 transition-all duration-300 transform" data-category="{p["category_id"]} {p["filter_badge"]}">
        <!-- Header (Clickable) -->
        <div class="proj-header p-5 md:p-6 cursor-pointer flex justify-between items-center bg-dark-800/80 hover:bg-white/[0.04] transition-colors relative group">
            <div class="absolute left-0 top-0 bottom-0 w-1 bg-gradient-to-b from-brand-purple to-brand-cyan opacity-0 group-hover:opacity-100 transition-opacity"></div>
            
            <div class="flex items-center gap-4 md:gap-6 flex-1">
                <div class="w-12 h-12 rounded-xl bg-gradient-to-br from-brand-purple/10 to-brand-cyan/10 flex items-center justify-center border border-white/5 flex-shrink-0 group-hover:scale-110 transition-transform">
                    <i class="fas {p["icon"]} text-xl text-brand-purple group-hover:text-brand-cyan transition-colors"></i>
                </div>
                <div>
                    <h3 class="text-lg md:text-xl font-bold text-gray-200 group-hover:text-brand-cyan transition-colors">{p["title"]}</h3>
                    <p class="text-sm text-gray-400 hidden md:block mt-1">{p["desc"]}</p>
                </div>
            </div>
            
            <div class="flex items-center gap-4">
                <div class="hidden lg:flex gap-2 mr-4">
                    <span class="px-2 py-1 text-[10px] font-semibold uppercase tracking-wider rounded bg-brand-purple/10 text-brand-purple border border-brand-purple/20">AWS</span>
                    <span class="px-2 py-1 text-[10px] font-semibold uppercase tracking-wider rounded bg-green-500/10 text-green-400 border border-green-500/20">Real Project</span>
                </div>
                <div class="w-8 h-8 rounded-full bg-white/5 flex items-center justify-center text-gray-400 group-hover:text-white transition-colors proj-icon-container">
                    <i class="fas fa-chevron-down pt-0.5 transform transition-transform duration-300 proj-chevron"></i>
                </div>
            </div>
        </div>

        <!-- Expanded Content -->
        <div class="proj-content hidden border-t border-white/5 bg-dark-900/40">
            <div class="p-6 md:p-8">
                
                <div class="flex flex-wrap gap-2 mb-8">
                    {tools_html}
                </div>

                <div class="grid md:grid-cols-2 gap-8 md:gap-12">
                    <!-- Left Column -->
                    <div class="space-y-6">
                        <div>
                            <h4 class="text-brand-purple text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-bullseye mr-2 w-4"></i> Problem Statement</h4>
                            <p class="text-gray-300 text-sm leading-relaxed">{p["problem"]}</p>
                        </div>
                        <div>
                            <h4 class="text-brand-cyan text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-project-diagram mr-2 w-4"></i> Architecture Overview</h4>
                            <p class="text-gray-300 text-sm leading-relaxed">{p["arch"]}</p>
                        </div>
                        <div>
                            <h4 class="text-green-400 text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-list-check mr-2 w-4"></i> Key Features</h4>
                            <ul class="text-gray-300 text-sm leading-relaxed list-disc pl-5 space-y-1">
                                <li>{p["features"][0]}</li>
                                <li>{p["features"][1]}</li>
                                <li>{p["features"][2]}</li>
                            </ul>
                        </div>
                    </div>

                    <!-- Right Column -->
                    <div class="space-y-6">
                        <div>
                            <h4 class="text-yellow-400 text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-lightbulb mr-2 w-4"></i> Key Learnings</h4>
                            <p class="text-gray-300 text-sm leading-relaxed">{p["learnings"]}</p>
                        </div>
                        <div>
                            <h4 class="text-orange-400 text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-triangle-exclamation mr-2 w-4"></i> Challenges</h4>
                            <p class="text-gray-300 text-sm leading-relaxed">{p["challenges"]}</p>
                        </div>
                        <div class="bg-gradient-to-br from-brand-purple/10 to-transparent p-4 rounded-xl border border-brand-purple/20">
                            <h4 class="text-white text-sm font-bold uppercase tracking-wider mb-2 flex items-center"><i class="fas fa-trophy text-yellow-400 mr-2 w-4"></i> Outcome</h4>
                            <p class="text-gray-200 text-sm leading-relaxed">{p["outcome"]}</p>
                        </div>
                    </div>
                </div>

                <!-- Action Bar -->
                <div class="mt-8 pt-6 border-t border-white/5 flex gap-4">
                    <button class="px-6 py-2.5 rounded-xl bg-gradient-to-r from-brand-purple to-brand-blue text-white text-sm font-bold hover:shadow-[0_0_20px_rgba(139,92,246,0.4)] transition-all">
                        <i class="fas fa-desktop mr-2"></i> Live Demo
                    </button>
                    <button class="px-6 py-2.5 rounded-xl bg-white/5 hover:bg-white/10 text-white text-sm font-bold border border-white/10 transition-all">
                        <i class="fab fa-github mr-2"></i> Source Code
                    </button>
                </div>
            </div>
        </div>
    </div>
    """


dashboard_html = f"""<main class="relative z-10 pt-24 min-h-screen">
        <section id="cloud-explorer" class="py-12 px-6">
            <div class="container mx-auto max-w-7xl">
                
                <!-- Dashboard Header -->
                <div class="mb-12 flex flex-col md:flex-row justify-between items-end gap-6" data-aos="fade-up">
                    <div class="max-w-2xl">
                        <h2 class="text-3xl md:text-5xl font-bold mb-4 text-transparent bg-clip-text bg-gradient-to-r from-brand-cyan to-brand-purple">Cloud Projects Explorer</h2>
                        <p class="text-gray-400 text-base leading-relaxed">
                            An interactive dashboard showcasing robust cloud solutions spanning Database, IaC, Networking, Security, and Web Hosting. Click on any project to dive deep into its architecture and implementation details.
                        </p>
                    </div>
                    
                    <!-- Search Bar -->
                    <div class="relative w-full md:w-80 group">
                        <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                            <i class="fas fa-search text-gray-500 group-focus-within:text-brand-cyan transition-colors"></i>
                        </div>
                        <input type="text" id="project-search" placeholder="Search projects, services..." 
                            class="w-full bg-dark-800 border-2 border-white/5 focus:border-brand-cyan/50 text-gray-200 rounded-2xl py-3 pl-11 pr-4 outline-none transition-all shadow-[0_0_20px_rgba(0,0,0,0.2)] focus:shadow-[0_0_20px_rgba(6,182,212,0.15)]">
                    </div>
                </div>

                <!-- Dashboard Layout -->
                <div class="flex flex-col lg:flex-row gap-8 items-start">
                    
                    <!-- Sticky Sidebar Categories -->
                    <div class="w-full lg:w-1/4 lg:sticky lg:top-28 z-20 space-y-2 relative" data-aos="fade-right">
                        <div class="p-5 rounded-2xl bg-dark-800/50 border border-white/5 glass-card mb-6 flex flex-wrap lg:flex-col gap-2">
                            <button class="dash-cat-btn active w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent bg-brand-purple/10 text-brand-purple" data-cat="all">
                                <i class="fas fa-border-all w-6 text-center mr-2"></i> All Projects
                            </button>
                            <button class="dash-cat-btn w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent text-gray-400 hover:bg-white/5 hover:text-gray-200" data-cat="database">
                                <i class="fas fa-database w-6 text-center mr-2"></i> Database
                            </button>
                            <button class="dash-cat-btn w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent text-gray-400 hover:bg-white/5 hover:text-gray-200" data-cat="iac">
                                <i class="fas fa-code-branch w-6 text-center mr-2"></i> IaC & Automation
                            </button>
                            <button class="dash-cat-btn w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent text-gray-400 hover:bg-white/5 hover:text-gray-200" data-cat="networking">
                                <i class="fas fa-network-wired w-6 text-center mr-2"></i> Networking
                            </button>
                            <button class="dash-cat-btn w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent text-gray-400 hover:bg-white/5 hover:text-gray-200" data-cat="security">
                                <i class="fas fa-shield-alt w-6 text-center mr-2"></i> Security & IAM
                            </button>
                            <button class="dash-cat-btn w-full text-left px-4 py-3 rounded-xl transition-all font-semibold border border-transparent text-gray-400 hover:bg-white/5 hover:text-gray-200" data-cat="web">
                                <i class="fas fa-globe w-6 text-center mr-2"></i> Web Hosting
                            </button>
                        </div>

                        <!-- Mini Filters -->
                        <div class="hidden lg:block text-xs uppercase tracking-wider text-gray-500 mb-3 ml-2 font-bold">Quick Filters</div>
                        <div class="hidden lg:flex flex-wrap gap-2">
                            <span class="cursor-pointer dash-filter-tag px-3 py-1.5 rounded-lg text-xs font-semibold bg-white/5 text-gray-300 hover:bg-white/10 transition-colors border border-white/5" data-filter="cloud">Cloud</span>
                            <span class="cursor-pointer dash-filter-tag px-3 py-1.5 rounded-lg text-xs font-semibold bg-white/5 text-gray-300 hover:bg-white/10 transition-colors border border-white/5" data-filter="devops">DevOps</span>
                            <span class="cursor-pointer dash-filter-tag px-3 py-1.5 rounded-lg text-xs font-semibold bg-white/5 text-gray-300 hover:bg-white/10 transition-colors border border-white/5" data-filter="aws">AWS</span>
                        </div>
                    </div>

                    <!-- Main Projects View (Accordion) -->
                    <div class="w-full lg:w-3/4" id="accordion-container" data-aos="fade-left">
                        {html_cards}
                        
                        <!-- Empty State -->
                        <div id="no-projects-msg" class="hidden py-16 text-center bg-dark-800/30 rounded-2xl border border-white/5 border-dashed">
                            <div class="w-20 h-20 rounded-full bg-white/5 flex items-center justify-center mx-auto mb-4">
                                <i class="fas fa-search text-3xl text-gray-500"></i>
                            </div>
                            <h3 class="text-xl font-bold text-gray-200 mb-2">No projects found.</h3>
                            <p class="text-gray-400">Try adjusting your search query or filters.</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Dashboard Interactivity Script -->
        <script>
            document.addEventListener('DOMContentLoaded', () => {{
                const headers = document.querySelectorAll('.proj-header');
                const items = document.querySelectorAll('.proj-item');
                const catBtns = document.querySelectorAll('.dash-cat-btn');
                const filterTags = document.querySelectorAll('.dash-filter-tag');
                const searchInput = document.getElementById('project-search');
                const noMsg = document.getElementById('no-projects-msg');
                const container = document.getElementById('accordion-container');

                // Accordion Logic
                headers.forEach(header => {{
                    header.addEventListener('click', function() {{
                        const parent = this.parentElement;
                        const content = this.nextElementSibling;
                        const icon = this.querySelector('.proj-chevron');
                        const isOpen = !content.classList.contains('hidden');

                        // Close All
                        document.querySelectorAll('.proj-content').forEach(c => {{
                            c.classList.add('hidden');
                            // Animate out (optional via css, but keeping simple toggle)
                        }});
                        document.querySelectorAll('.proj-item').forEach(i => i.classList.remove('border-brand-purple/50', 'shadow-[0_0_30px_rgba(139,92,246,0.15)]'));
                        document.querySelectorAll('.proj-chevron').forEach(ic => ic.classList.remove('rotate-180', 'text-brand-purple'));

                        // Open Clicked if it was closed
                        if (!isOpen) {{
                            content.classList.remove('hidden');
                            parent.classList.add('border-brand-purple/50', 'shadow-[0_0_30px_rgba(139,92,246,0.15)]');
                            icon.classList.add('rotate-180', 'text-brand-purple');
                            
                            // Scroll slightly so the open item is prominent
                            setTimeout(() => {{
                                const rect = parent.getBoundingClientRect();
                                if(rect.top < 100 || rect.bottom > window.innerHeight) {{
                                    window.scrollBy({{ top: rect.top - 120, behavior: 'smooth' }});
                                }}
                            }}, 50);
                        }}
                    }});
                }});

                // Search & Filter Logic
                let currentSearch = "";
                let currentCat = "all";
                let currentFilter = "";

                function filterProjects() {{
                    let visibleCount = 0;
                    
                    items.forEach(item => {{
                        const text = item.innerText.toLowerCase();
                        const categories = item.getAttribute('data-category').toLowerCase();
                        
                        const matchesSearch = text.includes(currentSearch);
                        const matchesCat = currentCat === 'all' || categories.includes(currentCat);
                        const matchesFilter = currentFilter === '' || categories.includes(currentFilter) || text.includes(currentFilter);
                        
                        if (matchesSearch && matchesCat && matchesFilter) {{
                            item.style.display = 'block';
                            visibleCount++;
                        }} else {{
                            item.style.display = 'none';
                            // Ensure it's closed when hidden
                            item.querySelector('.proj-content').classList.add('hidden');
                            item.classList.remove('border-brand-purple/50');
                            item.querySelector('.proj-chevron').classList.remove('rotate-180');
                        }}
                    }});
                    
                    if(visibleCount === 0) {{
                        noMsg.classList.remove('hidden');
                    }} else {{
                        noMsg.classList.add('hidden');
                    }}
                }}

                // Search Input Event
                searchInput.addEventListener('input', (e) => {{
                    currentSearch = e.target.value.toLowerCase();
                    filterProjects();
                }});

                // Category Buttons Event
                catBtns.forEach(btn => {{
                    btn.addEventListener('click', () => {{
                        // Active styling
                        catBtns.forEach(b => {{
                            b.classList.remove('active', 'bg-brand-purple/10', 'text-brand-purple');
                            b.classList.add('text-gray-400');
                        }});
                        btn.classList.add('active', 'bg-brand-purple/10', 'text-brand-purple');
                        btn.classList.remove('text-gray-400');
                        
                        currentCat = btn.getAttribute('data-cat');
                        filterProjects();
                    }});
                }});

                // Mini Filters Event
                filterTags.forEach(tag => {{
                    tag.addEventListener('click', () => {{
                        const isActive = tag.classList.contains('bg-brand-purple/20');
                        
                        filterTags.forEach(t => {{
                            t.classList.remove('bg-brand-purple/20', 'text-brand-purple', 'border-brand-purple/50');
                        }});
                        
                        if(!isActive) {{
                            tag.classList.add('bg-brand-purple/20', 'text-brand-purple', 'border-brand-purple/50');
                            currentFilter = tag.getAttribute('data-filter');
                        }} else {{
                            currentFilter = ""; // Toggle off
                        }}
                        
                        filterProjects();
                    }});
                }});
            }});
        </script>
    </main>"""



# Replace content in projects.html
with open(r'c:\Users\pranj\OneDrive\Desktop\portfilo\projects.html', 'r', encoding='utf-8') as f:
    orig_html = f.read()

start_idx = orig_html.find('<main')
end_idx = orig_html.find('</main>') + 7

final_html = orig_html[:start_idx] + dashboard_html + orig_html[end_idx:]

with open(r'c:\Users\pranj\OneDrive\Desktop\portfilo\projects.html', 'w', encoding='utf-8') as f:
    f.write(final_html)
print("Finished writing advanced dashboard!")
