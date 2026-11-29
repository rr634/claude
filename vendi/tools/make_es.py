"""Usage: python3 tools/make_es.py .   (run from the repository root after editing the English pages)

Build es/index.html and es/probate.html from the English pages.

Every English string is replaced exactly; the script stops if any string is
missing, so the Spanish pages never silently keep English text.
"""
import os, re, sys

ROOT = sys.argv[1]
os.makedirs(os.path.join(ROOT, 'es'), exist_ok=True)

OPT_TYPE = [
    ('Retail / strip center', 'Local comercial'),
    ('Office', 'Oficinas'),
    ('Industrial / warehouse', 'Industrial / almacén'),
    ('Multifamily (5+ units)', 'Multifamiliar (5+ unidades)'),
    ('Mixed-use', 'Uso mixto'),
    ('Land / development site', 'Terreno / desarrollo'),
    ('Hospitality / motel', 'Hotel / motel'),
    ('Other', 'Otro'),
]
OPT_GOAL = [
    ('Sell for cash', 'Vender en efectivo'),
    ('List with a broker', 'Listar con un corredor'),
    ('Compare both', 'Comparar ambas opciones'),
    ('Not sure yet', 'Aún no estoy seguro'),
]

COMMON = [
    ('<html lang="en">', '<html lang="es">'),
    ('Own commercial property in Florida? <a href="#offer">Get a written cash offer in 48 hours</a>, or text us at <a href="sms:+13057351709">(305) 735-1709</a>.',
     '¿Tiene una propiedad comercial en Florida? <a href="#offer">Reciba una oferta en efectivo por escrito en 48 horas</a>, o envíenos un texto al <a href="sms:+13057351709">(305) 735-1709</a>.'),
    ('aria-label="Vendí Commercial home"', 'aria-label="Inicio de Vendí Commercial"'),
    ('aria-label="Primary"', 'aria-label="Principal"'),
    ('aria-label="Open menu"', 'aria-label="Abrir menú"'),
    ('<a href="#options">Sell or List</a>', '<a href="#options">Vender o listar</a>'),
    ('<a href="index.html#options">Sell or List</a>', '<a href="index.html#options">Vender o listar</a>'),
    ('<a href="#buy">What We Buy</a>', '<a href="#buy">Qué compramos</a>'),
    ('<a href="index.html#buy">What We Buy</a>', '<a href="index.html#buy">Qué compramos</a>'),
    ('<a href="probate.html">Probate</a>', '<a href="probate.html">Sucesiones</a>'),
    ('<a href="#faq">FAQ</a>', '<a href="#faq">Preguntas</a>'),
    ('<a href="#pfaq">FAQ</a>', '<a href="#pfaq">Preguntas</a>'),
    ('<a href="#offer" class="btn btn-signal">Get My Offer</a>', '<a href="#offer" class="btn btn-signal">Mi oferta</a>'),
    # form
    ('<span class="badge">Free &amp; no obligation</span>', '<span class="badge">Gratis y sin compromiso</span>'),
    ('<b>Step 1 of 2</b> &middot; The property', '<b>Paso 1 de 2</b> &middot; La propiedad'),
    ('<label for="o-addr">Property address</label>', '<label for="o-addr">Dirección de la propiedad</label>'),
    ('<label for="o-type">Property type</label>', '<label for="o-type">Tipo de propiedad</label>'),
    ('id="nextBtn">Get My Offer <svg', 'id="nextBtn">Recibir mi oferta <svg'),
    ('<label for="o-phone">Phone</label>', '<label for="o-phone">Teléfono</label>'),
    ('<label for="o-email">Email</label>', '<label for="o-email">Correo electrónico</label>'),
    ('id="backBtn">&larr; Back</button>', 'id="backBtn">&larr; Atrás</button>'),
    ('<p class="alt-contact">Prefer to talk? <a href="tel:+13057351709">Call</a> or <a href="sms:+13057351709">text</a>',
     '<p class="alt-contact">¿Prefiere hablar? <a href="tel:+13057351709">Llame</a> o <a href="sms:+13057351709">envíe un texto</a>'),
    ('<p class="fine">Confidential. We never share your information or list your property without your permission.</p>',
     '<p class="fine">Confidencial. Nunca compartimos su información ni listamos su propiedad sin su permiso.</p>'),
    # strip shared
    ('<div><b>$0</b><span>commissions on cash sales</span></div>', '<div><b>$0</b><span>en comisiones en ventas en efectivo</span></div>'),
    ('<div><b>Statewide</b><span>Focused on Miami, Broward &amp; Palm Beach</span></div>', '<div><b>Todo Florida</b><span>Enfocados en Miami, Broward y Palm Beach</span></div>'),
    # shared CTA bits
    ('Call (305) 735-1709</a>', 'Llame al (305) 735-1709</a>'),
    ('<h2 class="reveal">Straight <span class="hl">answers</span>.</h2>', '<h2 class="reveal">Respuestas <span class="hl">claras</span>.</h2>'),
    # footer
    ('<p>Sold. Simple. Vend&iacute;. We buy commercial real estate for cash and broker it for top dollar in Miami-Dade, Broward, Palm Beach, and throughout Florida.</p>',
     '<p>Sold. Simple. Vend&iacute;. Compramos propiedades comerciales en efectivo y las vendemos al mejor precio en Miami-Dade, Broward, Palm Beach y en todo Florida.</p>'),
    ('<h5>Sell</h5>', '<h5>Vender</h5>'),
    ('>Get a cash offer</a>', '>Oferta en efectivo</a>'),
    ('>List with us</a>', '>Liste con nosotros</a>'),
    ('>Probate &amp; estates</a>', '>Sucesiones y herencias</a>'),
    ('<a href="guides.html">Seller guides</a>', '<a href="../guides.html" hreflang="en">Guías para vendedores (en inglés)</a>'),
    ('>How it works</a>', '>Cómo funciona</a>'),
    ('>FAQ</a></li>', '>Preguntas</a></li>'),
    ('<h5>We buy</h5>', '<h5>Compramos</h5>'),
    ('>Retail &amp; office</a>', '>Comercio y oficinas</a>'),
    ('>Industrial</a></li>', '>Industrial</a></li>'),
    ('>Multifamily</a></li>', '>Multifamiliar</a></li>'),
    ('>Land</a></li>', '>Terrenos</a></li>'),
    ('<h5>Contact</h5>', '<h5>Contacto</h5>'),
    ('>Send us your property</a>', '>Envíenos su propiedad</a>'),
    ('<li>Buying statewide across Florida</li>', '<li>Compramos en todo Florida</li>'),
    ('Vend&iacute; purchases property as a principal for its own account, not as a broker or agent for the seller. Listing and brokerage services are provided through a licensed Florida real estate brokerage. A cash offer is not an appraisal or a guarantee of market value. Submitting a form does not create any obligation to buy or sell.',
     'Vend&iacute; compra propiedades como principal por cuenta propia, no como corredor ni agente del vendedor. Los servicios de listado y corretaje se prestan a través de una correduría de bienes raíces con licencia en Florida. Una oferta en efectivo no es una tasación ni una garantía del valor de mercado. Enviar un formulario no crea ninguna obligación de comprar o vender.'),
    ('</svg>Equal Housing Opportunity</span>', '</svg>Igualdad de oportunidades en la vivienda</span>'),
    # mobile bar
    ('<a href="tel:+13057351709" class="btn btn-line">Call</a>\n  <a href="sms:+13057351709" class="btn btn-line">Text</a>\n  <a href="#offer" class="btn btn-signal">Get Offer</a>',
     '<a href="tel:+13057351709" class="btn btn-line">Llamar</a>\n  <a href="sms:+13057351709" class="btn btn-line">Texto</a>\n  <a href="#offer" class="btn btn-signal">Oferta</a>'),
]

INDEX = [
    ('<title>Vendí | Sold. Simple. We Buy Commercial Property for Cash in Miami, Broward, Palm Beach &amp; Across Florida.</title>',
     '<title>Vendí | Compramos propiedades comerciales en efectivo en Miami, Broward, Palm Beach y todo Florida</title>'),
    ('content="Sell your Miami-Dade, Broward, Palm Beach, or Florida commercial property for cash, as-is, headaches included: holdover tenants, unclear leases, liens, code issues. We absorb the problems and handle the closing. No commissions. Get a written offer."',
     'content="Venda su propiedad comercial en Miami-Dade, Broward, Palm Beach o cualquier parte de Florida, en efectivo y tal como está: inquilinos que no se van, contratos poco claros, gravámenes, problemas de código. Nosotros asumimos los problemas y nos encargamos del cierre. Sin comisiones."'),
    ('<link rel="canonical" href="https://vendicre.com/" />', '<link rel="canonical" href="https://vendicre.com/es/" />'),
    ('content="Vendí | Sold. Simple. We Buy Commercial Property for Cash."', 'content="Vendí | Compramos propiedades comerciales en efectivo"'),
    ('content="Retail, office, industrial, multifamily, land. Bought for cash, as-is, in Miami-Dade, Broward, Palm Beach, and statewide across Florida."',
     'content="Locales comerciales, oficinas, naves industriales, edificios multifamiliares y terrenos. Comprados en efectivo y tal como están, en Miami-Dade, Broward, Palm Beach y todo Florida."'),
    ('<meta property="og:url" content="https://vendicre.com/" />', '<meta property="og:url" content="https://vendicre.com/es/" />'),
    ('"url": "https://vendicre.com/",', '"url": "https://vendicre.com/es/",'),
    ('"description": "Direct buyer and brokerage for commercial real estate in Miami-Dade, Broward, and Palm Beach, buying statewide across Florida: retail, office, industrial, multifamily, mixed-use, and land.",',
     '"description": "Comprador directo y correduría de bienes raíces comerciales en Miami-Dade, Broward y Palm Beach, con compras en todo Florida: comercio, oficinas, industrial, multifamiliar, uso mixto y terrenos.",'),
    # hero
    ('Miami &middot; Broward &middot; Palm Beach &middot; Statewide</span>', 'Miami &middot; Broward &middot; Palm Beach &middot; Todo Florida</span>'),
    ('<span class="hl">Done.</span></h1>', '<span class="hl">Listo.</span></h1>'),
    ('<p class="define reveal"><b>vend&iacute;</b> <i>(ven&middot;DEE)</i>: Spanish for &ldquo;I sold.&rdquo; Hand us the keys. Get paid.</p>',
     '<p class="define reveal"><b>vend&iacute;</b>: &laquo;yo vend&iacute;&raquo;. Entr&eacute;guenos las llaves. Reciba su dinero.</p>'),
    ('<p class="lede reveal">We buy commercial property for cash in Miami-Dade, Broward, and Palm Beach, and anywhere in Florida: retail, office, industrial, multifamily, and land. Holdover tenants, leases nobody can find, liens, code issues: we take it as-is, handle the closing, and you get paid.</p>',
     '<p class="lede reveal">Compramos propiedades comerciales en efectivo en Miami-Dade, Broward y Palm Beach, y en cualquier parte de Florida: locales, oficinas, naves industriales, edificios multifamiliares y terrenos. ¿Inquilinos que no se van, contratos que nadie encuentra, gravámenes, violaciones de código? La compramos tal como está, nos encargamos del cierre y usted recibe su dinero.</p>'),
    ('</svg>No commissions or fees</li>', '</svg>Sin comisiones ni cargos</li>'),
    ('</svg>Sold as-is, headaches included</li>', '</svg>Tal como está, con todo y problemas</li>'),
    ('</svg>Tenant problems become ours</li>', '</svg>Los problemas con inquilinos pasan a ser nuestros</li>'),
    ('</svg>We handle the closing</li>', '</svg>Nosotros nos encargamos del cierre</li>'),
    ('<p class="hero-alt reveal">Want top dollar instead? <a href="#options">List it with our brokerage</a></p>',
     '<p class="hero-alt reveal">¿Prefiere obtener el precio más alto? <a href="#options">Liste con nuestra correduría</a></p>'),
    ('<h3>Get your cash offer</h3>', '<h3>Reciba su oferta en efectivo</h3>'),
    ('<p class="sub">Tell us about the property. A real person on our acquisitions team will call you, usually the same day.</p>',
     '<p class="sub">Cuéntenos sobre la propiedad. Una persona real de nuestro equipo de adquisiciones lo llamará, normalmente el mismo día.</p>'),
    ('<label for="o-goal">I&rsquo;d like to</label>', '<label for="o-goal">Me gustaría</label>'),
    ('<label for="o-name">Your name</label>', '<label for="o-name">Su nombre</label>'),
    ('id="offerBtn">Get My Cash Offer\n', 'id="offerBtn">Recibir mi oferta en efectivo\n'),
    # strip
    ('<div><b>48 hours</b><span>to a written offer</span></div>', '<div><b>48 horas</b><span>para una oferta por escrito</span></div>'),
    ('<div><b>As little as 14 days</b><span>to close, or on your date</span></div>', '<div><b>Desde 14 días</b><span>para cerrar, o en la fecha que usted elija</span></div>'),
    # two paths
    ('<span class="kicker reveal">Two ways to sell</span>', '<span class="kicker reveal">Dos formas de vender</span>'),
    ('<h2 class="reveal">Speed or <span class="hl">top dollar</span>.<br/>Your call.</h2>', '<h2 class="reveal">Rapidez o el <span class="hl">mejor precio</span>.<br/>Usted decide.</h2>'),
    ('<p class="lede reveal">Most buyers give you one option. We give you both, side by side, so you can choose what&rsquo;s right for your property and your timeline.</p>',
     '<p class="lede reveal">La mayoría de los compradores le ofrecen una sola opción. Nosotros le damos las dos, lado a lado, para que elija lo que más le conviene a su propiedad y a sus tiempos.</p>'),
    ('<span class="tag">Option 1</span>', '<span class="tag">Opción 1</span>'),
    ('<h3>Sell to us for cash</h3>', '<h3>Véndanos en efectivo</h3>'),
    ('<p>We buy the property directly. You get a firm price, certainty, and a closing date that works for you.</p>',
     '<p>Compramos la propiedad directamente. Usted obtiene un precio firme, certeza y una fecha de cierre que le funcione.</p>'),
    ('</svg>Written offer within 48 hours</li>', '</svg>Oferta por escrito en 48 horas</li>'),
    ('</svg>No showings, no listing, no waiting</li>', '</svg>Sin visitas, sin anuncios, sin esperas</li>'),
    ('</svg>Buy as-is: vacancies, deferred maintenance, code issues</li>', '</svg>Compramos tal como está: desocupada, con mantenimiento pendiente o problemas de código</li>'),
    ('</svg>We cover typical closing costs</li>', '</svg>Cubrimos los costos habituales de cierre</li>'),
    ('<div class="best"><b>Best for:</b> loan maturities, partnership exits, estates, problem properties, or anyone who values certainty.</div>',
     '<div class="best"><b>Ideal para:</b> préstamos por vencer, salidas de socios, herencias, propiedades problemáticas o cualquiera que valore la certeza.</div>'),
    ('data-goal="Sell for cash">Get a Cash Offer</a>', 'data-goal="Vender en efectivo">Recibir oferta en efectivo</a>'),
    ('<span class="tag">Option 2</span>', '<span class="tag">Opción 2</span>'),
    ('<h3>List with our brokerage</h3>', '<h3>Liste con nuestra correduría</h3>'),
    ('<p>We market your property to the widest pool of investors and users to get the highest price.</p>',
     '<p>Promocionamos su propiedad entre el mayor número de inversionistas y usuarios para obtener el precio más alto.</p>'),
    ('</svg>Broker opinion of value and pricing strategy</li>', '</svg>Opinión de valor y estrategia de precio</li>'),
    ('</svg>Offering memorandum, photography, and drone video</li>', '</svg>Memorando de oferta, fotografía y video con dron</li>'),
    ('</svg>Outreach to investors, 1031 buyers, and owner-users</li>', '</svg>Contacto con inversionistas, compradores 1031 y usuarios propietarios</li>'),
    ('</svg>Our cash offer stays on the table as your backstop</li>', '</svg>Nuestra oferta en efectivo sigue en pie como respaldo</li>'),
    ('<div class="best"><b>Best for:</b> stabilized, well-leased properties where the owner has time to maximize price.</div>',
     '<div class="best"><b>Ideal para:</b> propiedades estabilizadas y bien arrendadas, cuando el dueño tiene tiempo para maximizar el precio.</div>'),
    ('data-goal="List with a broker">Talk to a Broker</a>', 'data-goal="Listar con un corredor">Hable con un corredor</a>'),
    # how it works
    ('<span class="kicker reveal">How it works</span>', '<span class="kicker reveal">Cómo funciona</span>'),
    ('<h2 class="reveal">Three steps.<br/><span class="hl">Zero runaround.</span></h2>', '<h2 class="reveal">Tres pasos.<br/><span class="hl">Cero complicaciones.</span></h2>'),
    ('<h3>Tell us about it</h3><p>Fill out the form or call us. Share the address, the rent roll if you have one, and what you&rsquo;re hoping for.</p><span class="time">Takes 2 minutes</span>',
     '<h3>Cuéntenos</h3><p>Llene el formulario o llámenos. Compártanos la dirección, la lista de rentas si la tiene y lo que espera lograr.</p><span class="time">Toma 2 minutos</span>'),
    ('<h3>Get a written offer</h3><p>We underwrite the property, walk it with you, and send a clear written offer. No pressure, no games, no obligation.</p><span class="time">Within 48 hours</span>',
     '<h3>Reciba una oferta por escrito</h3><p>Analizamos la propiedad, la recorremos con usted y le enviamos una oferta clara por escrito. Sin presión, sin juegos, sin compromiso.</p><span class="time">En 48 horas</span>'),
    ('<h3>We handle the closing</h3><p>Pick your date. We run it: title, estoppels, lien payoffs, tenant notices. You sign (remotely if you like) and get paid.</p><span class="time">In as little as 14 days</span>',
     '<h3>Nosotros nos encargamos del cierre</h3><p>Usted elige la fecha. Nosotros coordinamos todo: título, certificados de inquilinos, pago de gravámenes y avisos. Usted firma (a distancia si prefiere) y recibe su dinero.</p><span class="time">Desde 14 días</span>'),
    # what we buy
    ('<span class="kicker reveal">What we buy</span>', '<span class="kicker reveal">Qué compramos</span>'),
    ('<h2 class="reveal">If it&rsquo;s commercial,<br/><span class="hl">we&rsquo;ll look at it.</span></h2>', '<h2 class="reveal">Si es comercial,<br/><span class="hl">la evaluamos.</span></h2>'),
    ('<p class="lede reveal">From a single storefront to a 100-unit complex, in any condition and any occupancy.</p>',
     '<p class="lede reveal">Desde un solo local hasta un complejo de 100 unidades, en cualquier condición y con cualquier nivel de ocupación.</p>'),
    ('<h4>Retail</h4><p>Strip centers, storefronts, single-tenant net lease, outparcels.</p>', '<h4>Comercio</h4><p>Plazas comerciales, locales, propiedades de un solo inquilino con arrendamiento neto y lotes periféricos.</p>'),
    ('<h4>Office</h4><p>Medical, professional, flex, and vacant or partly leased buildings.</p>', '<h4>Oficinas</h4><p>Edificios médicos, profesionales, flex, y vacíos o parcialmente arrendados.</p>'),
    ('<h4>Industrial</h4><p>Warehouses, flex space, distribution, outdoor storage, and service yards.</p>', '<h4>Industrial</h4><p>Almacenes, espacios flex, distribución, almacenamiento exterior y patios de servicio.</p>'),
    ('<h4>Multifamily</h4><p>Apartment buildings with 5+ units, including value-add and older stock.</p>', '<h4>Multifamiliar</h4><p>Edificios de 5 o más apartamentos, incluidos los que necesitan mejoras y los más antiguos.</p>'),
    ('<h4>Mixed-Use</h4><p>Ground-floor retail with apartments or offices above.</p>', '<h4>Uso mixto</h4><p>Locales en planta baja con apartamentos u oficinas arriba.</p>'),
    ('<h4>Land</h4><p>Development sites, entitled parcels, infill lots, and assemblages.</p>', '<h4>Terrenos</h4><p>Sitios para desarrollo, parcelas con permisos, lotes urbanos y ensamblajes.</p>'),
    ('<h4>Hospitality</h4><p>Motels, small hotels, and properties ready for conversion.</p>', '<h4>Hotelería</h4><p>Moteles, hoteles pequeños y propiedades listas para reconversión.</p>'),
    ('<h4>Distressed</h4><p>Vacant, damaged, code violations, or facing foreclosure. Any asset type.</p>', '<h4>En dificultades</h4><p>Vacías, dañadas, con violaciones de código o en riesgo de ejecución hipotecaria. Cualquier tipo de activo.</p>'),
    # headaches
    ('<span class="kicker reveal">Your headache. Our job.</span>', '<span class="kicker reveal">Su dolor de cabeza. Nuestro trabajo.</span>'),
    ('<h2 class="reveal" style="margin:16px 0 18px">We buy the<br/><span class="hl">headaches.</span></h2>', '<h2 class="reveal" style="margin:16px 0 18px">Compramos los<br/><span class="hl">problemas.</span></h2>'),
    ('<p class="lede reveal">Holdover tenants. Leases nobody can find. A rent roll that doesn&rsquo;t add up. Most buyers walk away, or cut the price at the last minute and drag it out for months. We take the property as-is, tenants and leases included, and sort it out after closing. From then on it&rsquo;s our problem, not yours.</p>',
     '<p class="lede reveal">Inquilinos que no se van. Contratos que nadie encuentra. Una lista de rentas que no cuadra. La mayoría de los compradores se retiran, o bajan el precio a última hora y alargan el proceso por meses. Nosotros compramos la propiedad tal como está, con inquilinos y contratos incluidos, y lo resolvemos después del cierre. A partir de ese momento, el problema es nuestro, no suyo.</p>'),
    ('<b>We absorb it. We close it.</b>', '<b>Lo asumimos. Lo cerramos.</b>'),
    ('<p>No pre-sale cleanup, no chasing tenants for estoppels, no evictions on your dime. We run the closing (title, payoffs, tenant notices, paperwork), and our team&rsquo;s title, mortgage, and closing experience means we can take on problems other buyers won&rsquo;t touch.</p>',
     '<p>Sin limpiezas antes de vender, sin perseguir inquilinos por documentos, sin desalojos a su costo. Nosotros coordinamos el cierre (título, pagos, avisos a inquilinos y papeleo), y la experiencia de nuestro equipo en títulos, hipotecas y cierres nos permite asumir problemas que otros compradores no tocan.</p>'),
    ('<b>Holdover tenants</b><span>Past their lease and won&rsquo;t leave, or won&rsquo;t sign a new one</span>', '<b>Inquilinos que no se van</b><span>Con el contrato vencido y sin irse, o sin firmar uno nuevo</span>'),
    ('<b>Unclear or missing leases</b><span>Handshake deals, expired leases, no paperwork at all</span>', '<b>Contratos poco claros o perdidos</b><span>Acuerdos de palabra, contratos vencidos o sin papeles</span>'),
    ('<b>A rent roll that doesn&rsquo;t add up</b><span>Unpaid rent, side deals, deposits nobody can account for</span>', '<b>Rentas que no cuadran</b><span>Rentas impagas, acuerdos paralelos, depósitos sin explicación</span>'),
    ('<b>Problem tenants</b><span>Non-payment, disputes, pending or needed evictions</span>', '<b>Inquilinos problemáticos</b><span>Falta de pago, disputas, desalojos pendientes o necesarios</span>'),
    ('<b>Liens &amp; title clouds</b><span>Judgments, mechanic&rsquo;s liens, tax certificates</span>', '<b>Gravámenes y problemas de título</b><span>Sentencias, gravámenes de construcción, certificados de impuestos</span>'),
    ('<b>Code violations &amp; recerts</b><span>Open violations, 40/50-year recertifications, unpermitted work</span>', '<b>Violaciones de código y recertificaciones</b><span>Violaciones abiertas, recertificaciones de 40/50 años, obras sin permiso</span>'),
    ('<b>Probate &amp; inherited property</b><span>Open estates, heirs who disagree, trusts. <a href="probate.html" style="color:var(--signal);font-weight:600">See how we help &rarr;</a></span>',
     '<b>Sucesiones y propiedades heredadas</b><span>Sucesiones abiertas, herederos en desacuerdo, fideicomisos. <a href="probate.html" style="color:var(--signal);font-weight:600">Vea cómo ayudamos &rarr;</a></span>'),
    ('<b>Loan maturity or default</b><span>Balloon coming due or a lender at the door</span>', '<b>Préstamo vencido o en mora</b><span>Un pago global por vencer o el banco tocando la puerta</span>'),
    # probate band
    ('<span class="kicker">Probate &amp; inherited property</span>', '<span class="kicker">Sucesiones y propiedades heredadas</span>'),
    ('<h2>Inherited a building? <span class="hl">We&rsquo;ll handle the rest.</span></h2>', '<h2>¿Heredó un edificio? <span class="hl">Nos encargamos del resto.</span></h2>'),
    ('<p>We buy commercial property from estates, heirs, and trusts, even mid-probate, with tenants in place and no cleanout. We work hand in hand with the estate&rsquo;s attorney so the personal representative isn&rsquo;t left managing a building.</p>',
     '<p>Compramos propiedades comerciales de sucesiones, herederos y fideicomisos, incluso en pleno proceso sucesorio, con inquilinos y sin necesidad de vaciarlas. Trabajamos de la mano con el abogado de la sucesión para que el representante personal no termine administrando un edificio.</p>'),
    ('class="btn btn-signal">How we help with probate\n', 'class="btn btn-signal">Cómo ayudamos con sucesiones\n'),
    # compare
    ('<span class="kicker reveal">The difference</span>', '<span class="kicker reveal">La diferencia</span>'),
    ('<h2 class="reveal">Cash sale vs.<br/>the <span class="hl">old way</span>.</h2>', '<h2 class="reveal">Venta en efectivo vs.<br/>la <span class="hl">forma tradicional</span>.</h2>'),
    ('<th class="us">Vend&iacute; <span>Cash Offer</span></th><th>Traditional Sale</th>', '<th class="us">Oferta <span>Vend&iacute;</span></th><th>Venta tradicional</th>'),
    ('<td>Commissions</td><td class="us yes">None</td><td>Typically 3&ndash;6%</td>', '<td>Comisiones</td><td class="us yes">Ninguna</td><td>Normalmente 3&ndash;6%</td>'),
    ('<td>Time to close</td><td class="us">As little as 14 days</td><td>Often 3&ndash;9 months</td>', '<td>Tiempo de cierre</td><td class="us">Desde 14 días</td><td>A menudo 3&ndash;9 meses</td>'),
    ('<td>Repairs &amp; cleanup</td><td class="us yes">None, we buy as-is</td><td>Often required by buyers</td>', '<td>Reparaciones y limpieza</td><td class="us yes">Ninguna, compramos tal como está</td><td>Los compradores suelen exigirlas</td>'),
    ('<td>Financing fall-through risk</td><td class="us yes">None, all cash</td><td class="no">Common with commercial loans</td>', '<td>Riesgo de que falle el financiamiento</td><td class="us yes">Ninguno, todo en efectivo</td><td class="no">Común con préstamos comerciales</td>'),
    ('<td>Showings &amp; tenant disruption</td><td class="us yes">One walkthrough</td><td>Repeated tours and inspections</td>', '<td>Visitas y molestias a inquilinos</td><td class="us yes">Una sola visita</td><td>Recorridos e inspecciones repetidos</td>'),
    ('<td>Holdover tenants &amp; unclear leases</td><td class="us yes">We take them as-is</td><td class="no">Buyers cut the price or walk</td>', '<td>Inquilinos sin contrato vigente y contratos poco claros</td><td class="us yes">Los asumimos tal como están</td><td class="no">El comprador baja el precio o se retira</td>'),
    ('<td>Who handles closing</td><td class="us yes">We do, start to finish</td><td>You, your broker, and your attorney</td>', '<td>Quién se encarga del cierre</td><td class="us yes">Nosotros, de principio a fin</td><td>Usted, su corredor y su abogado</td>'),
    ('<td>Closing date</td><td class="us yes">You choose it</td><td>Set by the buyer&rsquo;s lender</td>', '<td>Fecha de cierre</td><td class="us yes">Usted la elige</td><td>La fija el banco del comprador</td>'),
    # team
    ('<div class="cap">Years of combined experience<br/>in Florida real estate</div>', '<div class="cap">Años de experiencia combinada<br/>en bienes raíces en Florida</div>'),
    ('</svg>Buying</span>', '</svg>Compra</span>'),
    ('</svg>Selling</span>', '</svg>Venta</span>'),
    ('</svg>Brokerage</span>', '</svg>Corretaje</span>'),
    ('</svg>Mortgage</span>', '</svg>Hipotecas</span>'),
    ('</svg>Title</span>', '</svg>Títulos</span>'),
    ('</svg>Local market</span>', '</svg>Mercado local</span>'),
    ('<span class="kicker reveal">Who you&rsquo;re dealing with</span>', '<span class="kicker reveal">Con quién trata</span>'),
    ('<h2 class="reveal">Every side of<br/>the deal. <span class="hl">One team.</span></h2>', '<h2 class="reveal">Todos los lados<br/>del negocio. <span class="hl">Un solo equipo.</span></h2>'),
    ('<p class="body reveal">Vend&iacute; is a team of real estate professionals based in South Florida, with more than 50 years of combined experience buying, selling, brokering, financing, and closing commercial property. Most buyers know one piece of the puzzle. We&rsquo;ve worked every seat at the table, which is why we can say yes to deals other buyers walk away from.</p>',
     '<p class="body reveal">Vend&iacute; es un equipo de profesionales de bienes raíces con base en el sur de Florida y más de 50 años de experiencia combinada comprando, vendiendo, intermediando, financiando y cerrando propiedades comerciales. La mayoría de los compradores conoce solo una pieza del rompecabezas. Nosotros hemos estado en todos los lados de la mesa, y por eso podemos decir que sí a negocios que otros rechazan.</p>'),
    ('<b>Buying &amp; selling</b><span>We price properties quickly and accurately, and we stand behind our numbers.</span>', '<b>Compra y venta</b><span>Valoramos propiedades con rapidez y precisión, y respaldamos nuestros números.</span>'),
    ('<b>Brokerage</b><span>If listing will net you more, we&rsquo;ll tell you, and we can take it to market for you.</span>', '<b>Corretaje</b><span>Si listar le deja más dinero, se lo diremos, y podemos llevarla al mercado por usted.</span>'),
    ('<b>Mortgage</b><span>Loan maturities, payoffs, defaults, and lender negotiations are familiar ground.</span>', '<b>Hipotecas</b><span>Vencimientos, liquidaciones, moras y negociaciones con bancos son terreno conocido.</span>'),
    ('<b>Title &amp; closing</b><span>We clear liens and title clouds and run the closing so nothing stalls at the finish line.</span>', '<b>Título y cierre</b><span>Resolvemos gravámenes y problemas de título, y coordinamos el cierre para que nada se detenga al final.</span>'),
    ('class="btn btn-ink reveal">Talk to our team</a>', 'class="btn btn-ink reveal">Hable con nuestro equipo</a>'),
    # faq
    ('<span class="kicker reveal">Questions</span>', '<span class="kicker reveal">Preguntas</span>'),
    ('<details><summary>Do you only buy in South Florida?</summary><p>No. We&rsquo;re based in and focused on Miami-Dade, Broward, and Palm Beach, but we buy commercial property anywhere in Florida: Orlando, Tampa, Jacksonville, the Panhandle, and everywhere in between. Send us the address and we&rsquo;ll take a look.</p></details>',
     '<details><summary>¿Solo compran en el sur de Florida?</summary><p>No. Estamos basados y enfocados en Miami-Dade, Broward y Palm Beach, pero compramos propiedades comerciales en cualquier parte de Florida: Orlando, Tampa, Jacksonville, el Panhandle y todo lo que hay en medio. Envíenos la dirección y la evaluamos.</p></details>'),
    ('<details><summary>How do you come up with your offer?</summary><p>We look at the property&rsquo;s income, condition, location, comparable sales, and what it would cost to stabilize. We&rsquo;ll walk you through our numbers so you can see exactly how we got there.</p></details>',
     '<details><summary>¿Cómo calculan su oferta?</summary><p>Analizamos los ingresos de la propiedad, su condición, ubicación, ventas comparables y lo que costaría estabilizarla. Le explicamos nuestros números para que vea exactamente cómo llegamos a la cifra.</p></details>'),
    ('<details><summary>Am I obligated to accept?</summary><p>No. Our offer is free and there&rsquo;s no obligation. If it doesn&rsquo;t work for you, we can talk about listing the property instead, or we can simply part as friends.</p></details>',
     '<details><summary>¿Estoy obligado a aceptar?</summary><p>No. Nuestra oferta es gratuita y sin compromiso. Si no le conviene, podemos hablar de listar la propiedad, o simplemente despedirnos como amigos.</p></details>'),
    ('<details><summary>Will my cash offer be lower than market value?</summary><p>A cash offer trades some price for speed, certainty, and zero commissions. That&rsquo;s why we show you both options. If listing will put more money in your pocket, we&rsquo;ll tell you.</p></details>',
     '<details><summary>¿La oferta en efectivo será menor que el valor de mercado?</summary><p>Una oferta en efectivo cambia algo de precio por rapidez, certeza y cero comisiones. Por eso le mostramos ambas opciones. Si listar le deja más dinero en el bolsillo, se lo diremos.</p></details>'),
    ('<details><summary>I have a holdover tenant, or no written lease. Can you still buy?</summary><p>Yes, and that&rsquo;s exactly the kind of property we look for. We buy with tenants in place, including holdovers, month-to-month and handshake arrangements, expired leases, and tenants who are behind. We price it in up front, take it as-is, and deal with it after closing. You don&rsquo;t need to evict anyone or paper anything first.</p></details>',
     '<details><summary>Tengo un inquilino con el contrato vencido, o sin contrato escrito. ¿Igual pueden comprar?</summary><p>Sí, y es exactamente el tipo de propiedad que buscamos. Compramos con inquilinos, incluidos los que se quedaron sin contrato vigente, los de mes a mes y acuerdos de palabra, contratos vencidos e inquilinos atrasados. Lo tomamos en cuenta en el precio desde el principio, compramos tal como está y lo resolvemos después del cierre. No necesita desalojar a nadie ni preparar documentos antes.</p></details>'),
    ('<details><summary>What if I don&rsquo;t have the leases, or the rent roll is a mess?</summary><p>Send us what you have. We&rsquo;ll piece together who&rsquo;s paying what from bank statements, tenant conversations, and estoppels. Missing paperwork doesn&rsquo;t stop the deal.</p></details>',
     '<details><summary>¿Y si no tengo los contratos, o las rentas están desordenadas?</summary><p>Envíenos lo que tenga. Reconstruimos quién paga qué con estados de cuenta, conversaciones con los inquilinos y certificados. La falta de papeles no detiene el negocio.</p></details>'),
    ('<details><summary>What do I actually have to do at closing?</summary><p>Very little. We coordinate title, payoffs, lien releases, estoppels, and tenant notices. You review and sign the documents, in person or remotely, and receive your funds.</p></details>',
     '<details><summary>¿Qué tengo que hacer yo en el cierre?</summary><p>Muy poco. Coordinamos el título, las liquidaciones, la cancelación de gravámenes, los certificados y los avisos a inquilinos. Usted revisa y firma los documentos, en persona o a distancia, y recibe su dinero.</p></details>'),
    ('<details><summary>What if there are liens, code violations, or title problems?</summary><p>That&rsquo;s routine for us. We work with experienced title and legal professionals to resolve liens and violations, usually out of the sale proceeds at closing.</p></details>',
     '<details><summary>¿Y si hay gravámenes, violaciones de código o problemas de título?</summary><p>Es algo rutinario para nosotros. Trabajamos con profesionales experimentados en títulos y asuntos legales para resolver gravámenes y violaciones, normalmente con el producto de la venta al cierre.</p></details>'),
    ('<details><summary>Will my tenants or competitors find out I&rsquo;m selling?</summary><p>Not from us. Cash sales are handled confidentially. We don&rsquo;t list the property or contact your tenants without your permission.</p></details>',
     '<details><summary>¿Se enterarán mis inquilinos o competidores de que estoy vendiendo?</summary><p>No por nosotros. Las ventas en efectivo se manejan con total confidencialidad. No anunciamos la propiedad ni contactamos a sus inquilinos sin su permiso.</p></details>'),
    ('<details><summary>Do you work with 1031 exchanges?</summary><p>Yes. We can time our closing to fit your exchange, and our brokerage can help you find replacement property.</p></details>',
     '<details><summary>¿Trabajan con intercambios 1031?</summary><p>Sí. Podemos coordinar la fecha de cierre con su intercambio, y nuestra correduría puede ayudarle a encontrar la propiedad de reemplazo.</p></details>'),
    # CTA
    ('<h2 class="reveal">Get your number in 48 hours.</h2>', '<h2 class="reveal">Su número en 48 horas.</h2>'),
    ('<ul class="cta-points reveal"><li>No obligation</li><li>No commissions</li><li>No repairs or cleanup</li><li>Tenants and all</li></ul>',
     '<ul class="cta-points reveal"><li>Sin compromiso</li><li>Sin comisiones</li><li>Sin reparaciones ni limpieza</li><li>Con inquilinos y todo</li></ul>'),
    ('class="btn btn-ink">Get My Cash Offer <svg', 'class="btn btn-ink">Recibir mi oferta en efectivo <svg'),
    ('class="btn btn-line">Text us a photo of the property</a>', 'class="btn btn-line">Envíenos una foto por texto</a>'),
]

PROBATE = [
    ('<title>Probate &amp; Inherited Commercial Property in Florida | Vend&iacute;</title>', '<title>Sucesiones y propiedades comerciales heredadas en Florida | Vend&iacute;</title>'),
    ('content="Inherited commercial property in Florida? Vendí buys from estates, personal representatives, heirs, and trusts, as-is, with tenants in place, and works with the estate&#39;s attorney through probate. Miami-Dade, Broward, Palm Beach, and statewide."',
     'content="¿Heredó una propiedad comercial en Florida? Vendí compra a sucesiones, representantes personales, herederos y fideicomisos, tal como está y con inquilinos, y trabaja con el abogado de la sucesión durante todo el proceso. Miami-Dade, Broward, Palm Beach y todo Florida."'),
    ('<link rel="canonical" href="https://vendicre.com/probate.html" />', '<link rel="canonical" href="https://vendicre.com/es/probate.html" />'),
    ('content="Probate &amp; Inherited Commercial Property | Vendí"', 'content="Sucesiones y propiedades comerciales heredadas | Vendí"'),
    ('content="We buy commercial property from Florida estates and heirs, as-is, and work with the estate&#39;s attorney through probate."',
     'content="Compramos propiedades comerciales de sucesiones y herederos en Florida, tal como están, y trabajamos con el abogado de la sucesión."'),
    ('<meta property="og:url" content="https://vendicre.com/probate.html" />', '<meta property="og:url" content="https://vendicre.com/es/probate.html" />'),
    ('"url": "https://vendicre.com/",', '"url": "https://vendicre.com/es/",'),
    ('"description": "Direct buyer and brokerage for commercial real estate in Miami-Dade, Broward, and Palm Beach, buying statewide across Florida: retail, office, industrial, multifamily, mixed-use, and land.",',
     '"description": "Comprador directo y correduría de bienes raíces comerciales en Miami-Dade, Broward y Palm Beach, con compras en todo Florida: comercio, oficinas, industrial, multifamiliar, uso mixto y terrenos.",'),
    # hero
    ('<span class="kicker reveal">Probate &amp; Inherited Property</span>', '<span class="kicker reveal">Sucesiones y propiedades heredadas</span>'),
    ('<h1 class="reveal" style="margin-top:20px">Inherited<br/>a building?<br/><span class="hl">We&rsquo;ll handle it.</span></h1>',
     '<h1 class="reveal" style="margin-top:20px;font-size:clamp(40px,5vw,66px)">¿Heredó<br/>un edificio?<br/><span class="hl">Nos encargamos.</span></h1>'),
    ('<p class="lede reveal">Settling an estate is hard enough without a commercial property to manage. We buy from estates, personal representatives, heirs, and trusts across Florida, as-is, with tenants in place, and work directly with the estate&rsquo;s attorney from contract to closing.</p>',
     '<p class="lede reveal">Cerrar una sucesión ya es bastante difícil sin tener que administrar una propiedad comercial. Compramos a sucesiones, representantes personales, herederos y fideicomisos en todo Florida, tal como está y con inquilinos, y trabajamos directamente con el abogado de la sucesión desde el contrato hasta el cierre.</p>'),
    ('</svg>No cleanout, no repairs</li>', '</svg>Sin vaciar, sin reparar</li>'),
    ('</svg>Tenants and leases included</li>', '</svg>Inquilinos y contratos incluidos</li>'),
    ('</svg>Works with the court&rsquo;s timeline</li>', '</svg>Nos adaptamos a los tiempos del tribunal</li>'),
    ('</svg>Proceeds paid to the estate</li>', '</svg>El dinero se paga a la sucesión</li>'),
    ('<p class="hero-alt reveal">Prefer to talk first? Call <a href="tel:+13057351709">(305) 735-1709</a></p>', '<p class="hero-alt reveal">¿Prefiere hablar primero? Llame al <a href="tel:+13057351709">(305) 735-1709</a></p>'),
    ('<h3>Talk to us about the estate</h3>', '<h3>Hablemos de la sucesión</h3>'),
    ('<p class="sub">Tell us about the property. A real person will call you, usually the same day. Nothing is shared with heirs, tenants, or anyone else without your OK.</p>',
     '<p class="sub">Cuéntenos sobre la propiedad. Una persona real lo llamará, normalmente el mismo día. No compartimos nada con herederos, inquilinos ni nadie más sin su autorización.</p>'),
    ('<input type="hidden" name="topic" value="Probate / estate" />', '<input type="hidden" name="topic" value="Probate / estate" />'),
    ('<label for="o-goal">The estate would like to</label>', '<label for="o-goal">La sucesión quiere</label>'),
    ('<label for="o-name">Your name (and role, e.g. heir or attorney)</label>', '<label for="o-name">Su nombre (y su rol, p. ej. heredero o abogado)</label>'),
    ('id="offerBtn">Request an Offer\n', 'id="offerBtn">Solicitar una oferta\n'),
    # strip
    ('<div><b>50+ years</b><span>in buying, brokerage, mortgage &amp; title</span></div>', '<div><b>50+ años</b><span>en compra, corretaje, hipotecas y títulos</span></div>'),
    ('<div><b>Any stage</b><span>Before, during, or after probate</span></div>', '<div><b>Cualquier etapa</b><span>Antes, durante o después de la sucesión</span></div>'),
    # who we help
    ('<span class="kicker reveal">Who we help</span>', '<span class="kicker reveal">A quién ayudamos</span>'),
    ('<h2 class="reveal">Everyone at the<br/><span class="hl">estate&rsquo;s table.</span></h2>', '<h2 class="reveal">A todos en la<br/><span class="hl">mesa de la sucesión.</span></h2>'),
    ('<p class="lede reveal">Whether you&rsquo;re the one with authority to sell or the attorney guiding the estate, we make the real estate the simplest part of the process.</p>',
     '<p class="lede reveal">Ya sea que usted tenga la autoridad para vender o sea el abogado que guía la sucesión, hacemos que la propiedad sea la parte más sencilla del proceso.</p>'),
    ('<h4>Personal representatives</h4><p>Executors and administrators who need to sell a property to settle the estate, without managing it in the meantime.</p>',
     '<h4>Representantes personales</h4><p>Albaceas y administradores que necesitan vender una propiedad para cerrar la sucesión, sin tener que administrarla mientras tanto.</p>'),
    ('<h4>Heirs &amp; beneficiaries</h4><p>Family members who inherited a building, often out of state, often not in agreement, and never planned to be landlords.</p>',
     '<h4>Herederos y beneficiarios</h4><p>Familiares que heredaron un edificio, muchas veces fuera del estado, muchas veces en desacuerdo, y que nunca pensaron ser caseros.</p>'),
    ('<h4>Trustees</h4><p>Property held in a trust usually doesn&rsquo;t go through probate. Trustees can often sell quickly, and we&rsquo;re ready when you are.</p>',
     '<h4>Fideicomisarios</h4><p>Las propiedades en un fideicomiso normalmente no pasan por sucesión. El fiduciario a menudo puede vender rápido, y estamos listos cuando usted lo esté.</p>'),
    ('<h4>Probate attorneys</h4><p>We make your client&rsquo;s real estate the easy part of the estate, with a clean contract, realistic timelines, and no surprises at closing.</p>',
     '<h4>Abogados de sucesiones</h4><p>Hacemos que la propiedad de su cliente sea la parte fácil de la sucesión, con un contrato limpio, plazos realistas y sin sorpresas al cierre.</p>'),
    # situations
    ('<span class="kicker reveal">Estates get complicated</span>', '<span class="kicker reveal">Las sucesiones se complican</span>'),
    ('<h2 class="reveal" style="margin:16px 0 18px">We&rsquo;ve seen it.<br/><span class="hl">We&rsquo;ll buy it.</span></h2>', '<h2 class="reveal" style="margin:16px 0 18px">Lo hemos visto.<br/><span class="hl">Lo compramos.</span></h2>'),
    ('<p class="lede reveal">Inherited commercial property rarely comes neatly packaged. Here&rsquo;s what we regularly take on so the family doesn&rsquo;t have to.</p>',
     '<p class="lede reveal">Una propiedad comercial heredada rara vez llega en orden. Esto es lo que asumimos con frecuencia para que la familia no tenga que hacerlo.</p>'),
    ('<b>Why title and mortgage experience matters here</b>', '<b>Por qué importa la experiencia en títulos e hipotecas</b>'),
    ('<p>Estate sales stall on title: missing signatures, old mortgages, liens, and gaps in the paperwork. Our team has spent decades on the title, mortgage, and brokerage side, so we know what the title company will need from the estate before it becomes a delay.</p>',
     '<p>Las ventas de sucesiones se traban en el título: firmas que faltan, hipotecas antiguas, gravámenes y documentos incompletos. Nuestro equipo lleva décadas en títulos, hipotecas y corretaje, así que sabemos lo que la compañía de títulos necesitará de la sucesión antes de que se convierta en un retraso.</p>'),
    ('<b>Probate not opened yet</b><span>We can talk now and line up an offer for when the personal representative is appointed</span>', '<b>Sucesión aún sin abrir</b><span>Podemos hablar ahora y tener una oferta lista para cuando se nombre al representante personal</span>'),
    ('<b>Heirs who disagree</b><span>A firm cash number gives everyone a clear, fair option to agree on</span>', '<b>Herederos en desacuerdo</b><span>Una cifra firme en efectivo les da a todos una opción clara y justa para ponerse de acuerdo</span>'),
    ('<b>Out-of-state family</b><span>No trips to Florida: walkthroughs, paperwork, and closing can all be handled remotely</span>', '<b>Familia fuera del estado</b><span>Sin viajes a Florida: las visitas, el papeleo y el cierre se pueden hacer a distancia</span>'),
    ('<b>Tenants, holdovers, or vacancy</b><span>We buy occupied or empty, and take on the leases and the tenants</span>', '<b>Inquilinos, contratos vencidos o desocupada</b><span>Compramos ocupada o vacía, y asumimos los contratos y los inquilinos</span>'),
    ('<b>A mortgage still on the property</b><span>Payoffs are handled at closing out of the sale proceeds</span>', '<b>Una hipoteca pendiente</b><span>Se liquida al cierre con el dinero de la venta</span>'),
    ('<b>Back taxes, liens, or code issues</b><span>Resolved at or after closing, not your problem to fix first</span>', '<b>Impuestos atrasados, gravámenes o código</b><span>Se resuelven al cierre o después; no tiene que arreglarlos antes</span>'),
    ('<b>Deferred maintenance</b><span>No repairs, no cleanout, no dumpster. We buy it as it sits</span>', '<b>Mantenimiento pendiente</b><span>Sin reparaciones, sin vaciar, sin contenedores. La compramos tal como está</span>'),
    ('<b>Court approval required</b><span>We&rsquo;ll sign a contract that works with the court&rsquo;s timeline</span>', '<b>Se requiere aprobación del tribunal</b><span>Firmamos un contrato que se ajusta a los tiempos del tribunal</span>'),
    # steps
    ('<span class="kicker reveal">How an estate sale works with us</span>', '<span class="kicker reveal">Cómo funciona una venta de sucesión con nosotros</span>'),
    ('<h2 class="reveal">Four steps.<br/><span class="hl">No guesswork.</span></h2>', '<h2 class="reveal">Cuatro pasos.<br/><span class="hl">Sin adivinanzas.</span></h2>'),
    ('<h3>Tell us where things stand</h3><p>Whether probate is open or not, share the property and the situation. Everything stays confidential.</p><span class="time">One phone call</span>',
     '<h3>Cuéntenos cómo va todo</h3><p>Esté abierta o no la sucesión, compártanos la propiedad y la situación. Todo es confidencial.</p><span class="time">Una llamada</span>'),
    ('<h3>Get a written offer</h3><p>We walk the property (or tour it with you remotely) and send a clear written offer the family and attorney can review.</p><span class="time">Within 48 hours</span>',
     '<h3>Reciba una oferta por escrito</h3><p>Recorremos la propiedad (o la vemos con usted a distancia) y enviamos una oferta clara por escrito que la familia y el abogado puedan revisar.</p><span class="time">En 48 horas</span>'),
    ('<h3>We work with the attorney</h3><p>We coordinate with the estate&rsquo;s counsel on authority to sell, any court approval, and what title needs.</p><span class="time">On the court&rsquo;s timeline</span>',
     '<h3>Trabajamos con el abogado</h3><p>Coordinamos con el abogado de la sucesión la autoridad para vender, cualquier aprobación del tribunal y lo que necesite el título.</p><span class="time">Al ritmo del tribunal</span>'),
    ('<h3>Close and settle</h3><p>We close with a trusted title company. Payoffs come out at closing and the proceeds go to the estate.</p><span class="time">You choose the date</span>',
     '<h3>Cierre y liquidación</h3><p>Cerramos con una compañía de títulos de confianza. Las deudas se liquidan al cierre y el dinero va a la sucesión.</p><span class="time">Usted elige la fecha</span>'),
    # referrals
    ('<span class="kicker">For probate &amp; estate attorneys</span>', '<span class="kicker">Para abogados de sucesiones</span>'),
    ('<h2>Have a client with a <span class="hl">difficult property?</span></h2>', '<h2>¿Tiene un cliente con una <span class="hl">propiedad difícil?</span></h2>'),
    ('<p>Send it our way. We give your client a firm written offer, buy as-is with tenants and problems included, and work on your timeline, including court approval when it&rsquo;s required. You stay in control of the estate; we take the building off everyone&rsquo;s plate.</p>',
     '<p>Envíenosla. Le damos a su cliente una oferta firme por escrito, compramos tal como está, con inquilinos y problemas incluidos, y trabajamos a su ritmo, incluida la aprobación del tribunal cuando se requiera. Usted mantiene el control de la sucesión; nosotros le quitamos el edificio de encima a todos.</p>'),
    ('data-goal="Not sure yet">Refer a property <svg', 'data-goal="Aún no estoy seguro">Referir una propiedad <svg'),
    # faq
    ('<span class="kicker reveal">Probate questions</span>', '<span class="kicker reveal">Preguntas sobre sucesiones</span>'),
    ('<details><summary>Can you buy before probate is finished?</summary><p>Often, yes. Once the court appoints a personal representative (in Florida, through Letters of Administration), the estate can usually sign a contract to sell. Depending on the will and the type of administration, the sale may need court approval first. We&rsquo;ll structure our offer to fit, and the estate&rsquo;s attorney will confirm what&rsquo;s required.</p></details>',
     '<details><summary>¿Pueden comprar antes de que termine la sucesión?</summary><p>A menudo, sí. Una vez que el tribunal nombra a un representante personal (en Florida, mediante las Cartas de Administración, o <i>Letters of Administration</i>), la sucesión normalmente puede firmar un contrato de venta. Según el testamento y el tipo de administración, la venta puede requerir antes la aprobación del tribunal. Estructuramos nuestra oferta para adaptarnos, y el abogado de la sucesión confirmará lo que se necesita.</p></details>'),
    ('<details><summary>Do all the heirs have to agree?</summary><p>It depends on the will, the court&rsquo;s orders, and who has authority to sell. That&rsquo;s a question for the estate&rsquo;s attorney. What we can do is make the decision easy, with a firm written number, no repairs, no commissions, and a closing date that works for the family.</p></details>',
     '<details><summary>¿Tienen que estar de acuerdo todos los herederos?</summary><p>Depende del testamento, de las órdenes del tribunal y de quién tiene la autoridad para vender. Esa es una pregunta para el abogado de la sucesión. Lo que sí podemos hacer es facilitar la decisión, con una cifra firme por escrito, sin reparaciones, sin comisiones y con una fecha de cierre que le funcione a la familia.</p></details>'),
    ('<details><summary>We haven&rsquo;t opened probate yet. Is it too early to call?</summary><p>Not at all. Many families call us first to understand what the property is worth and what their options are. We can give you a number to plan around while the estate is opened.</p></details>',
     '<details><summary>Todavía no hemos abierto la sucesión. ¿Es muy pronto para llamar?</summary><p>Para nada. Muchas familias nos llaman primero para entender cuánto vale la propiedad y qué opciones tienen. Podemos darle una cifra para planificar mientras se abre la sucesión.</p></details>'),
    ('<details><summary>How long does probate take in Florida?</summary><p>It varies. Summary administration for smaller or older estates can move relatively quickly, while formal administration commonly takes several months to a year or more. A cash sale doesn&rsquo;t speed up the court, but it removes the time it would otherwise take to repair, list, and find a buyer.</p></details>',
     '<details><summary>¿Cuánto tarda una sucesión en Florida?</summary><p>Varía. La administración sumaria, para sucesiones más pequeñas o más antiguas, puede avanzar relativamente rápido, mientras que la administración formal suele tardar desde varios meses hasta un año o más. Una venta en efectivo no acelera al tribunal, pero elimina el tiempo que tomaría reparar, listar y encontrar un comprador.</p></details>'),
    ('<details><summary>The property is in a trust. Do we need probate?</summary><p>Usually not. Property properly held in a trust can often be sold by the trustee without going through probate, which can make for a much faster sale. Your attorney can confirm.</p></details>',
     '<details><summary>La propiedad está en un fideicomiso. ¿Necesitamos una sucesión?</summary><p>Normalmente no. Una propiedad debidamente incluida en un fideicomiso a menudo puede venderla el fiduciario sin pasar por sucesión, lo que puede hacer la venta mucho más rápida. Su abogado puede confirmarlo.</p></details>'),
    ('<details><summary>Who handles the property until it sells?</summary><p>Once we&rsquo;re under contract, we work with you on access and tenants. After closing, it&rsquo;s entirely ours: management, tenants, repairs, and any cleanup.</p></details>',
     '<details><summary>¿Quién se ocupa de la propiedad hasta que se venda?</summary><p>Una vez firmado el contrato, coordinamos con usted el acceso y los inquilinos. Después del cierre, todo es nuestro: la administración, los inquilinos, las reparaciones y cualquier limpieza.</p></details>'),
    ('<details><summary>Is Vendí a law firm?</summary><p>No. Vendí buys and brokers real estate. We don&rsquo;t give legal advice or represent the estate. We work alongside the estate&rsquo;s own attorney, and our team&rsquo;s background in title, mortgage, and brokerage helps the real estate side go smoothly.</p></details>',
     '<details><summary>¿Vendí es un bufete de abogados?</summary><p>No. Vendí compra y comercializa bienes raíces. No damos asesoría legal ni representamos a la sucesión. Trabajamos junto al abogado de la sucesión, y la experiencia de nuestro equipo en títulos, hipotecas y corretaje ayuda a que la parte inmobiliaria avance sin tropiezos.</p></details>'),
    ('<p class="disclaim reveal">Vend&iacute; is a real estate buyer and brokerage, not a law firm, and nothing on this page is legal advice. Every estate is different. Please consult the estate&rsquo;s attorney about probate requirements and authority to sell.</p>',
     '<p class="disclaim reveal">Vend&iacute; es un comprador y una correduría de bienes raíces, no un bufete de abogados, y nada en esta página constituye asesoría legal. Cada sucesión es diferente. Consulte con el abogado de la sucesión sobre los requisitos del proceso y la autoridad para vender.</p>'),
    # CTA
    ('<h2 class="reveal">Let&rsquo;s make the property the easy part.</h2>', '<h2 class="reveal">Hagamos que la propiedad sea la parte fácil.</h2>'),
    ('<ul class="cta-points reveal"><li>Any stage of probate</li><li>Tenants and contents included</li><li>Proceeds paid to the estate</li></ul>',
     '<ul class="cta-points reveal"><li>Cualquier etapa de la sucesión</li><li>Con inquilinos y contenido incluidos</li><li>El dinero va a la sucesión</li></ul>'),
    ('class="btn btn-ink">Talk to us about the estate <svg', 'class="btn btn-ink">Hablemos de la sucesión <svg'),
    ('class="btn btn-line">Text us</a>', 'class="btn btn-line">Envíenos un texto</a>'),
]


def translate(src, dst, pairs, en_url, es_url):
    s = open(os.path.join(ROOT, src), encoding='utf-8').read()
    # drop the English page's own "Español" switch before translating
    s = re.sub(r'<a href="[^"]*" class="lang" hreflang="es" lang="es">Español</a>\n\s*', '', s)
    s = re.sub(r' <a href="[^"]*" class="lang-top" hreflang="es" lang="es">Español</a>', '', s)
    for en, es in pairs:
        if en not in s:
            sys.exit(f'{src}: missing English string: {en[:90]!r}')
        s = s.replace(en, es)
    for en, es in COMMON:  # shared header/form/footer strings; not every page has every one
        s = s.replace(en, es)
    # select options: Spanish label, English value (lead emails stay in English)
    for en, es in OPT_TYPE + OPT_GOAL:
        s = s.replace(f'<option>{en}</option>', f'<option value="{en}">{es}</option>')
        s = s.replace(f'data-type="{en}"', f'data-type="{es}"')
    s = s.replace('data-goal="Sell for cash"', 'data-goal="Vender en efectivo"')
    # paths from /es/
    s = s.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')
    # language switch: link back to English
    s = s.replace('<a href="#offer" class="btn btn-signal">Mi oferta</a>',
                  f'<a href="../{en_url}" class="lang" hreflang="en" lang="en">English</a>\n      <a href="#offer" class="btn btn-signal">Mi oferta</a>')
    s = s.replace('envíenos un texto al <a href="sms:+13057351709">(305) 735-1709</a>.',
                  f'envíenos un texto al <a href="sms:+13057351709">(305) 735-1709</a>. <a href="../{en_url}" class="lang-top" hreflang="en" lang="en">English</a>')
    leftover = [m for m in re.findall(r'>([^<>]*[A-Za-z][^<>]*)<', s)
                if re.search(r'\b(the|and|your|our|we|you|with|for|to)\b', m)]
    if leftover:
        print(f'{dst}: check possible leftover English:', leftover[:12])
    open(os.path.join(ROOT, dst), 'w', encoding='utf-8').write(s)


def add_switch_en(src, es_url):
    """English page: add Español link in nav and top bar, plus hreflang tags."""
    p = os.path.join(ROOT, src)
    s = open(p, encoding='utf-8').read()
    if 'class="lang"' not in s:
        s = s.replace('<a href="#offer" class="btn btn-signal">Get My Offer</a>',
                      f'<a href="{es_url}" class="lang" hreflang="es" lang="es">Español</a>\n      <a href="#offer" class="btn btn-signal">Get My Offer</a>', 1)
        s = s.replace('or text us at <a href="sms:+13057351709">(305) 735-1709</a>.',
                      f'or text us at <a href="sms:+13057351709">(305) 735-1709</a>. <a href="{es_url}" class="lang-top" hreflang="es" lang="es">Español</a>', 1)
    open(p, 'w', encoding='utf-8').write(s)


def hreflang(path, en_abs, es_abs):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    if 'hreflang="es" href' not in s:
        tags = (f'<link rel="alternate" hreflang="en" href="{en_abs}" />\n'
                f'<link rel="alternate" hreflang="es" href="{es_abs}" />\n'
                f'<link rel="alternate" hreflang="x-default" href="{en_abs}" />\n')
        s = s.replace('<meta name="theme-color"', tags + '<meta name="theme-color"', 1)
    open(p, 'w', encoding='utf-8').write(s)


translate('index.html', 'es/index.html', INDEX, 'index.html', 'es/index.html')
translate('probate.html', 'es/probate.html', PROBATE, 'probate.html', 'es/probate.html')
add_switch_en('index.html', 'es/index.html')
add_switch_en('probate.html', 'es/probate.html')
for en, es, en_abs, es_abs in [('index.html', 'es/index.html', 'https://vendicre.com/', 'https://vendicre.com/es/'),
                               ('probate.html', 'es/probate.html', 'https://vendicre.com/probate.html', 'https://vendicre.com/es/probate.html')]:
    hreflang(en, en_abs, es_abs)
    hreflang(es, en_abs, es_abs)
print('ok')
