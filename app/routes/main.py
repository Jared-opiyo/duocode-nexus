from flask import Blueprint, render_template, abort

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
    return render_template("index.html")

@main_bp.route("/about")
def about():
    return render_template("about.html")

@main_bp.route("/services")
def services():
    return render_template("services.html")

@main_bp.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@main_bp.route("/contact")
def contact():
    return render_template("contact.html")


# Individual project case studies
PROJECTS = {'barracuda-resort': {'title': 'Barracuda Resort', 'logo': 'images/barracuda-logo.png', 'number': '01', 'category': 'Hospitality / Web Development', 'location': 'Kochia Olare, Rangwe, Homa Bay, Kenya', 'summary': "A digital hospitality experience bringing the resort's online presence and accommodation functionality together.", 'overview': 'Barracuda Resort is a hospitality website project designed to give the resort a clear and welcoming digital presence while supporting accommodation-related enquiries and operations.', 'context': 'The project serves a resort based in Kochia Olare, Rangwe, Homa Bay. Its website provides an online point of reference for visitors exploring the property and its accommodation offering.', 'focus': 'The project brings together public-facing resort information and accommodation booking and management functionality.', 'approach': ['Present the resort through a dedicated hospitality website.', 'Organise accommodation information for prospective guests.', 'Bring booking-related and management functionality into the wider digital platform.'], 'highlights': ['Public-facing resort website', 'Accommodation booking functionality', 'Accommodation management functionality'], 'live_url': 'https://barracudaresort.co.ke/'}, 'bespoke-caskets': {'title': 'Bespoke Caskets', 'logo': 'images/bespoke logo.jpeg', 'number': '02', 'category': 'Business / E-commerce', 'location': 'Kenya', 'summary': 'A business website and digital product presentation platform supporting product discovery and customer enquiries.', 'overview': 'Bespoke Caskets is a business website project for Casket and Coffin Consultants. The digital platform gives the business an online presence through which visitors can explore its offering and make enquiries.', 'context': 'The project focuses on presenting the business and its products clearly, while providing customers with a digital route to make contact.', 'focus': 'The website combines business information, product presentation and customer enquiry pathways.', 'approach': ['Establish a clear digital identity for the business.', 'Present products in an organised and accessible way.', 'Make customer enquiries and contact information easy to find.'], 'highlights': ['Business website', 'Digital product presentation', 'Customer enquiry pathways'], 'live_url': 'https://bespokecasketske.com/'}, 'acacia-ridge-schools': {'title': 'Acacia Ridge Schools', 'number': '03', 'category': 'Education / Institutional Website', 'location': 'Kenya', 'summary': "An institutional digital presence communicating a school's identity and educational offering.", 'overview': 'Acacia Ridge Schools is an education-sector website project focused on presenting the institution and its educational offering through a dedicated online presence.', 'context': 'Schools need a clear way to introduce their identity, communicate relevant information and help families discover what the institution offers.', 'focus': 'The project centres on institutional presentation and making school information accessible to online visitors.', 'approach': ['Create a dedicated online presence for the institution.', 'Organise school information into an accessible website experience.', "Communicate the school's identity and educational offering."], 'highlights': ['Institutional website', 'School information presentation', 'Education-focused digital presence'], 'live_url': 'https://acaciaridgeschools.com/'}, 'mkurugenzi': {'title': 'Mkurugenzi', 'number': '04', 'category': 'Fashion / E-commerce', 'location': 'Kenya', 'summary': 'A fashion e-commerce collaboration developed through a digital partnership.', 'overview': 'Mkurugenzi is a fashion e-commerce collaboration focused on presenting fashion products through an online shopping experience.', 'context': 'The project sits within the fashion and digital commerce space, where product presentation and a straightforward browsing experience are important parts of the online customer journey.', 'focus': 'The work centres on fashion product presentation and the digital shopping experience.', 'approach': ['Build a digital shopping presence for a fashion brand.', 'Give product presentation a central role in the experience.', 'Support the discovery of fashion products online.'], 'highlights': ['Fashion-focused e-commerce', 'Online product presentation', 'Digital shopping experience'], 'live_url': 'https://mkurugenzi.ke/'}, 'lizola-fashion': {'title': 'Lizola Fashion', 'number': '05', 'category': 'Fashion / E-commerce', 'location': 'Project concept', 'summary': 'A fashion e-commerce project focused on presenting products through a digital shopping experience.', 'overview': 'Lizola Fashion is a fashion e-commerce project centred on bringing fashion product presentation into a digital shopping environment.', 'context': 'The project explores how a fashion offering can be presented online, giving visitors a digital place to discover products and engage with the brand.', 'focus': 'Its central focus is the relationship between fashion presentation, product discovery and online shopping.', 'approach': ['Develop a digital direction suited to a fashion-focused offering.', 'Prioritise product presentation and browsing.', 'Shape the experience around online product discovery.'], 'highlights': ['Fashion e-commerce concept', 'Product presentation', 'Digital shopping experience'], 'live_url': None}, 'burhani-engineers': {'title': 'Burhani Engineers', 'number': '06', 'category': 'Engineering / Corporate Website', 'location': 'Project concept', 'summary': 'A corporate digital presence for communicating engineering services and business identity.', 'overview': 'Burhani Engineers is an engineering-sector website project focused on communicating a business identity and presenting engineering services through a corporate digital presence.', 'context': 'A dedicated business website provides an online reference point where visitors can learn about a company and understand the services it communicates.', 'focus': 'The project focuses on corporate presentation, service communication and a clear business identity.', 'approach': ['Establish a corporate digital presence.', 'Give engineering services a clear presentation structure.', 'Communicate the business identity through the website.'], 'highlights': ['Corporate website direction', 'Engineering service presentation', 'Business identity communication'], 'live_url': None}, 'kings-queens-academy': {'title': 'Kings & Queens Academy', 'logo': 'images/kings-queens-academy-logo.png', 'number': '07', 'category': 'Education / School Website', 'location': 'Mwihoko, Ruiru, Kiambu County, Kenya', 'summary': 'An ongoing school website development project presenting the institution, its programmes and school life.', 'overview': 'Kings & Queens Academy is an ongoing website development project for a mixed day and boarding school in Mwihoko, Ruiru, Kiambu County.', 'context': 'The school serves learners across early years and junior school levels. Its digital presence provides a way to introduce the institution, communicate its educational programmes and share information with families.', 'focus': "The project brings together the school's identity, educational information, admissions content and school-life updates in one website.", 'approach': ["Present the academy's identity and motto, Born to Excel.", 'Organise information about learning programmes and school life.', 'Provide dedicated pathways for admissions and school enquiries.', "Support the school's continuing digital communication."], 'highlights': ['School and institutional website', 'Educational programme information', 'Admissions information', 'School news and gallery content', 'Day and boarding information'], 'live_url': 'https://kingsandqueensacademy.sc.ke/'}}




# Project-specific case-study process analysis
PROCESS_ANALYSIS = {'barracuda-resort': [{'stage': '01',
                       'label': 'THE CHALLENGE',
                       'title': 'Bring the resort online.',
                       'detail': 'Prospective guests need a clear place to discover the resort, understand '
                                 'its accommodation and explore how to make a booking.'},
                      {'stage': '02',
                       'label': 'THE STRATEGY',
                       'title': 'Connect guest discovery with operations.',
                       'detail': 'Structure the experience around two connected needs: presenting '
                                 'accommodation to visitors and supporting booking-related management.'},
                      {'stage': '03',
                       'label': 'THE SOLUTION',
                       'title': 'A hospitality-focused digital platform.',
                       'detail': 'Bring the public-facing resort website, accommodation booking '
                                 'functionality and accommodation management functionality into one wider '
                                 'platform.'},
                      {'stage': '04',
                       'label': 'THE VALUE',
                       'title': 'A more connected guest journey.',
                       'detail': 'Establish a digital point of reference for the resort while creating a '
                                 'structured foundation for accommodation discovery, bookings and '
                                 'management.'}],
 'bespoke-caskets': [{'stage': '01',
                      'label': 'THE CHALLENGE',
                      'title': 'Present a specialist business clearly.',
                      'detail': 'Customers need to understand the business, explore its product offering and '
                                'find a straightforward way to make contact.'},
                     {'stage': '02',
                      'label': 'THE STRATEGY',
                      'title': 'Make product discovery central.',
                      'detail': 'Organise the digital experience around the business identity, product '
                                'presentation and accessible customer enquiry pathways.'},
                     {'stage': '03',
                      'label': 'THE SOLUTION',
                      'title': 'A business and product platform.',
                      'detail': 'Combine business information, digital product presentation and clear '
                                'contact routes in one dedicated website.'},
                     {'stage': '04',
                      'label': 'THE VALUE',
                      'title': 'A clearer route from discovery to enquiry.',
                      'detail': 'Give prospective customers an accessible place to learn about the business, '
                                'review its offering and take the next step towards an enquiry.'}],
 'acacia-ridge-schools': [{'stage': '01',
                           'label': 'THE CHALLENGE',
                           'title': 'Make the school easier to understand.',
                           'detail': 'Families exploring a school need accessible information about its '
                                     'identity, educational offering and institutional direction.'},
                          {'stage': '02',
                           'label': 'THE STRATEGY',
                           'title': 'Organise information around families.',
                           'detail': 'Prioritise institutional identity and structure school information so '
                                     'visitors can understand the offering without navigating an unclear '
                                     'presentation.'},
                          {'stage': '03',
                           'label': 'THE SOLUTION',
                           'title': 'An education-focused website.',
                           'detail': 'Develop a dedicated digital presence centred on school identity, '
                                     'educational information and accessible institutional communication.'},
                          {'stage': '04',
                           'label': 'THE VALUE',
                           'title': 'A more accessible school presence.',
                           'detail': 'Provide families and other visitors with a central online reference '
                                     'point for discovering the institution and its educational offering.'}],
 'mkurugenzi': [{'stage': '01',
                 'label': 'THE CHALLENGE',
                 'title': 'Translate fashion into a digital experience.',
                 'detail': 'An online fashion offering needs to communicate its identity while making '
                           'products easy for visitors to discover.'},
                {'stage': '02',
                 'label': 'THE STRATEGY',
                 'title': 'Put the products at the centre.',
                 'detail': 'Shape the experience around fashion presentation, product discovery and a '
                           'straightforward online shopping journey.'},
                {'stage': '03',
                 'label': 'THE SOLUTION',
                 'title': 'A fashion-focused e-commerce experience.',
                 'detail': "Bring the brand's digital shopping presence and product presentation together in "
                           'an online commerce experience.'},
                {'stage': '04',
                 'label': 'THE VALUE',
                 'title': 'A digital route to product discovery.',
                 'detail': 'Give visitors an online environment in which to explore the fashion offering and '
                           'engage with products.'}],
 'lizola-fashion': [{'stage': '01',
                     'label': 'THE CHALLENGE',
                     'title': 'Define an online fashion presence.',
                     'detail': 'The concept needs a digital direction that can introduce a fashion offering '
                               'and give product discovery a clear structure.'},
                    {'stage': '02',
                     'label': 'THE STRATEGY',
                     'title': 'Build around visual product discovery.',
                     'detail': 'Prioritise the relationship between brand presentation, product browsing and '
                               'the expectations of an online fashion experience.'},
                    {'stage': '03',
                     'label': 'THE SOLUTION',
                     'title': 'A proposed fashion commerce direction.',
                     'detail': 'Shape a digital shopping concept around fashion presentation, organised '
                               'product discovery and an online customer journey.'},
                    {'stage': '04',
                     'label': 'THE VALUE',
                     'title': 'A foundation for digital commerce.',
                     'detail': 'Establish a considered direction for presenting fashion products online. '
                               'This describes the project concept, not verified business results.'}],
 'burhani-engineers': [{'stage': '01',
                        'label': 'THE CHALLENGE',
                        'title': 'Communicate engineering services clearly.',
                        'detail': "Visitors need to understand a company's identity and the engineering "
                                  'services it presents before deciding how to engage.'},
                       {'stage': '02',
                        'label': 'THE STRATEGY',
                        'title': 'Structure the experience around services.',
                        'detail': 'Use a clear corporate presentation that gives business identity and '
                                  'service communication distinct, understandable roles.'},
                       {'stage': '03',
                        'label': 'THE SOLUTION',
                        'title': 'A proposed corporate website direction.',
                        'detail': 'Develop a digital concept centred on company presentation, engineering '
                                  'service information and a coherent business identity.'},
                       {'stage': '04',
                        'label': 'THE VALUE',
                        'title': 'A clearer foundation for communication.',
                        'detail': 'Define how an engineering business can introduce itself and explain its '
                                  'services online. This represents the project concept, not measured '
                                  'outcomes.'}],
 'kings-queens-academy': [{'stage': '01',
                           'label': 'THE CHALLENGE',
                           'title': 'Bring school information together.',
                           'detail': 'Families need to understand the academy, its learning programmes, '
                                     'admissions, day and boarding arrangements, and school life.'},
                          {'stage': '02',
                           'label': 'THE STRATEGY',
                           'title': 'Organise the experience around families.',
                           'detail': "Connect the school's identity and educational information with clear "
                                     'admissions pathways and continuing school communication.'},
                          {'stage': '03',
                           'label': 'THE SOLUTION',
                           'title': 'A connected school website.',
                           'detail': "Develop a digital platform bringing together the academy's identity, "
                                     'academic information, admissions content, news, gallery and day and '
                                     'boarding information.'},
                          {'stage': '04',
                           'label': 'THE VALUE',
                           'title': 'A growing digital communication foundation.',
                           'detail': 'Give families a central place to explore the school and access '
                                     "relevant information, while supporting the academy's continuing "
                                     'digital development.'}]}

@main_bp.route("/portfolio/<slug>")
def case_study(slug):
    project = PROJECTS.get(slug)
    if project is None:
        abort(404)

    return render_template(
        "case_study.html",
        project=project,
        slug=slug,
        process=PROCESS_ANALYSIS[slug]
    )
