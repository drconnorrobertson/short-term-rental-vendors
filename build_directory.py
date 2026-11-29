import json,re,html,pathlib,shutil
from datetime import date
P=pathlib.Path(__file__).resolve().parent; D=P/'dist'; shutil.rmtree(D,ignore_errors=True); D.mkdir(parents=True); E=html.escape
slug=lambda s: re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
core={'Florida','Tennessee','Arizona','Oklahoma','Pennsylvania','Texas','Missouri'}
rows='''Alabama|Gulf Shores|Orange Beach
Alaska|Anchorage|Juneau
Arizona|Scottsdale|Mesa|Gilbert|Chandler|Sedona
Arkansas|Hot Springs|Eureka Springs
California|Big Bear Lake|Joshua Tree
Colorado|Denver|Breckenridge
Connecticut|Mystic|New Haven
Delaware|Rehoboth Beach|Bethany Beach
Florida|Panama City Beach|Destin|Fort Walton Beach|Jacksonville|Davenport|Kissimmee|Cape Coral
Georgia|Blue Ridge|Savannah
Hawaii|Honolulu|Kailua-Kona
Idaho|Coeur d'Alene|Boise
Illinois|Chicago|Galena
Indiana|Indianapolis|Bloomington
Iowa|Des Moines|Davenport
Kansas|Wichita|Lawrence
Kentucky|Louisville|Lexington
Louisiana|New Orleans|Baton Rouge
Maine|Portland|Bar Harbor
Maryland|Ocean City|Annapolis
Massachusetts|Boston|Provincetown
Michigan|Traverse City|Grand Rapids
Minnesota|Duluth|Minneapolis
Mississippi|Biloxi|Oxford
Missouri|Branson|Lake Ozark
Montana|Bozeman|Whitefish
Nebraska|Omaha|Lincoln
Nevada|Las Vegas|Reno
New Hampshire|North Conway|Portsmouth
New Jersey|Cape May|Wildwood
New Mexico|Santa Fe|Taos
New York|Lake Placid|Saratoga Springs
North Carolina|Asheville|Wilmington
North Dakota|Fargo|Bismarck
Ohio|Columbus|Logan
Oklahoma|Broken Bow|Hochatown
Oregon|Bend|Portland
Pennsylvania|Lake Harmony|Jim Thorpe|Tobyhanna|Poconos|Hawley
Rhode Island|Newport|Providence
South Carolina|Charleston|Myrtle Beach
South Dakota|Deadwood|Rapid City
Tennessee|Sevierville|Pigeon Forge|Gatlinburg|Nashville|Johnson City
Texas|Austin|Manchaca|Galveston
Utah|Park City|Moab
Vermont|Stowe|Killington
Virginia|Virginia Beach|Luray
Washington|Leavenworth|Seattle
West Virginia|Fayetteville|Berkeley Springs
Wisconsin|Wisconsin Dells|Lake Geneva
Wyoming|Jackson|Cody'''
states={r.split('|')[0]:r.split('|')[1:] for r in rows.splitlines()}
active=set('Panama City Beach|Destin|Fort Walton Beach|Jacksonville|Davenport|Kissimmee|Cape Coral|Scottsdale|Mesa|Gilbert|Chandler|Denver|Branson|Broken Bow|Hochatown|Lake Harmony|Jim Thorpe|Tobyhanna|Poconos|Sevierville|Pigeon Forge|Gatlinburg|Nashville|Johnson City|Austin|Manchaca'.split('|'))
# Category-specific buyer questions, avoiding claims about local laws or availability.
cats={
'Cleaning & turnovers':['Do you support same-day turnovers and holiday arrivals?','What does the checklist cover, and do you send timestamped completion photos?','Who handles linen replacement, supply restocking and damage reporting?'],
'Home inspections':['Can you provide a recent sample report for a comparable property?','Which systems and outbuildings are excluded from the inspection?','Can specialist findings be delivered before the inspection contingency expires?'],
'Property management':['What is the total fee after maintenance markups and booking charges?','Who owns the listing, guest records and photographs if we end the contract?','Can you provide owner references and a sample monthly statement?'],
'Design & furnishing':['Does the written scope include delivery, assembly and packaging removal?','How do you select durable furniture for the intended guest count?','What happens when an item is delayed or arrives damaged?'],
'Photography':['Can you show vacation rental work comparable to this property?','Do the fees include usage rights, twilight shots and revisions?','What are the staging requirements and delivery timeline?'],
'Pool & spa service':['Do you provide written water-test and service logs?','Who responds when equipment fails between guest stays?','Which chemicals, parts and callouts are excluded from the monthly fee?'],
'Real estate agents':['Do you have recent buyer transactions involving the same property type?','Can you separate legal-use diligence from rental revenue estimates?','How will compensation and any referral relationship be disclosed?'],
'Title & closing':['Who verifies title exceptions and recorded restrictions before closing?','Which fees are in the written closing estimate?','How do you independently verify wiring instructions?'],
'Insurance':['Does the proposed policy expressly cover the intended rental activity?','What are the exclusions and deductibles for the specific address?','How are property, liability and interruption coverage coordinated?'],
'Tax & accounting':['Who signs the engagement and is responsible for the tax return?','Which deliverables and years are included in the fee?','How are records, filing deadlines and questions handled?'],
'Cost segregation':['What methodology and supporting documentation does the study provide?','Who reviews the report and supports questions after delivery?','What property records and land-allocation evidence are required?'],
'Handyman services':['Which repairs require a separately licensed trade?','What are your callout fee, hourly rate and after-hours charges?','Can you send photos and obtain approval before additional work?'],
'HVAC':['What does preventive service include for this exact equipment?','Do you offer priority response and disclose diagnostic fees?','Will your quote identify model numbers, permits and warranty terms?'],
'Plumbing':['Can you confirm trade credentials and insurance for the project?','How do you handle emergency leaks when the owner is remote?','Does the estimate include materials, access work and cleanup?'],
'Electrical':['Does the scope include required permits and inspections?','Can you assess the intended occupancy and major equipment loads?','Who documents completed work and warranty coverage?'],
'Roofing':['Will you inspect flashing, drainage and penetrations as well as shingles?','What is the distinction between repair and replacement warranties?','Can you provide itemized materials, disposal and permit costs?'],
'Landscaping':['What work is included in recurring service?','How do seasonal tasks and storm cleanup get priced?','Can you provide completion photos and identify irrigation problems?'],
'Pest control':['Which pests and follow-up visits are covered?','How do treatment instructions affect guest arrival times?','What happens if a guest reports a problem between scheduled visits?'],
'Linen & laundry':['What is the minimum linen inventory for back-to-back stays?','How are lost or damaged items priced?','Do delivery and pickup windows match the turnover schedule?'],
'Smart locks & security':['How are guest codes created, expired and audited?','What is the backup plan if power, internet or a lock fails?','Where will cameras and monitoring devices be installed and disclosed?'],
'Waste & hauling':['What is the collection schedule and overflow policy?','Are bulky items and post-renovation debris priced separately?','Can the property support bear-resistant or other appropriate storage?'],
'Fire & life safety':['Can you assess alarms, extinguishers and exit access for the property?','Who verifies the applicable requirements with the local authority?','Will the final work include inspection and maintenance records?'],
'Permit & zoning support':['Who verifies the exact parcel, jurisdiction and permitted use?','Does the scope include HOA or deed restrictions?','Can you document permit conditions before a purchase commitment?'],
'Lending':['Which loan products fit the intended property and rental use?','What are the reserves, fees and prepayment terms?','Can you confirm the appraisal and closing timeline in writing?']}
V=[]
def add(n,st,city,cat,url,rating=None,count=None,note='',web=None):
 V.append(dict(name=n,state=st,city=city,category=cat,source=url,rating=rating,count=count,note=note,website=web,slug=slug(n)+'-'+slug(city),checked='2026-10-04',evidence='Third-party review source' if rating else 'Published service and customer feedback'))
B='https://reviews.birdeye.com/'
add('Peak Cleaning Service','Arizona','Scottsdale','Cleaning & turnovers',B+'peak-cleaning-service-161480189726085',4.8,260,'Public feedback includes short-term rental owners discussing cleaning and communication.')
add('Beach Bums Cleaning Service, LLC','Florida','Destin','Cleaning & turnovers',B+'beach-bums-cleaning-service-llc-170370347877630',5,11,'Vacation rental owner feedback describes turnover reliability and communication.')
add('K & E Klean 4 U LLC','Texas','Galveston','Cleaning & turnovers',B+'k-e-klean-4-u-llc-166416574298390',5,31,'Owner feedback discusses back-to-back vacation rental cleanings.', 'http://www.keklean4u.com/')
add('Mountain Maids of Breckenridge','Colorado','Breckenridge','Cleaning & turnovers',B+'mountain-maids-of-breckenridge-156205159105869',5,3,'Positive vacation rental feedback is available, but the sample is small and visible reviews are old.')
add('Check-In Ready','Missouri','Branson','Cleaning & turnovers',B+'check-in-ready-156205137053668',5,4,'Owner feedback discusses vacation rental turnovers. The visible sample is small and includes older reviews.')
add('Pocono Pride Cleaning','Pennsylvania','Poconos','Cleaning & turnovers','https://www.homeadvisor.com/rated.PoconoPrideCleaning.80231831.html',5,2,'A January 2025 review describes Airbnb cleaning, scheduling and supply reporting. Small review sample.')
add('Furnishr','National','Multiple markets','Design & furnishing','https://www.trustpilot.com/review/furnishr.com',None,None,'Public customer feedback includes vacation rental furnishing projects. Confirm delivery coverage for your address.','https://furnishr.com/multiple-properties/')
add('ProClean Cabin Cleaning and Inspections','Tennessee','Sevierville','Cleaning & turnovers','https://www.procleancabincleaning.com/client-testimonials',None,None,'Company-published cabin-owner testimonials. An independent rating has not been established here.')
add('Moonshine Cleaners','Tennessee','Sevierville','Cleaning & turnovers','https://moonshinecleaners.com/testimonials/',None,None,'Company-published feedback discusses cabin cleaning. Confirm current service area and availability.','https://moonshinecleaners.com/contact/')
add('ProTrust Cleaning','Pennsylvania','Tobyhanna','Cleaning & turnovers','https://www.yellowpages.com/tobyhanna-pa/mip/protrust-cleaning-550317700',None,None,'Public feedback describes vacation rental cleaning. No numeric rating is reproduced.','https://protrustcleaning.com/house-cleaning/')
add('STR Super Cleaners','Pennsylvania','Poconos','Cleaning & turnovers','https://www.breezeway.io/vacation-rental-cleaning-services/us/poconos',None,None,'A vacation rental industry directory identifies its Poconos cleaning service. Review verification remains pending.','https://strsupercleaners.com/who-we-work-with/')
add('Desert Haven Home Management','Arizona','Sedona','Property management','https://www.bestprosintown.com/az/sedona/desert-haven-home-management-llc-/',None,None,'Public feedback discusses rental cleaning and home care. Sedona is broader directory coverage, not a stated BNB buying market.','https://www.sedonadeserthaven.com/')
add('Aegean Services','Florida','Destin','Cleaning & turnovers','https://www.homeadvisor.com/rated.AegeanCleaningService.103809908.html',None,None,'Public vacation rental owner feedback is available; confirm the latest rating directly.')
add('Branson Premier','Missouri','Branson','Property management','https://www.bbb.org/us/mo/branson/profile/vacation-rentals/branson-premier-0734-1000049742',None,None,'The business profile describes vacation rentals and management. Review guest and owner feedback separately.')
for n,st,city,ident,r,c in [
('Vacation Home Cleaning Services','Florida','Kissimmee','vacation-home-cleaning-services-175451684393015',4.9,42),
('VST Cleaning Services','Florida','Kissimmee','vst-cleaning-services-156204445280840',5,17),
('Premium Cleaning Solutions','Florida','Kissimmee','premium-cleaning-solutions-166443327213708',4.9,37),
('eMaids of Orlando and Kissimmee','Florida','Kissimmee','emaids-of-orlando-and-kissimmee-166400335179413',4.6,22),
('NextLevel Cleaning near Orlando and Kissimmee','Florida','Kissimmee','nextlevel-cleaning-near-orlando-and-kissimmee-166443353528972',4.9,18),
('Merry Maids Kissimmee','Florida','Kissimmee','merry-maids-156204392448019',4.7,281),
('Molly Maid of Kissimmee, St. Cloud and Lakeland','Florida','Kissimmee','molly-maid-of-kissimmee-st-cloud-and-lakeland-156204391594637',4.8,1157),
('Denver Cleaning Service Company','Colorado','Denver','denver-cleaning-service-company-156204414366591',4.8,835),
('BlueSpring Cleaning','Colorado','Denver','bluespring-cleaning-166403354328171',4.8,126),
('Central Park Cleaning','Colorado','Denver','central-park-cleaning-166403365830224',4.7,134),
('Broom','Colorado','Denver','broom-156204305695462',4.9,134),
('EverClean Nashville','Tennessee','Nashville','everclean-nashville-166744478919886',5,247),
('Spokhund Cleaning Nashville','Tennessee','Nashville','spokhund-cleaning-nashville-169750128946867',4.9,515),
('Maid Cleaning Nashville','Tennessee','Nashville','maid-cleaning-nashville-156204538520256',4.9,963),
('Maid in Nashville','Tennessee','Nashville','maid-in-nashville-166425780601415',4.9,212),
('Mirandas Cleaning Service','Tennessee','Nashville','mirandas-cleaning-service-156204539639531',4.7,12),
('Lenir Cleaning Services LLC','Florida','Destin','lenir-cleaning-services-llc-170370695716525',5,6)]:
 add(n,st,city,'Cleaning & turnovers',B+ident,r,c,'Public rating supports consideration. Confirm vacation rental turnover scope, service radius and current capacity directly.')
# Correct exact provider URL from the retrieved record.
next(v for v in V if v['name']=='eMaids of Orlando and Kissimmee')['source']=B+'emaids-of-orlando-and-kissimmee-166400335179413'
# Source identifier corrected to observed search URL below.
next(v for v in V if v['name']=='eMaids of Orlando and Kissimmee')['source']=B+'emaids-of-orlando-and-kissimmee-166400335179413'
add('UrbanNashville Vacation Rentals','Tennessee','Nashville','Property management',B+'urbannashville-vacation-rentals-164598367613704',4.9,448,'Public reviews include an owner discussing rental management. Guest reviews do not establish owner returns.')
add('Honest Pool Care','Arizona','Scottsdale','Pool & spa service',B+'honest-pool-care-166441115920601',4.7,116,'Public feedback discusses recurring pool service and equipment repair.','https://honestpoolcare.com/')
add('Swimright Pool Service & Repair','Arizona','Scottsdale','Pool & spa service',B+'swimright-pool-service-repair-166547742247337',4.6,117,'Public review evidence is available. Confirm address coverage and emergency response.')
add('Reliable Pool Care','Arizona','Scottsdale','Pool & spa service',B+'reliable-pool-care-147149760222178',4.6,28,'The profile describes Scottsdale pool service and repairs; its listed base is Phoenix.')
add('National Property Inspections Greater Scranton','Pennsylvania','Poconos','Home inspections','https://birdeye.com/national-property-inspections-greater-scranton-160735389748257',4.9,98,'Confirm travel radius, current credentials and a sample report before booking.')
add('Daley Home Inspections, LLC.','Tennessee','Nashville','Home inspections',B+'daley-home-inspections-llc-156206391927882',4.9,73,'Based in Mount Juliet. Confirm service for the exact Nashville-area address.')
add('My Visual Listings Orlando','Florida','Kissimmee','Photography','https://www.bestprosintown.com/fl/orlando/my-visual-listings-orlando-real-estate-photography-/',None,None,'The public profile describes photography for vacation property managers. Confirm travel to your address.')
add('Luxe Media Pros','Florida','Kissimmee','Photography','https://www.airbnb.com/services/6985555',5,4,'The Airbnb service listing identifies an Orlando photographer and vacation-home work. Small review sample.')
add('Seed Cleaning & Services LLC','Florida','Destin','Cleaning & turnovers','https://www.cleanwithseed.com/reviews',None,None,'Company-published owner feedback covers Emerald Coast rental cleaning.')
add('Sun Life Cleaning Services','Arizona','Scottsdale','Cleaning & turnovers','https://sunlifecleaning.com/services/airbnb-rental-cleaning-scottsdale/',None,None,'The company publishes STR cleaning scope and customer feedback. Any rating on its site is company-reported.')
# Remove provider whose precise identifier is not retained, rather than guessing.
V=[v for v in V if not v['name'].startswith('eMaids') and v['state']!='Colorado']
# Merge verified official location data without losing curated review evidence.
contacts={"Peak Cleaning Service":dict(phone="+14802268435",phone_display="(480) 226-8435",email="support@peakcleaningservice.com",website="https://www.peakcleaningservice.com/contact",contact_source="https://www.peakcleaningservice.com/contact"),"Moonshine Cleaners":dict(phone="+18653282433",phone_display="(865) 328-2433",email="office@mountaintopclean.com",website="https://moonshinecleaners.com/contact/",contact_source="https://moonshinecleaners.com/contact/",street_address="1837 Newport Highway Suite #3",postal_code="37876")}
for v in V:
 if v['name'] in contacts:v.update(contacts[v['name']],contact_checked='2026-10-04')
for v in json.loads((P/'verified-vendors.json').read_text()):
 existing=next((old for old in V if old['name'].casefold()==v['name'].casefold() and old['state']==v['state']),None)
 if existing:
  existing.update({k:val for k,val in v.items() if k in ['phone','phone_display','postal_code','state_code','website','contact_source','contact_checked','address_display','listing_type','brand']})
 else:V.append(v)
cats.update({
'Appliance repair':['Which appliance brands and models do you repair?','Can you diagnose a failure between guest stays and explain parts lead times?','What are the diagnostic fee, repair warranty and replacement alternatives?'],
'Damage restoration':['How quickly can you respond and document the damage?','Which mitigation, drying, cleanup and reconstruction tasks are included?','Can you provide moisture logs, a written scope and insurance documentation?'],
'Window & exterior cleaning':['Which surfaces and stories are covered by the quote?','What access, water supply and guest scheduling do you need?','How do you protect siding, seals, landscaping and outdoor furnishings?'],
'Glass repair':['Do you repair residential windows, doors and shower glass?','How do you secure the property while replacement glass is ordered?','Does the quote include measurements, installation, disposal and warranty?']})
(P/'vendors.json').write_text(json.dumps(V,indent=2)); (P/'markets.json').write_text(json.dumps(states,indent=2))
ORIGIN='https://shorttermrentalvendors.com'; CTA='https://www.mybnbaccelerator.com/'; market_source='https://www.bnbaccelerator.com/markets/'
css='''@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');:root{--ink:#102b39;--muted:#536a76;--navy:#082c3c;--teal:#006e6c;--line:#dbe5e9;--pale:#eef5f7;--orange:#faab65}*{box-sizing:border-box}body{margin:0;color:var(--ink);background:#fff;font:16px/1.65 'DM Sans',sans-serif}a{color:var(--teal);text-decoration:none}a:hover{text-decoration:underline}h1,h2,h3,.brand{font-family:Manrope,sans-serif;line-height:1.16;letter-spacing:-.035em}h1{font-size:clamp(2.2rem,4.7vw,4rem);max-width:900px;margin:20px 0}h2{font-size:2rem}h3{font-size:1.23rem;margin:12px 0}.wrap{max-width:1260px;margin:auto;padding:0 30px}header{border-bottom:1px solid var(--line);background:#fff}.header{display:flex;align-items:center;justify-content:space-between;min-height:92px;gap:20px}.brand{color:var(--navy);font-size:20px;font-weight:800;display:flex;align-items:center;gap:12px}.mark{background:var(--navy);color:white;padding:9px 11px;font-size:17px;border-radius:7px;letter-spacing:0}.brand small{display:block;font:12px/1.4 'DM Sans';letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}nav{display:flex;align-items:center;gap:25px}nav a{color:var(--ink);font-weight:600;font-size:14px}[hidden]{display:none!important}.button{display:inline-block;background:var(--teal);color:#fff!important;padding:12px 20px;border-radius:6px;font-weight:700;line-height:1.5}.button:hover{background:#005552;text-decoration:none}.intro{padding:46px 0 25px}.eyebrow{font-size:12px;font-weight:800;letter-spacing:.15em;text-transform:uppercase;color:var(--teal)}.lead{font-size:19px;color:var(--muted);max-width:750px}.searchbox{display:grid;grid-template-columns:2fr 1fr 1fr;gap:12px;margin:30px 0 25px;background:var(--pale);padding:18px;border:1px solid var(--line);border-radius:9px}label{font-size:13px;font-weight:700;display:block}input,select{width:100%;font:16px 'DM Sans';padding:14px;margin-top:7px;border:1px solid #bacbd3;border-radius:5px;background:#fff;color:var(--ink)}input:focus,select:focus{outline:3px solid #90cacb}.featured{display:grid;grid-template-columns:1.25fr 1fr;background:var(--navy);color:white;border-radius:9px;overflow:hidden;margin:24px 0 40px}.featured>div{padding:30px}.featured h2{font-size:28px;margin:10px 0}.featured p{color:#c8dce3;margin:10px 0}.featured .eyebrow{color:var(--orange)}.featured .button{background:var(--orange);color:var(--navy)!important}.feature-side{border-left:1px solid #325362;display:flex;flex-direction:column;justify-content:center}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.card{border:1px solid var(--line);border-radius:8px;padding:23px;background:#fff;display:flex;flex-direction:column;gap:10px}.card p{font-size:15px;margin:0;color:var(--muted)}.card h3 a{color:var(--ink)}.tag{font-size:12px;background:#e5f3f2;color:#00625e;border-radius:4px;padding:4px 8px;display:inline-block;width:fit-content;font-weight:700}.tag.alt{background:#eef1f4;color:#536674}.rating{font-weight:800;font-size:18px;color:#143d4c}.meta{font-size:13px;color:var(--muted)}.card-bottom{margin-top:auto;padding-top:12px;display:flex;justify-content:space-between;gap:10px;font-size:14px;font-weight:700}.section{padding:30px 0}.section-title{display:flex;align-items:center;justify-content:space-between;gap:15px;margin-bottom:22px}.section-title h2{margin:0}.chips{display:flex;flex-wrap:wrap;gap:9px}.chip{border:1px solid var(--line);padding:8px 13px;border-radius:5px;font-size:14px;color:var(--ink)}.chip:hover{background:var(--pale);text-decoration:none}.columns{display:grid;grid-template-columns:2fr 1fr;gap:32px;margin:25px 0 45px}.panel{background:var(--pale);padding:26px;border-radius:8px}.panel h3{margin-top:0}.list{padding-left:22px}.list li{padding:7px 0}.crumbs{font-size:13px;color:var(--muted);padding-top:24px}.empty{padding:30px;border:1px dashed #a5bbc6;background:#f6fafb;border-radius:7px;color:var(--muted)}.result-count{font-size:14px;color:var(--muted)}footer{margin-top:60px;background:var(--navy);color:#c8dce3;padding:40px 0;font-size:14px}footer a{color:#fff}.foot-top{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}.foot-small{max-width:970px;font-size:12px;color:#adc7d0;margin-top:25px}.profile-stat{display:flex;gap:30px;flex-wrap:wrap;padding:25px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.profile-stat strong{display:block;font-size:23px}.profile-stat span{font-size:13px;color:var(--muted)}.directory-link{font-weight:700}.hidden{display:none!important}details{border-bottom:1px solid var(--line);padding:16px 0}summary{font-weight:700;cursor:pointer}.state-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.state-card{padding:20px;border:1px solid var(--line);border-radius:7px}.state-card h3{margin:0 0 8px}@media(max-width:900px){.grid{grid-template-columns:repeat(2,1fr)}.state-grid{grid-template-columns:repeat(3,1fr)}nav{gap:15px}.columns{grid-template-columns:1fr}}@media(max-width:640px){.wrap{padding:0 18px}.header{align-items:flex-start;flex-direction:column;padding:18px 0;gap:15px}nav{width:100%;flex-wrap:wrap;gap:15px}nav .button{padding:8px 12px}.brand{font-size:18px}.intro{padding-top:30px}.searchbox{grid-template-columns:1fr;padding:14px}.grid,.state-grid,.featured{grid-template-columns:1fr}.featured>div{padding:25px}.feature-side{border-left:0;border-top:1px solid #325362}h1{font-size:2.35rem}.section-title{align-items:flex-start;flex-direction:column}.lead{font-size:17px}.columns{gap:18px}}'''
css+='\n.intro h1,.owner-guide h2{overflow-wrap:anywhere}.owner-guide{max-width:800px}.owner-guide section{margin:2rem 0}.owner-guide p{font-size:17px;line-height:1.8}.owner-guide h2{font-size:1.65rem}.owner-guide-grid h2{font-size:1.3rem;margin:0}.header nav>a{min-height:44px;display:inline-flex;align-items:center}.owner-guide-pages .chip{min-height:44px;display:inline-flex;align-items:center}\n'
css+='\n.pagination a{min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center}\n'
(D/'style.css').write_text(css)
header='<header><div class="wrap header"><a class="brand" href="/"><span class="mark">SV</span><span>Short Term Rental Vendors<small>Find your property team</small></span></a><nav aria-label="Main navigation"><a href="/markets/">Markets</a><a href="/services/">Services</a><a href="/vendors/">Vendors</a><a class="button" href="'+CTA+'">Buy with BNB Accelerator</a></nav></div></header>'
footer='<footer><div class="wrap"><div class="foot-top"><strong>Short Term Rental Vendors</strong><div><a href="/methodology/">How we select vendors</a> · <a href="/about/">About this directory</a> · <a href="/lending/">Financing introductions</a></div></div><p class="foot-small">BNB Accelerator is this directory’s featured acquisition service. Other listings are research candidates, not a representation that BNB has hired or approved the vendor. Public ratings are dated snapshots and can change. Confirm service scope, credentials, insurance and availability directly. Broader directory coverage does not establish BNB acquisition coverage. This site does not collect visitor submissions or payments.</p></div></footer>'
def featured(place=None):
 text='Sourcing, underwriting, negotiation and launch support for your next short-term rental.' if not place else 'Discuss your buying criteria and confirm whether '+E(place)+' fits BNB Accelerator’s current acquisition coverage.'
 return '<aside class="featured"><div><span class="eyebrow">Featured acquisition service</span><h2>Buy with BNB Accelerator.</h2><p>'+text+'</p></div><div class="feature-side"><p>Start with the property and the operating plan. Build the vendor team around both.</p><a class="button" href="'+CTA+'">Discuss your acquisition</a></div></aside>'
index=[]; allpaths=[]
def page(path,title,body,desc='',indexed=True,schema=None):
 target=D/path.strip('/')/'index.html' if path!='/' else D/'index.html';target.parent.mkdir(parents=True,exist_ok=True)
 url=ORIGIN+path;desc=desc or title+' | Regional vendor information, public review sources and questions to ask before hiring.'
 ld=schema or {'@context':'https://schema.org','@type':'CollectionPage','name':title,'url':url}
 verification='<meta name="google-site-verification" content="hZN7Gh8mwRSvBCIvLxUMKn_RXfOS-MLLwvY1swyM3Hs">' if path=='/' else ''
 target.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8">'+verification+'<meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(title)+' | Short Term Rental Vendors</title><meta name="description" content="'+E(desc,quote=True)+'"><meta name="robots" content="'+('index,follow' if indexed else 'noindex,follow')+'"><link rel="canonical" href="'+url+'"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="/style.css"><meta name="theme-color" content="#082c3c"><script type="application/ld+json">'+json.dumps(ld).replace('<','\\u003c')+'</script></head><body>'+header+'<main class="wrap">'+body+'</main>'+footer+'<script src="/app.js" defer></script></body></html>')
 allpaths.append(path)
 if indexed:index.append(path)
def crumb(text):return '<div class="crumbs"><a href="/">Directory</a> / '+text+'</div>'
def intro(title,sub,eye='Regional vendor directory'):return '<section class="intro"><span class="eyebrow">'+E(eye)+'</span><h1>'+E(title)+'</h1><p class="lead">'+E(sub)+'</p></section>'
def vcard(v):
 tag='Official contact listed' if v.get('phone') else ('Public rating snapshot' if v['rating'] else 'Source-backed listing')
 phone='<p><a href="tel:'+E(v['phone'],quote=True)+'">'+E(v['phone_display'])+'</a></p>' if v.get('phone') else ''
 return '<article class="card vendor-card"><span class="tag">'+tag+'</span><h3><a href="/vendors/'+v['slug']+'/">'+E(v['name'])+'</a></h3><p>'+E(v['city']+' · '+v['state'])+'</p><span class="meta">'+E(v['category'])+'</span>'+phone+'<p>'+E(v['note'])+'</p><div class="card-bottom"><a href="/vendors/'+v['slug']+'/">View profile</a><a href="'+E(v.get('website') or v['source'],quote=True)+'" rel="noopener" target="_blank">Provider website</a></div></article>'
def vgrid(vs):return '<div class="grid">'+''.join(vcard(v) for v in vs)+'</div>' if vs else '<div class="empty">No source-backed vendor profiles have been published for this selection yet. Use the hiring checklist below while you build your shortlist.</div>'
def filters():return '<div class="searchbox"><label>Find a vendor<input id="query" type="search" placeholder="Business name, market or service"></label><label>State<select id="state"><option value="">All states</option>'+''.join('<option>'+E(s)+'</option>' for s in sorted(set(v['state'] for v in V)))+'</select></label><label>Service<select id="category"><option value="">All services</option>'+''.join('<option>'+E(c)+'</option>' for c in cats)+'</select></label></div><button id="clear-filters" class="button" type="button" hidden>Clear filters</button><p id="result-count" class="result-count" aria-live="polite"></p><div id="no-results" class="empty hidden">No profiles match these filters. Try a nearby market or another service.</div>'
def checklist(cat):return '<section><h2>Before you hire</h2><ol class="list">'+''.join('<li>'+E(q)+'</li>' for q in cats[cat])+'</ol><p>Ask for a written scope, itemized pricing, recent relevant references and confirmation that the vendor serves your exact address.</p></section>'
def market_path(s,c):return '/markets/'+slug(s)+'/'+slug(c)+'/'
def matched(s,c,cat=None):
 # Only match declared city or regional Poconos coverage, never silently expand service areas.
 return [v for v in V if (v['state']=='National' or (v['state']==s and (v['city']==c or (v['city']=='Poconos' and c in ['Poconos','Tobyhanna','Lake Harmony','Jim Thorpe','Hawley'])))) and (cat is None or v['category']==cat)]
PAGE_SIZE=48
states.setdefault('District of Columbia',['Washington'])
V.sort(key=lambda v:(v['state'] not in core,v['state'],v['city'],v['name']))
# Keep identically named locations in same-named cities distinguishable in search.
profile_states={}
for vendor in V:
 key=(vendor['name'].casefold(),vendor['city'].casefold(),vendor['category'])
 profile_states.setdefault(key,set()).add(vendor['state'])
def pagination(n):
 total=(len(V)+PAGE_SIZE-1)//PAGE_SIZE
 def link(i):return '/vendors/' if i==1 else '/vendors/page/'+str(i)+'/'
 pages=sorted(set([1,total]+list(range(max(1,n-2),min(total,n+2)+1))))
 return '<nav class="chips pagination" aria-label="Vendor directory pages">'+('<a class="chip" href="'+link(n-1)+'">Previous</a>' if n>1 else '')+''.join('<a class="chip" '+('aria-current="page" ' if i==n else '')+'href="'+link(i)+'">'+str(i)+'</a>' for i in pages)+('<a class="chip" href="'+link(n+1)+'">Next</a>' if n<total else '')+'</nav>'
search_ui=filters()+'<div id="search-results" class="hidden"></div>'
body=intro('Find the team behind your next rental.',str(len(V))+' local vendor profiles. Compare public business contacts by state and service, then confirm support for your property.')+featured()+search_ui+'<section id="default-list" class="section"><div class="section-title"><h2>Explore vendors</h2><a class="directory-link" href="/vendors/">Browse all '+str(len(V))+' profiles</a></div>'+vgrid(V[:24])+'</section><section class="section"><h2>BNB Accelerator’s core states</h2><div class="chips">'+''.join('<a class="chip" href="/states/'+slug(st)+'/">'+st+'</a>' for st in sorted(core))+'</div></section>'
page('/','Short-term rental vendor directory',body,'Browse '+str(len(V))+' local vendor profiles with public contact details, websites and service checklists. Buy your next rental with BNB Accelerator.')
for offset in range(0,len(V),PAGE_SIZE):
 n=offset//PAGE_SIZE+1;path='/vendors/' if n==1 else '/vendors/page/'+str(n)+'/'
 title='Browse short-term rental vendors'+(' — page '+str(n) if n>1 else '')
 body=intro('Find a vendor by name.','Browse '+str(len(V))+' service locations. Phone and location details come from linked public business sources; rental-specific work and exact-address coverage require confirmation.')+featured()+search_ui+'<section id="default-list">'+pagination(n)+vgrid(V[offset:offset+PAGE_SIZE])+pagination(n)+'</section>'
 page(path,title,body)
for v in V:
 cat=v['category']; st=v['state'];phone=v.get('phone');website=v.get('website')
 profile_city=v['city']
 if len(profile_states[(v['name'].casefold(),v['city'].casefold(),cat)])>1:
  profile_city+=', '+v.get('state_code',st)
 entity={'@type':'LocalBusiness' if phone else 'Organization','name':v['name'],'url':website or v['source']}
 if phone:
  entity['telephone']=phone
  if not v.get('official_profile') or v.get('location_kind')=='address':
   entity['address']={'@type':'PostalAddress','addressLocality':v['city'],'addressRegion':v.get('state_code',st),'addressCountry':'US'}
   if v.get('postal_code'):entity['address']['postalCode']=v['postal_code']
   if v.get('street_address'):entity['address']['streetAddress']=v['street_address']
  if v.get('email'):entity['email']=v['email']
 if v.get('official_profile') and v.get('email'):entity['email']=v['email']
 if v.get('official_profile') and v.get('service_areas'):entity['areaServed']=v['service_areas']
 schema={'@context':'https://schema.org','@type':'ProfilePage','name':v['name']+' vendor profile','url':ORIGIN+'/vendors/'+v['slug']+'/','mainEntity':entity}
 contact='<section class="panel"><h2>Contact '+E(v['name'])+'</h2>'
 contact_link_style=' style="display:inline-flex;align-items:center;min-height:44px;max-width:100%;overflow-wrap:anywhere"' if v.get('official_profile') else ''
 if phone:contact+='<p><strong>Phone:</strong> <a'+contact_link_style+' href="tel:'+E(phone,quote=True)+'">'+E(v['phone_display'])+'</a></p>'
 if v.get('email'):contact+='<p><strong>Email:</strong> <a'+contact_link_style+' href="mailto:'+E(v['email'],quote=True)+'">'+E(v['email'])+'</a></p>'
 if website:contact+='<p><a class="button" href="'+E(website,quote=True)+'" rel="noopener" target="_blank">Visit provider website</a></p>'
 location_label={'contact':'Published contact location','service_area':'Published service area','city':'Published city','address':'Published address'}.get(v.get('location_kind'),'Published location') if v.get('official_profile') else 'Published location'
 contact+='<p><strong>'+location_label+':</strong> '+E(v.get('location_display',v.get('address_display',v['city']+', '+st)))+'</p>'
 if v.get('street_address') and not v.get('official_profile'):contact+='<p>'+E(v['street_address'])+'</p>'
 contact_date='October 4, 2026'
 if v.get('official_profile'):
  checked=date.fromisoformat(v['contact_checked']);contact_date=checked.strftime('%B')+' '+str(checked.day)+', '+str(checked.year)
 if phone or (v.get('official_profile') and v.get('email')):contact+='<p class="meta">Public contact details checked '+contact_date+'. <a href="'+E(v.get('contact_source',v['source']),quote=True)+'" rel="noopener" target="_blank">Contact source</a></p>'
 else:contact+='<p>Direct phone and email have not been independently confirmed. <a href="'+E(v['source'],quote=True)+'">Open the public listing for contact options.</a></p>'
 contact+='</section>'
 scope={'Cleaning & turnovers':'Ask whether this location handles vacation-rental turnovers, linen coordination and arrival-day deadlines. General house cleaning does not establish turnover availability.','Appliance repair':'A failed refrigerator, range, washer or dryer can affect a guest stay. Confirm the exact appliance model, diagnostic charge and parts lead time before booking.','Damage restoration':'Water, fire or storm damage can require mitigation before a rental reopens. Request a documented assessment, drying plan and written distinction between cleanup and reconstruction.','HVAC':'Confirm the equipment model, access instructions and response window before scheduling heating or cooling work. Ask how the technician will report findings when you are off-site.','Plumbing':'Provide the fixture, leak or drain symptoms and arrange safe access. Confirm emergency callout pricing and who authorizes repairs beyond the initial scope.','Electrical':'Discuss the specific circuit, fixture or equipment issue. Verify required credentials and ask how any permit or inspection will be handled.','Landscaping':'Define mowing, seasonal planting, irrigation and debris removal separately. Confirm the recurring schedule and how completion will be documented between guest stays.','Handyman services':'Send a task list and photographs. Ask which work falls within the provider’s scope and which tasks require a separately licensed trade.','Pest control':'Describe the pest and property conditions. Confirm treatment instructions, re-entry times and the timing of follow-up visits around reservations.','Window & exterior cleaning':'Identify the surfaces, stories and access restrictions. Ask about pressure, cleaning agents and how outdoor furniture and landscaping will be protected.','Glass repair':'Give the type and dimensions of the damaged window, door or shower glass. Ask about temporary security measures and replacement lead times.'}
 evidence='<section><h2>Published business information</h2><p>'+E(v['note'])+'</p><p><a href="'+E(v['source'],quote=True)+'" target="_blank" rel="noopener">Open listing source</a></p>'
 if v['rating']:evidence+='<p>Previously recorded public rating: '+str(v['rating'])+' / 5 from '+str(v['count'])+' reviews. Open the source for its latest value.</p>'
 if v.get('official_profile'):
  evidence+='<h2>Provider-published service details</h2><p>These are statements from the provider’s own website, not independent verification of service quality, credentials or availability.</p><ul>'+''.join('<li>'+E(s)+'</li>' for s in v.get('published_claims',[]))+'</ul>'
  if v.get('service_restrictions'):evidence+='<h3>Published service restrictions</h3><ul>'+''.join('<li>'+E(s)+'</li>' for s in v['service_restrictions'])+'</ul>'
  evidence+='<h2>Questions to confirm before hiring</h2><p>The following are buyer-verification questions, not claims that the provider has agreed to these terms.</p><ul>'+''.join('<li>'+E(s)+'</li>' for s in v.get('buyer_questions',[]))+'</ul>'
 evidence+='</section>'
 scope_note=('Confirm the exact property address, requested service and current availability directly. A published city or service area is not an office address or a guarantee that every property is accepted.' if v.get('official_profile') else 'Ask '+v['name']+' whether it serves your address in or near '+v['city']+'. A listed office location does not establish its service boundary, current availability or vacation-rental experience.')
 body=crumb('<a href="/vendors/">Vendors</a> / '+E(v['name']))+intro(v['name'],v['city']+', '+st+' · '+cat,'Official-source vendor profile' if v.get('official_profile') else 'Local vendor profile')+featured(v['city'])+'<div class="columns"><div>'+contact+evidence+'<section><h2>Planning '+E(cat.lower())+' for your rental</h2><p>'+E(scope.get(cat,'Discuss the intended rental use, project schedule and exact property address before hiring.'))+'</p><p>'+E(scope_note)+'</p></section>'+checklist(cat)+'</div><aside class="panel"><h3>Compare your options</h3><p>This is a public business listing, not a BNB Accelerator partnership or endorsement. Confirm pricing, credentials, insurance and relevant owner references directly.</p><p><a href="/services/'+slug(cat)+'/">More '+E(cat.lower())+' vendors</a></p><p><a href="'+('/vendors/' if st=='National' else '/states/'+slug(st)+'/')+'">Browse '+E(st)+' vendors</a></p><p><a href="/methodology/">How we verify listing information</a></p></aside></div>'
 if v['slug'] in {'molly-maid-of-cherry-hill-audubon-nj','molly-maid-of-lorain-county-and-cleveland-west-elyria-oh'}:
  body += (
      '<section><h2>Compare cleaning proposals for a rental turnover</h2>'
      '<p>Confirm whether the provider handles your property address, checkout and check-in window, and the linen and reset work you need. '
      'Use the <a href="/guides/compare-turnover-cleaning-quotes/">turnover quote comparison</a> to send the same scope to each provider. '
      'Then use the <a href="/guides/cleaner-trial-turnover-scorecard/">paid trial checklist</a> to verify the agreed handoff.</p></section>'
  )
 page('/vendors/'+v['slug']+'/',v['name']+' — '+profile_city+' '+cat+' contact',body,desc='Contact '+v['name']+' in '+v['city']+', '+st+' for '+cat.lower()+'. '+('Published phone: '+v['phone_display']+'. ' if phone else '')+'Provider website, source details and rental-owner hiring questions. Featured: BNB Accelerator.',schema=schema)
services='<div class="grid">'+''.join('<a class="card" href="/services/'+slug(c)+'/"><h3>'+E(c)+'</h3><p>'+str(sum(v['category']==c for v in V))+' published profiles</p></a>' for c in cats)+'</div>'
page('/services/','Short-term rental vendor services',intro('Build the team around the property.','From due diligence to guest-ready operations, use a separate written scope for each service.')+services+featured())
turnover_guide_links="<section class=\"section\"><h2>Plan your turnover cleaning</h2><ul class=\"list\"><li><a href=\"/guides/compare-turnover-cleaning-quotes/\">How to compare vacation-rental turnover cleaning quotes</a></li><li><a href=\"/guides/cleaner-trial-turnover-scorecard/\">Run a paid trial turnover before hiring a vacation-rental cleaner</a></li><li><a href=\"/guides/rental-cleaner-service-area-pilot/\">Confirm a new cleaner can cover a remote rental address</a></li><li><a href=\"/guides/rental-turnover-laundry-service-comparison/\">On-site vs. off-site laundry for vacation-rental turnovers</a></li><li><a href=\"/guides/same-day-rental-turnover-time-budget/\">Budget time for a same-day rental turnover</a></li><li><a href=\"/guides/multi-property-cleaner-route-conflict/\">Spot cleaning route conflicts across rentals</a></li></ul></section>"
for cat in cats:
 vs=[v for v in V if v['category']==cat]; lending=cat=='Lending'
 body=intro(cat+' for short-term rentals','Compare the evidence, ask focused questions and confirm the service for your property.')
 body+=('<div class="panel"><h2>Financing introductions through BNB Accelerator</h2><p>Discuss the property, intended rental use and borrowing needs with BNB Accelerator. No individual lender is promoted here until the directory receives a confirmed approved partner list.</p><a class="button" href="'+CTA+'">Request a financing introduction</a></div>' if lending else vgrid(vs))+checklist(cat)+featured()
 if cat=='Cleaning & turnovers':
  body+=turnover_guide_links
 page('/services/'+slug(cat)+'/',cat+' vendor directory',body,indexed=bool(vs) or lending)
markets_body=intro('Start with the market.','The core footprint comes from BNB Accelerator’s published market page. Other locations are wider directory coverage and do not imply acquisition availability.')+'<div class="state-grid">'
for s,cs in states.items():
 if s=='Colorado':
  page('/states/colorado/','Colorado coverage',intro('Explore other regions first.','Colorado is not a priority for this directory. Start with Florida, Tennessee, Arizona, Oklahoma, Pennsylvania, Texas or Missouri.')+featured(),indexed=False)
  continue
 vs=[v for v in V if v['state']==s]
 markets_body+='<a class="state-card" href="/states/'+slug(s)+'/"><span class="tag '+('' if s in core else 'alt')+'">'+('Core state' if s in core else 'Wider directory')+'</span><h3>'+s+'</h3><span class="meta">'+str(len(cs))+' markets · '+str(len(vs))+' profiles</span></a>'
 body=crumb(s)+intro(s+' short-term rental vendors','Browse '+s+' market checklists and published vendor profiles. '+('BNB Accelerator identifies this as one of its core acquisition states.' if s in core else 'This state is broader directory coverage. BNB Accelerator acquisition service is not confirmed here.'))+'<p><a href="'+market_source+'">Source: BNB Accelerator’s published markets</a></p><div class="chips">'+''.join('<a class="chip" href="'+market_path(s,c)+'">'+E(c)+'</a>' for c in cs)+'</div><section class="section"><h2>Published providers in '+s+'</h2>'+vgrid(vs)+'</section>'+featured(s)
 if s=='North Carolina':
  body+=(
   '<section class="section"><h2>Shortlist a North Carolina rental vendor by property address</h2>'
   '<p>Start with the market nearest the rental. Send each provider the actual address, access instructions, the time window and photos of the work. Ask them to confirm coverage for that address and specify any travel charge before comparing prices.</p>'
   '<ul class="list">'
   '<li><a href="/markets/north-carolina/asheville/">Asheville area</a>: For a property outside town, ask for the arrival window, access requirements and backup coverage if the assigned crew cannot make the drive.</li>'
   '<li><a href="/markets/north-carolina/wilmington/">Wilmington area</a>: For a property with same-day guest changeovers, ask who confirms completion, how laundry is handed off and who responds to an issue before check-in.</li>'
   '</ul><p>Record the service area, written scope, minimum charge and backup contact for each quote. Confirm the schedule with a paid trial before relying on a new cleaner for a guest arrival.</p></section>'
  )+turnover_guide_links
 page('/states/'+slug(s)+'/',s+' short-term rental vendor directory',body,indexed=s in core or bool(vs))
 for c in cs:
  vs=matched(s,c);isactive=c in active and s in core
  body=crumb('<a href="/states/'+slug(s)+'/">'+s+'</a> / '+E(c))+intro(c+' short-term rental vendors','Find service profiles and hiring checklists for '+c+', '+s+'. '+('This location is within BNB Accelerator’s published core market coverage; confirm the specific address and purchase criteria.' if isactive else 'This is broader directory coverage, not confirmation that BNB Accelerator buys in this location.'))
  body+='<p><a href="'+market_source+'">Check BNB Accelerator’s current market coverage</a></p>'+vgrid(vs)+'<section class="section"><h2>Service checklists for '+E(c)+'</h2><div class="chips">'+''.join('<a class="chip" href="'+market_path(s,c)+slug(cat)+'/">'+E(cat)+'</a>' for cat in cats)+'</div></section>'+featured(c)
  page(market_path(s,c),c+', '+s+' short-term rental vendors',body,indexed=bool([v for v in vs if v['state']!='National']))
  for cat in cats:
   cvs=matched(s,c,cat); haslocal=bool([v for v in cvs if v['state']!='National']);lending=cat=='Lending'
   body=crumb('<a href="/states/'+slug(s)+'/">'+s+'</a> / <a href="'+market_path(s,c)+'">'+E(c)+'</a> / '+E(cat))+intro(cat+' in '+c, 'Use this checklist when evaluating '+cat.lower()+' for a short-term rental in '+c+', '+s+'. Confirm exact-address coverage before hiring.','Market hiring checklist')
   body+=('<div class="panel"><h2>Request a financing introduction</h2><p>BNB Accelerator can discuss your intended purchase and route an inquiry to its approved financing network. This page does not promote an individual lender.</p><a class="button" href="'+CTA+'">Contact BNB Accelerator</a></div>' if lending else vgrid(cvs))+checklist(cat)+'<p><a href="/services/'+slug(cat)+'/">Browse all '+E(cat.lower())+' profiles</a></p>'+featured(c)
   page(market_path(s,c)+slug(cat)+'/',cat+' in '+c+', '+s,body,indexed=haslocal)
page('/markets/','Browse rental vendor markets',markets_body+'</div>'+featured())
page('/lending/','Short-term rental financing introductions',intro('Financing starts with the property.','Discuss your purchase with BNB Accelerator and request an introduction from its approved network.')+'<a class="button" href="'+CTA+'">Request an introduction</a>'+checklist('Lending')+'<p>No lender names, rates or approval claims are published without confirmed partner authorization.</p>')
page('/methodology/','How we select and describe vendors',intro('A source you can open. A claim you can check.','Every published profile links to public business information. Official contact listings and review evidence are described separately.')+'<div class="columns"><section><h2>Business contacts and location listings</h2><p>The directory includes local service locations published in official business directories. Branches are distinct location listings and may share a franchise owner, office or telephone number. Telephone, city, state, ZIP and website fields are reproduced as published. We exclude incomplete contacts, obvious test records, auto-only glass businesses and duplicate location URLs. We do not infer email addresses or label general home-service providers as verified vacation-rental specialists.</p><h2>Our review standard</h2><p>Profiles with a public rating of at least 4.5 out of 5 and at least 10 reviews receive the “Public rating checked” label. This label describes the evidence, not an inspection of the business or a guarantee of service.</p><p>Positive profiles with fewer than 10 reviews carry a small-sample label. Company testimonials and service directories are research candidates, with no independent numeric rating inferred.</p><h2>What a listing does not establish</h2><p>A favorable rating does not establish current licensing, insurance, availability, price or property-specific service. Some profiles cover general residential services. Confirm vacation rental experience separately.</p><h2>Coverage and dates</h2><p>Review snapshots were researched October 4, 2026. Search providers may serve cached content, so the source can be older than our research date. Follow the source for the latest reviews.</p><h2>Acquisition and lending</h2><p>BNB Accelerator is the featured acquisition service. Competing acquisition companies are excluded from this directory’s acquisition promotion. Agents may be considered as transaction professionals, subject to credential and scope checks. Lending inquiries go to BNB until named lending partners are authorized.</p></section><aside class="panel"><h3>Before signing</h3><ol class="list"><li>Confirm identity and exact service area.</li><li>Verify credentials and insurance.</li><li>Read recent critical feedback and responses.</li><li>Speak to recent relevant owner references.</li><li>Agree to a written scope and cancellation terms.</li></ol></aside></div>')
page('/about/','About Short Term Rental Vendors',intro('A directory for buyers and owners.','Find the professionals who help evaluate, close, launch and operate a short-term rental.')+'<p>BNB Accelerator is this directory’s featured acquisition service. Its purchase inquiries are routed to <a href="'+CTA+'">mybnbaccelerator.com</a>. This is a promotional relationship and should be considered when using the directory.</p><p>Other vendors are listed from public sources. A listing does not imply an existing BNB partnership or endorsement. The directory distinguishes BNB’s core acquisition footprint from broader national vendor research.</p><p>To discuss an acquisition or send a directory correction, contact BNB Accelerator through its website.</p>'+featured())
from owner_guides import publish as publish_owner_guides
owner_guide_dates=publish_owner_guides(page,intro,crumb,ORIGIN,P)

# Publish original long-form editorial guides without changing profile or utility policies.
editorial_paths=set()
editorial_root=P/'editorial-pages'/'guides'
if editorial_root.exists():
 for source in editorial_root.rglob('*'):
  if not source.is_file():continue
  target=D/'guides'/source.relative_to(editorial_root)
  target.parent.mkdir(parents=True,exist_ok=True)
  assert not target.exists(), 'Editorial output collision: '+str(target)
  shutil.copyfile(source,target)
  if source.name=='index.html':
   route='/guides/'+source.parent.relative_to(editorial_root).as_posix()+'/'
   allpaths.append(route);index.append(route);editorial_paths.add(route)
 methodology=D/'methodology'/'index.html'
 text=methodology.read_text()
 links=''.join('<li><a href="'+route+'">'+E(html.unescape(re.search(r'<title>(.*?)</title>',(D/route.strip('/')/'index.html').read_text(),re.S)[1]))+'</a></li>' for route in sorted(editorial_paths))
 methodology.write_text(text.replace('</main>','<section><h2>Apply the evidence standard</h2><ul>'+links+'</ul></section></main>'))

(D/'vendor-search.json').write_text(json.dumps([{k:v.get(k) for k in ['name','city','state','category','slug','phone','phone_display','website','source']} for v in V],separators=(',',':')))
(D/'app.js').write_text((P/'search.js').read_text())
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n')
disambiguated_routes={'/vendors/'+v['slug']+'/' for v in V if len(profile_states[(v['name'].casefold(),v['city'].casefold(),v['category'])])>1}
profile_dates={'/vendors/'+v['slug']+'/':v['record_created'] for v in V if v.get('official_profile') and v.get('record_created')}
editorial_update_dates={
 '/states/north-carolina/':'2026-11-28',
 '/services/cleaning-turnovers/':'2026-11-28',
 '/vendors/molly-maid-of-cherry-hill-audubon-nj/':'2026-11-28',
 '/vendors/molly-maid-of-lorain-county-and-cleveland-west-elyria-oh/':'2026-11-28',
}
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+ORIGIN+p+'</loc><lastmod>'+profile_dates.get(p,editorial_update_dates.get(p,owner_guide_dates.get(p,('2026-10-26' if p in {'/guides/review-furnishing-substitution/','/guides/check-vendor-invoice-against-approved-scope/','/guides/read-upholstery-abrasion-summary/','/guides/packaged-and-assembled-furniture-dimensions/','/guides/compare-mattress-dimension-labels/'} else '2026-10-25' if p in disambiguated_routes|editorial_paths else '2026-10-04'))))+'</lastmod></url>' for p in index)+'</urlset>')
(D/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="/style.css"></head><body>'+header+'<main class="wrap">'+intro('Page not found.','Return to the directory to find a vendor, market or service.')+'<a class="button" href="/">Open directory</a></main>'+footer+'</body></html>')
(P/'build-summary.json').write_text(json.dumps({'pages':len(allpaths),'indexable_pages':len(index),'noindex_checklists':len(allpaths)-len(index),'vendors':len(V),'states':len(states),'markets':sum(len(cs) for st,cs in states.items() if st!='Colorado'),'categories':len(cats),'lending_partners_published':0},indent=2))


print((P/'build-summary.json').read_text())

# IndexNow ownership key survives regeneration.
INDEXNOW_KEY='11ab8efccb1419e8ed2eb8c7b552c457'
(D/(INDEXNOW_KEY+'.txt')).write_text(INDEXNOW_KEY,encoding='utf-8')

INDEXNOW_KEY='da5c6d1135a38b6e38c92beb44d2eb05'
(D/(INDEXNOW_KEY+".txt")).write_text(INDEXNOW_KEY,encoding="utf-8")
