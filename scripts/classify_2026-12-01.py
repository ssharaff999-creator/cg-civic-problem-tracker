"""
Manual classification pass for 2026-12-01 raw/articles_2026-12-01.json.
Maps article URL -> {is_civic_problem, category, theme, severity, summary_en}
Written by hand (reasoning over the Hindi headlines) for day 1; later days
should have a Claude session read the day's raw headlines and produce an
equivalent dict (helper stub in classify_helper.py speeds up the obvious cases).
"""

CLASSIFICATION = {
    "chhattisgarh-news-bulletin-top-headlines-crime-education-update-139855827": dict(
        is_civic_problem=False, category="Other / Roundup", theme="daily_bulletin", severity="Low",
        summary_en="Daily roundup bulletin of top CG headlines (crime, school labor, award, exam cheating)."),
    "raipur-bjp-celebration-delimitation-bill-ekatm-parisar-jaystambh-139856749": dict(
        is_civic_problem=False, category="Politics & Party News", theme="delimitation_politics", severity="Low",
        summary_en="BJP celebrates passage of delimitation bill; Congress alleges coercion."),
    "bemetara-berla-house-death-case-couple-suicide-found-139855292": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Couple found dead in locked house; suspected murder-suicide."),
    "balodabazar-road-accident-bike-crash-gidhouri-death-news-139853835": dict(
        is_civic_problem=True, category="Public Safety & Infrastructure Hazards", theme="road_safety_accident", severity="Medium",
        summary_en="Three killed when bike hit a road divider — road-safety/signage concern."),
    "chhattisgarh-surajpur-school-students-cleaning-teacher-controversy-video-139854472": dict(
        is_civic_problem=True, category="Education & Schools", theme="teacher_misconduct_child_labor", severity="High",
        summary_en="Teacher made students do sweeping/cow-dung plastering; tribal children taught by a peon instead of a teacher."),
    "chhattisgarh-secretariat-transfer-list-gautam-vishwakarma-alok-joshi-139855949": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="officer_transfer", severity="Low",
        summary_en="Routine transfer of 18 secretariat officers/staff."),
    "bastar-ips-officer-ankit-sakni-upsc-success-story-bijapur-139857281": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="success_story", severity="Low",
        summary_en="Farmer's son from Bastar becomes an IPS officer via UPSC."),
    "surguja-bird-flu-sakalo-poultry-farm-h5n1-virus-outbreak-update-139857000": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="disease_outbreak_govt_facility", severity="High",
        summary_en="Bird flu (H5N1) outbreak at a government poultry farm kills 1000 birds in 4 days; 10km surveillance zone declared."),
    "raigarh-gangrape-case-accused-arrested-jutmil-police-investigation-139855381": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Gangrape case; main accused arrested, second at large."),
    "durg-chitta-heroin-seizure-arrest-police-anti-narcotics-139856503": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime_narcotics", severity="Low",
        summary_en="Father-in-law and daughter-in-law arrested selling heroin."),
    "chhattisgarh-liquor-scam-anwar-dhebar-subbu-eow-durg-bhilai-money-139851840": dict(
        is_civic_problem=True, category="Corruption & Financial Fraud", theme="liquor_scam_political_nexus", severity="High",
        summary_en="EOW alleges Rs 20 crore/month liquor-scam money flowed to politicians via Anwar Dhebar."),
    "ambikapur-trading-company-theft-case-puri-arrest-rajesh-agrawal-139856346": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime_theft", severity="Low",
        summary_en="Rs 50 lakh theft from a trading company; 3 arrested after minister's intervention."),
    "chhattisgarh-hospital-vishram-grih-vishnudev-sai-inauguration-139855843": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="patient_family_shelter_gap", severity="Medium",
        summary_en="Govt to build rest-houses for patients' families at 5 big hospitals (536 beds) — responds to families sleeping on footpaths/verandas."),
    "gariaband-manpur-infant-murder-case-arrest-139853071": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Infant murdered by uncle over old family dispute."),
    "dalli-rajhara-balod-drugs-arrest-chitta-heroine-seize-car-139855611": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime_narcotics", severity="Low",
        summary_en="Man arrested seeking drug buyers; heroin and car seized."),
    "chhattisgarh-delimitation-controversy-vishnudev-sai-arun-sav-bagesh-video-139851382": dict(
        is_civic_problem=False, category="Politics & Party News", theme="delimitation_politics", severity="Low",
        summary_en="Political back-and-forth over delimitation bill's impact."),
    "kondagaon-tribal-protest-raipur-assembly-gherao-pesa-act-reservation-139856192": dict(
        is_civic_problem=True, category="Public Protest & Citizen Grievance", theme="tribal_rights_protest", severity="Medium",
        summary_en="Tribal community protests outside MLA residence over PESA Act, local recruitment and reservation; warns of assembly gherao."),
    "janjgir-champa-piyush-jaiswal-share-market-fraud-arrest-139850337": dict(
        is_civic_problem=True, category="Corruption & Financial Fraud", theme="investment_scam", severity="High",
        summary_en="Man defrauded 200 people of Rs 45 crore via a fake 10%-return trading scheme learned from YouTube."),
    "dks-hospital-raipur-patient-tout-gang-arrest-ambulance-driver-139857349": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="hospital_tout_mafia", severity="Medium",
        summary_en="Touts who intimidated guards and diverted patients to private hospitals arrested at a govt hospital."),
    "raipur-court-security-check-surprise-inspection-police-cctv-footage-139857241": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="court_security", severity="Low",
        summary_en="Surprise security check at court after an attack on a witness."),
    "raipur-rajkumar-college-gumti-allotment-controversy-akash-tiwari-139857176": dict(
        is_civic_problem=True, category="Municipal Governance & Urban Infrastructure", theme="allotment_irregularity", severity="Medium",
        summary_en="Opposition questions irregular kiosk (gumti) allotment/repair permission — names missing from official list."),
    "bilaspur-school-principal-molestation-case-student-fir-139857148": dict(
        is_civic_problem=True, category="Education & Schools", theme="student_safety_staff_misconduct", severity="High",
        summary_en="School principal accused of inappropriate touching of a student under guise of tutoring; FIR filed."),
    "dhamtari-diamond-dhruv-upsc-ips-success-story-139857025": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="success_story", severity="Low",
        summary_en="Dhamtari youth clears UPSC to become IPS on 5th attempt."),
    "dhamtari-nagri-band-dharmantaran-virodh-protest-rally-sdo-memorandum-139856956": dict(
        is_civic_problem=True, category="Public Protest & Citizen Grievance", theme="communal_social_protest", severity="Medium",
        summary_en="Town shutdown protesting alleged religious conversion; memorandum submitted to SDM."),
    "bilaspur-driver-association-fraud-arrest-prakash-ogre-ravi-gandharv-139856851": dict(
        is_civic_problem=True, category="Corruption & Financial Fraud", theme="association_funds_misappropriation", severity="Medium",
        summary_en="Rs 2.53 lakh unaccounted for in a drivers' association; former secretary arrested, ex-president at large."),
    "mcb-barkauakala-baskhohar-school-sweeper-teaching-children-news-139856807": dict(
        is_civic_problem=True, category="Education & Schools", theme="teacher_absenteeism_midday_meal", severity="High",
        summary_en="No teacher at primary school for 4 months — sweeper teaches instead; expired oil used in midday meals."),
    "tamnar-raigarh-development-inauguration-arun-sao-op-choudhary-139856698": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="development_announcement", severity="Low",
        summary_en="Tamnar upgraded to Nagar Panchayat with Rs 28.71 crore package."),
    "raipur-municipal-corporation-employee-death-protest-revenue-deputy-139856596": dict(
        is_civic_problem=True, category="Municipal Governance & Urban Infrastructure", theme="employee_grievance_accountability", severity="Medium",
        summary_en="Municipal employees' union angry after staffer's death; demands removal of deputy revenue commissioner and zone commissioner, 9 demands to mayor."),
    "ramanujganj-unknown-body-found-baghadu-pahar-police-investigation-139856282": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Unidentified body found near Baghadu hill; police investigating."),
    "raipur-atal-aarogya-lab-inauguration-cm-vishnudev-sai-news-139856133": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="facility_inauguration", severity="Low",
        summary_en="Raipur district hospital renamed; state's first reference lab for cancer/serious disease testing launched."),
    "raigarh-bartapali-elephant-death-case-poachers-arrested-139855819": dict(
        is_civic_problem=True, category="Wildlife & Forest Governance", theme="poaching_illegal_electrocution", severity="Medium",
        summary_en="Elephant killed by electrified wire laid for wild boar poaching; 7 accused arrested so far."),
    "charama-police-arrest-sandeep-yadav-instagram-fake-id-cyber-crime-139855693": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="cyber_crime", severity="Low",
        summary_en="Man arrested for circulating objectionable photos via fake Instagram ID."),
    "devri-bemetara-villagers-allege-discrimination-borewell-controversy-139855520": dict(
        is_civic_problem=True, category="Water Supply & Sanitation", theme="nonfunctional_borewell_panchayat_accountability", severity="High",
        summary_en="Borewell broken for 3 months; villagers allege denial of water on voting-pattern grounds, sarpanch's husband disputes it."),
    "korba-ghantaghar-chaupati-minor-girl-molestation-arrest-139854870": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Man arrested for molesting a minor."),
    "dhamtari-kaal-bhairav-janmotsav-shobhayatra-ghosh-yatra-video-139854753": dict(
        is_civic_problem=False, category="Cultural / Religious Event", theme="festival", severity="Low",
        summary_en="Kaal Bhairav birth-anniversary procession in Dhamtari."),
    "mungeli-minor-girl-kidnap-case-pandatrai-youth-arrest-139854198": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Missing minor found; youth arrested on kidnapping/marriage-pretext allegations."),
    "korba-police-constable-bhagirathi-yadav-suspended-job-scam-fraud-139854186": dict(
        is_civic_problem=True, category="Corruption & Financial Fraud", theme="fake_govt_job_racket", severity="High",
        summary_en="Serving police constable booked for taking Rs 9.8 lakh promising police-recruitment jobs."),
    "mahasamund-bjp-seva-doot-abhiyan-jayanti-patel-amit-chimnani-139853970": dict(
        is_civic_problem=False, category="Politics & Party News", theme="party_outreach", severity="Low",
        summary_en="BJP launches 'Seva Doot' outreach campaign in Mahasamund."),
    "korba-dspm-plant-snake-rescue-jitendra-sarathi-python-news-139853642": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="wildlife_rescue", severity="Low",
        summary_en="8-foot python found on plant road, rescued by snake catcher."),
    "surajpur-bhatgaon-police-station-sp-yogesh-patel-transfer-news-139853254": dict(
        is_civic_problem=True, category="Administrative Accountability", theme="police_disciplinary_action", severity="Medium",
        summary_en="SP line-attaches station in-charge and 3 constables for negligence; new inspector assigned."),
    "ambikapur-congress-hunger-strike-protest-road-civic-issues-statement-139853230": dict(
        is_civic_problem=True, category="Public Protest & Citizen Grievance", theme="road_water_sanitation_neglect", severity="High",
        summary_en="Opposition hunger strike over roads/water/sanitation — alleges 3 years of unmet promises, tender issued but no road paving done."),
    "surajpur-child-death-train-engine-trial-accident-news-139853147": dict(
        is_civic_problem=True, category="Public Safety & Infrastructure Hazards", theme="rail_trial_accident", severity="Medium",
        summary_en="Child killed by a train engine during a trial run behind her house."),
    "raigarh-chaple-government-college-theft-computer-set-stolen-139852742": dict(
        is_civic_problem=True, category="Municipal Governance & Urban Infrastructure", theme="repeated_theft_govt_institution", severity="Medium",
        summary_en="Third theft at a government college — computers, UPS, microscope stolen; lock broken, vandalism too."),
    "vijaynagar-wild-elephant-attack-house-forest-department-late-139852458": dict(
        is_civic_problem=True, category="Wildlife & Forest Governance", theme="human_elephant_conflict_response_delay", severity="High",
        summary_en="Stray elephant entered a house causing damage; forest department team arrived late."),
    "raigarh-tractor-accident-driver-death-dharamjaygarh-clay-digging-139852381": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="accident", severity="Low",
        summary_en="Driver killed when tractor overturned during field work."),
    "dhamtari-district-hospital-nqas-team-inspection-deficiencies-found-139852238": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="facility_inspection_deficiencies", severity="High",
        summary_en="NQAS inspection of district hospital finds outdated signage in injection room, missing fire extinguisher, issues with complaint box."),
    "balod-blood-donation-camp-sdop-hospital-news-139852176": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="blood_donation", severity="Low",
        summary_en="Blood donation camp — 17 units donated by 17 donors."),
    "balod-hiv-cases-increase-art-center-demand-treatment-139852126": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="missing_treatment_center", severity="High",
        summary_en="55 new HIV cases in 11 months in Balod; no local ART center, patients must travel to Durg/Raipur for treatment."),
    "kawardha-fake-examinee-caught-cheating-open-school-exam-139852060": dict(
        is_civic_problem=True, category="Education & Schools", theme="examination_fraud", severity="Medium",
        summary_en="Woman caught taking her cousin's 10th-class open-school English exam for her."),
    "raigarh-elephant-infection-odisha-border-saredipa-wildlife-update-139851499": dict(
        is_civic_problem=True, category="Wildlife & Forest Governance", theme="monitoring_response", severity="Medium",
        summary_en="Elephant from Odisha roaming villages with suspected ear infection; forest staff monitoring round the clock."),
    "surguja-sitapur-minor-girl-rape-case-accused-arrested-139851202": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="5-year-old raped by cousin; accused in custody."),
    "chhattisgarh-weather-update-ambikapur-cold-wave-rain-alert-2026-139850693": dict(
        is_civic_problem=False, category="Weather & Seasonal Alert", theme="weather", severity="Low",
        summary_en="Rain alert in 8 districts; cold wave in 4 districts, Ambikapur-Balrampur coldest."),
    "dheeraj-ahuja-bail-saurabh-chandrakar-mahadev-betting-app-court-news-139850498": dict(
        is_civic_problem=True, category="Corruption & Financial Fraud", theme="illegal_betting_app_case", severity="High",
        summary_en="Mahadev betting-app case: non-bailable warrant sought against Harishankar Tibrewal; bail order on Dheeraj Ahuja reserved."),
    "review-of-development-works-dbp-139848170": dict(
        is_civic_problem=True, category="Administrative Accountability", theme="project_delay_review", severity="High",
        summary_en="Chief Secretary unhappy over delays in Working Women's Hostel, Tourist Centre and Unity Mall construction during review."),
    "every-second-new-hiv-infection-is-between-15-and-34-years-of-age-and-unprotected-sex-is-the-cause-in-90-percent-of-cases-dbp-139848204": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="health_awareness", severity="Low",
        summary_en="World AIDS Day: awareness stats on HIV infections by age/cause."),
    "1-lakh-people-will-get-relief-from-water-crisis-dbp-139848245": dict(
        is_civic_problem=True, category="Water Supply & Sanitation", theme="water_crisis_infra_upgrade", severity="Medium",
        summary_en="Two new 45-lakh-litre water tanks under construction to end water-crisis/tanker dependency for 1 lakh people in 6 wards."),
    "the-young-man-was-living-outside-for-3-months-dbp-139848295": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="crime", severity="Low",
        summary_en="Man killed with an axe by a neighbour over a threat against her daughter."),
    "listened-to-the-140th-episode-of-prime-minister-modi39s-mann-ki-baat-dbp-139847940": dict(
        is_civic_problem=False, category="Politics & Party News", theme="govt_program", severity="Low",
        summary_en="Local listening of PM's Mann Ki Baat episode 140."),
    "two-workers-were-killed-when-a-train-delayed-by-12-hours-claimed-the-lives-of-those-working-on-the-tracks-without-a-flagman-or-lookout-man-dbp-139847927": dict(
        is_civic_problem=True, category="Public Safety & Infrastructure Hazards", theme="worker_safety_railway_negligence", severity="High",
        summary_en="2 track workers killed by a train running 12 hours late — no flagman or lookout man posted."),
    "farmers-are-angry-over-the-cut-in-input-subsidy-and-pending-dues-of-rs-6066-crore-dbp-139847928": dict(
        is_civic_problem=True, category="Agriculture & Farmer Welfare", theme="subsidy_cut_pending_dues", severity="High",
        summary_en="Farmers angry over input-subsidy cut and Rs 6,066 crore of pending dues."),
    "930-minors-rescued-and-reunited-with-their-families-in-3-years-dbp-139847931": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="child_rescue_stat", severity="Low",
        summary_en="930 minors rescued and reunited with families over 3 years."),
    "9-villagers-of-deurtarai-injured-as-akhara-team39s-pickup-overturned-dbp-139847567": dict(
        is_civic_problem=False, category="Crime & Law and Order", theme="accident", severity="Low",
        summary_en="9 villagers injured when a pickup carrying an akhara troupe overturned."),
    "high-court-gives-relief-to-sarpanch-sahu-of-kotgaon-dbp-139847566": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="panchayat_legal", severity="Low",
        summary_en="High Court grants relief to Kotgaon sarpanch (details not in headline)."),
    "happiness-program-in-aliwara-from-1st-to-6th-december-dbp-139847934": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="govt_program", severity="Low",
        summary_en="'Happiness Program' scheduled in Aliwara Dec 1-6."),
    "6-swine-flu-patients-no-arrangements-in-hospitals-dbp-139847565": dict(
        is_civic_problem=True, category="Healthcare & Public Health", theme="disease_preparedness_gap", severity="High",
        summary_en="6 swine flu patients found; hospitals have made no special arrangements."),
    "25-units-of-blood-donated-in-memory-of-rameshji-young-people-came-forward-to-save-the-lives-of-needy-patients-dbp-139847790": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="blood_donation", severity="Low",
        summary_en="25 units of blood donated in memory of a local figure."),
    "electricity-pole-held-up-for-10-days-with-wooden-supports-villagers-held-their-breath-dbp-139847572": dict(
        is_civic_problem=True, category="Public Safety & Infrastructure Hazards", theme="electrical_safety_hazard_utility_neglect", severity="High",
        summary_en="Electricity pole propped up with wooden supports for 10 days — villagers living in fear of collapse."),
    "dirt-in-front-of-doctors39-quarters-no-cleaning-is-being-done-dbp-139847956": dict(
        is_civic_problem=True, category="Water Supply & Sanitation", theme="municipal_cleaning_failure", severity="Medium",
        summary_en="Garbage piled in front of doctors' quarters; no cleaning being done."),
    "underbridge-is-getting-jammed-due-to-movement-of-heavy-vehicles-dbp-139847955": dict(
        is_civic_problem=True, category="Municipal Governance & Urban Infrastructure", theme="traffic_congestion_design", severity="Medium",
        summary_en="Underbridge repeatedly jams due to heavy-vehicle movement."),
    "voters-were-made-aware-in-janchaupal-and-were-also-told-about-their-rights-dbp-139847870": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="voter_awareness", severity="Low",
        summary_en="Voters made aware of rights at a Jan Chaupal event."),
    "ways-to-protect-oneself-from-elephants-are-being-explained-through-songs-and-dramas-dbp-139847783": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="awareness_program", severity="Low",
        summary_en="Elephant-safety awareness via songs and drama."),
    "a-young-woman-took-the-exam-herself-to-help-her-cousin-pass-but-was-caught-during-a-photo-match-dbp-139847784": dict(
        is_civic_problem=True, category="Education & Schools", theme="examination_fraud", severity="Medium",
        summary_en="Woman impersonated cousin in an exam, caught via photo verification."),
    "prerna-utsav-saurabh-sets-an-example-by-donating-blood-for-the-20th-time-dbp-139847785": dict(
        is_civic_problem=False, category="Human Interest / Achievement", theme="blood_donation", severity="Low",
        summary_en="Local man donates blood for the 20th time."),
    "old-shopkeepers-will-get-priority-first-the-buildings-and-then-the-shops-will-be-demolished-mayor-dbp-139847954": dict(
        is_civic_problem=True, category="Municipal Governance & Urban Infrastructure", theme="market_redevelopment_rights", severity="Medium",
        summary_en="Mayor says old shopkeepers get priority in market redevelopment; buildings demolished before shops."),
    "wildlife-monitoring-will-be-done-with-the-help-of-ai-dbp-139847786": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="ai_initiative", severity="Low",
        summary_en="Forest dept to use AI for wildlife monitoring."),
    "explained-the-technique-of-making-brahmastra-and-biological-pest-management-dbp-139847787": dict(
        is_civic_problem=False, category="Routine Administrative News", theme="agri_extension", severity="Low",
        summary_en="Farmer-extension session on organic pest management technique."),
}
