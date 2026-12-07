import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Technical Textile Explorer & Selector",
    page_icon="🧵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Educational selector data. Suitability depends on construction, finishing,
# standards, intended use, and validation by the manufacturer.
FABRICS = {
    "Medical textiles": [
        {
            "fabric": "Nonwoven polypropylene (PP)",
            "type": "Nonwoven",
            "applications": "Disposable gowns, masks, caps, shoe covers",
            "properties": ["Lightweight", "Breathable", "Low cost", "Can be fluid-repellent after finishing"],
            "functions": ["Barrier protection", "Hygiene", "Disposable use"],
            "notes": "Commonly used in disposable medical products. Barrier performance depends on fabric structure, weight, seams, and tested finishing.",
            "care": "Usually designed for single use; follow the product's validated instructions.",
        },
        {
            "fabric": "SMS polypropylene (spunbond-meltblown-spunbond)",
            "type": "Multilayer nonwoven",
            "applications": "Surgical gowns, drapes, protective covers",
            "properties": ["Fluid-barrier potential", "Lightweight", "Breathable", "Layered structure"],
            "functions": ["Fluid barrier", "Particle barrier", "Hygiene"],
            "notes": "A multilayer nonwoven. The required protection level must be confirmed by applicable testing and product certification.",
            "care": "Typically disposable; do not assume all SMS grades provide the same protection.",
        },
        {
            "fabric": "Cotton",
            "type": "Woven / knitted",
            "applications": "Reusable hospital clothing, bandages, bedding",
            "properties": ["Absorbent", "Soft", "Comfortable", "Washable"],
            "functions": ["Absorption", "Comfort", "Reusable textile use"],
            "notes": "Useful where comfort and absorbency are needed; ordinary cotton is not automatically a protective barrier.",
            "care": "Can be laundered according to the item's validated healthcare laundry process.",
        },
        {
            "fabric": "Polyester / cotton blend",
            "type": "Woven / knitted",
            "applications": "Scrubs, uniforms, reusable healthcare apparel",
            "properties": ["Durable", "Comfortable", "Quick-drying", "Easy-care"],
            "functions": ["Comfort", "Durability", "Reusable apparel"],
            "notes": "A practical apparel blend. Blend ratio and fabric construction affect comfort, durability, and laundering performance.",
            "care": "Follow the garment label and institutional laundering requirements.",
        },
    ],
    "Automotive textiles": [
        {
            "fabric": "Polyester (PET)",
            "type": "Woven / knitted / nonwoven",
            "applications": "Seat covers, carpets, trunk liners, interior trim",
            "properties": ["Abrasion resistance", "Dimensional stability", "Durability", "Easy-care"],
            "functions": ["Interior furnishing", "Wear resistance", "Shape retention"],
            "notes": "Widely used in vehicle interiors. UV, flammability, abrasion, and emissions requirements depend on the vehicle specification.",
            "care": "Clean using the vehicle or component manufacturer's instructions.",
        },
        {
            "fabric": "Polypropylene (PP)",
            "type": "Nonwoven / fibre / composite",
            "applications": "Needle-punched carpets, boot liners, insulation components",
            "properties": ["Low density", "Moisture resistance", "Chemical resistance", "Lightweight"],
            "functions": ["Weight reduction", "Interior components", "Insulation"],
            "notes": "Its low density can help reduce component weight. Heat and fire performance need application-specific assessment.",
            "care": "Component-specific; generally not treated like ordinary clothing.",
        },
        {
            "fabric": "Polyamide (nylon)",
            "type": "Woven / knitted",
            "applications": "Airbag fabrics, seat components, reinforcement fabrics",
            "properties": ["High strength", "Toughness", "Abrasion resistance", "Good fatigue performance"],
            "functions": ["Reinforcement", "Impact-related systems", "Durability"],
            "notes": "Special high-tenacity grades and controlled constructions are used for demanding components such as airbags. This is a safety-critical application requiring strict qualification.",
            "care": "Follow component supplier specifications; not a general-purpose replacement material.",
        },
        {
            "fabric": "Glass-fibre fabric",
            "type": "Woven reinforcement",
            "applications": "Composite panels, headliners, structural interior parts",
            "properties": ["High stiffness", "Dimensional stability", "Heat resistance", "Reinforcement"],
            "functions": ["Composite reinforcement", "Stiffness", "Shape stability"],
            "notes": "Used as reinforcement in polymer composites. Resin system, fibre architecture, and manufacturing process determine final performance.",
            "care": "Usually incorporated into a finished composite component.",
        },
    ],
    "Sports textiles": [
        {
            "fabric": "Polyester microfibre",
            "type": "Knitted / woven",
            "applications": "Sports shirts, jerseys, training wear",
            "properties": ["Lightweight", "Quick-drying", "Moisture transport potential", "Easy-care"],
            "functions": ["Moisture management", "Comfort", "Activewear"],
            "notes": "Often selected for sportswear. Wicking performance depends on yarn, knit structure, and finishing—not fibre name alone.",
            "care": "Follow garment label; avoid fabric softener if the manufacturer advises against it.",
        },
        {
            "fabric": "Elastane (spandex) blend",
            "type": "Stretch knitted fabric",
            "applications": "Compression garments, leggings, cycling wear",
            "properties": ["Stretch", "Recovery", "Close fit", "Freedom of movement"],
            "functions": ["Elasticity", "Fit", "Mobility"],
            "notes": "Usually blended with polyester or polyamide. Stretch and recovery depend on elastane percentage and fabric construction.",
            "care": "Use care instructions suitable for stretch fabrics; excessive heat may damage elastane.",
        },
        {
            "fabric": "Polyamide (nylon) / elastane",
            "type": "Knitted",
            "applications": "Swimwear, yoga wear, cycling shorts",
            "properties": ["Soft hand", "Stretch", "Abrasion resistance", "Good fit"],
            "functions": ["Comfort", "Mobility", "Durability"],
            "notes": "A common combination for close-fitting sports garments. Chlorine and UV resistance vary by grade and finish.",
            "care": "Rinse swimwear after use and follow the garment care label.",
        },
        {
            "fabric": "Merino wool blend",
            "type": "Knitted",
            "applications": "Base layers, hiking socks, outdoor sports clothing",
            "properties": ["Thermal comfort", "Moisture buffering", "Odour management potential", "Softness"],
            "functions": ["Thermal regulation", "Comfort", "Outdoor apparel"],
            "notes": "Useful in next-to-skin and outdoor layers. Performance depends on blend, fabric weight, and garment design.",
            "care": "Follow wool-specific care instructions.",
        },
    ],
    "Protective wear": [
        {
            "fabric": "Aramid (e.g., Kevlar-type fibre)",
            "type": "Woven / knitted / nonwoven",
            "applications": "Cut-resistant gloves, heat-resistant clothing, selected protective systems",
            "properties": ["High strength-to-weight ratio", "Heat resistance", "Cut resistance potential", "Low melt behaviour"],
            "functions": ["Heat protection", "Mechanical protection", "Reinforcement"],
            "notes": "Protection is highly construction- and test-dependent. Fibre name alone does not establish a garment's protection rating.",
            "care": "Follow the certified garment manufacturer's inspection, cleaning, and replacement instructions.",
        },
        {
            "fabric": "Modacrylic blend",
            "type": "Woven / knitted",
            "applications": "Flame-resistant workwear, protective clothing blends",
            "properties": ["Flame-resistant potential", "Soft hand", "Blend versatility"],
            "functions": ["Flame protection", "Workwear comfort"],
            "notes": "Often blended with other fibres. Suitability must be verified against the hazard and relevant protective-clothing standard.",
            "care": "Use only the care process specified for the certified garment.",
        },
        {
            "fabric": "High-density polyethylene (HDPE) fibre",
            "type": "Woven / knitted / composite",
            "applications": "Cut-resistant gloves, lightweight protective panels",
            "properties": ["High specific strength", "Low density", "Cut resistance potential"],
            "functions": ["Cut protection", "Lightweight reinforcement"],
            "notes": "Performance depends on yarn, knit structure, coatings, and test method. It is not automatically suitable for heat exposure.",
            "care": "Check product-specific limits, especially heat and chemical exposure.",
        },
        {
            "fabric": "Coated polyester",
            "type": "Coated woven fabric",
            "applications": "Rainwear, high-visibility outerwear, weather-protective workwear",
            "properties": ["Water resistance potential", "Wind resistance", "Durability", "Easy-care"],
            "functions": ["Weather protection", "Visibility garment base", "Outer shell"],
            "notes": "Coating and seam construction determine the level of weather protection. High-visibility performance requires compliant materials and design.",
            "care": "Follow the label; incorrect washing can damage coatings or reflective elements.",
        },
    ],
}

SECTOR_INFO = {
    "Medical textiles": "Textiles used in healthcare for hygiene, comfort, absorption, and barrier functions.",
    "Automotive textiles": "Textile materials used in vehicle interiors, composites, reinforcement, and selected safety systems.",
    "Sports textiles": "Materials designed to support comfort, movement, moisture management, and durability during activity.",
    "Protective wear": "Textiles designed to help protect people from defined workplace or environmental hazards.",
}

st.title("🧵 Technical Textile Explorer & Selector")
st.caption("An interactive learning guide for matching technical textile applications with suitable fabric options.")
st.info("Educational guide only: final material selection must be validated against the actual hazard, design specification, test results, and applicable standards.")

with st.sidebar:
    st.header("Explore sectors")
    sector = st.selectbox("Choose a technical textile sector", list(FABRICS.keys()))
    st.markdown("---")
    st.subheader("About this app")
    st.write("Explore fabric options, compare properties, and understand why a material may suit an application.")
    st.caption("Prepared as an educational textile-engineering project.")

st.subheader(sector)
st.write(SECTOR_INFO[sector])

records = FABRICS[sector]
applications = sorted({a.strip() for item in records for a in item["applications"].split(",")})
chosen_application = st.selectbox("Select an application", ["All applications"] + applications)

visible = records
if chosen_application != "All applications":
    visible = [x for x in records if chosen_application in x["applications"]]

col1, col2 = st.columns([1, 1])
with col1:
    type_filter = st.multiselect("Filter by fabric structure", sorted({x["type"] for x in visible}), default=[])
with col2:
    property_options = sorted({p for x in visible for p in x["properties"]})
    property_filter = st.multiselect("Filter by desired property", property_options, default=[])

if type_filter:
    visible = [x for x in visible if x["type"] in type_filter]
if property_filter:
    visible = [x for x in visible if all(p in x["properties"] for p in property_filter)]

st.markdown("### Recommended fabric options")
if not visible:
    st.warning("No fabric matches all selected filters. Remove one filter to see more options.")
else:
    for item in visible:
        with st.expander(f"**{item['fabric']}** — {item['type']}", expanded=len(visible) == 1):
            st.write("**Typical applications:** " + item["applications"])
            st.write("**Key properties:** " + ", ".join(item["properties"]))
            st.write("**Main functions:** " + ", ".join(item["functions"]))
            st.write("**Why it may be suitable:** " + item["notes"])
            st.write("**Care / handling:** " + item["care"])

st.markdown("---")
st.subheader("Fabric comparison")
all_fabrics = [(s, f["fabric"]) for s, items in FABRICS.items() for f in items]
fabric_labels = [f"{name} ({sec})" for sec, name in all_fabrics]
selected_labels = st.multiselect(
    "Choose up to three fabrics to compare",
    fabric_labels,
    default=fabric_labels[:2] if len(fabric_labels) >= 2 else fabric_labels,
    max_selections=3,
)

comparison = []
for label in selected_labels:
    for sec, items in FABRICS.items():
        for item in items:
            if label == f"{item['fabric']} ({sec})":
                comparison.append({
                    "Sector": sec,
                    "Fabric": item["fabric"],
                    "Structure": item["type"],
                    "Applications": item["applications"],
                    "Properties": ", ".join(item["properties"]),
                    "Functions": ", ".join(item["functions"]),
                })
if comparison:
    st.dataframe(pd.DataFrame(comparison), use_container_width=True, hide_index=True)

st.markdown("---")
st.subheader("Quick fabric finder")
st.write("Choose a performance need to see materials in this guide that list that property.")
all_properties = sorted({p for items in FABRICS.values() for item in items for p in item["properties"]})
need = st.selectbox("What property are you looking for?", all_properties)
matches = []
for sec, items in FABRICS.items():
    for item in items:
        if need in item["properties"]:
            matches.append((sec, item["fabric"], item["applications"]))
if matches:
    st.dataframe(
        pd.DataFrame(matches, columns=["Sector", "Fabric", "Typical applications"]),
        use_container_width=True,
        hide_index=True,
    )

with st.expander("Important selection checklist"):
    st.markdown("""
    Before choosing a technical textile, check:
    1. **End-use and hazard:** What exactly must the textile do?
    2. **Performance requirements:** Strength, barrier, thermal, moisture, abrasion, or stretch needs.
    3. **Construction:** Fibre, yarn, weave/knit/nonwoven structure, layers, and fabric weight.
    4. **Finishing and joining:** Coatings, membranes, laminations, seams, and treatments.
    5. **Testing and standards:** Confirm the required test method and current standard for the product and market.
    6. **Lifecycle:** Cleaning, reuse, durability, disposal, cost, and sustainability.
    """)

st.caption("Note: Listed fabrics are examples, not certifications or guarantees of protection. Always verify supplier data and application-specific test results.")
